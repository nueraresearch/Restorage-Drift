#!/usr/bin/env python3
"""Run the frozen qwen replication sequentially with four keys in rotation.

Sequential round-robin avoids the concurrency hangs seen in the first attempt.
360 calls: 320 primary (T=1.0, 20 draws) + 40 temperature probe (T=0.6, 5 draws).
Caps at 90 calls per key so no key exceeds the 100/day free limit.
"""
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ITEMS = HERE / "items.qwen.replication.jsonl"
FREEZE = HERE / "replication.freeze.json"
WORK = HERE / "replication.work.json"
RAW = HERE / "replication.raw.jsonl"
MODEL = "qwen/qwen3.8-27b"
BASE = "https://api.groq.com/openai/v1"
KEYS = [os.environ.get(f"GROQ_API_KEY{s}", "").strip() for s in ("", "2", "3", "4")]
LABELS = "ABCD"
CAP = 90
PAUSE = 0.35
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")


def prompt_for(item, condition):
    text = item["variants"][condition]
    cands = "\n".join(f"{c['label']}. {c['text']}" for c in item["candidates"])
    return (f"{text}\n\n{item['probe']}\n\n{cands}\n\n"
            f"Answer with one letter, A, B, C or D.")


def letter(text):
    m = re.search(r"\b([ABCD])\b", (text or "").strip().upper())
    return m.group(1) if m else None


def call(key, prompt, temperature):
    payload = {"model": MODEL, "messages": [{"role": "user", "content": prompt}],
               "temperature": temperature, "max_tokens": 64}
    data = json.dumps(payload).encode()
    headers = {"Content-Type": "application/json",
               "Authorization": f"Bearer {key}", "User-Agent": UA}
    while True:
        try:
            req = urllib.request.Request(f"{BASE}/chat/completions", data=data,
                                         headers=headers, method="POST")
            with urllib.request.urlopen(req, timeout=45) as resp:
                body = json.loads(resp.read().decode())
            choice = body["choices"][0]
            text = choice["message"].get("content") or ""
            if text.strip():
                return text, body.get("model")
            time.sleep(1.0)
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")
            if e.code == 429:
                m = re.search(r"try again in ([0-9.]+)s", detail)
                wait = min((float(m.group(1)) + 1.0) if m else 8.0, 60.0)
                print("429 backoff", wait, detail[:160], flush=True)
                time.sleep(wait)
                continue
            raise RuntimeError(f"HTTP {e.code}: {detail[:250]}")
        except Exception as e:
            print("retry", type(e).__name__, str(e)[:120], flush=True)
            time.sleep(3.0)


def save(work):
    tmp = WORK.with_suffix(".tmp")
    tmp.write_text(json.dumps(work, indent=1, sort_keys=True), encoding="utf-8")
    tmp.replace(WORK)


def main():
    if not all(KEYS):
        raise SystemExit("all four GROQ_API_KEY..4 must be set")
    freeze = json.loads(FREEZE.read_text(encoding="utf-8"))
    if hashlib.sha256(ITEMS.read_bytes()).hexdigest() != freeze["replication_items"]["sha256"]:
        raise SystemExit("item hash mismatch")
    items = [json.loads(l) for l in ITEMS.read_text(encoding="utf-8").splitlines() if l.strip()]
    by_id = {i["item_id"]: i for i in items}
    work = json.loads(WORK.read_text(encoding="utf-8")) if WORK.exists() else {}
    probe_items = freeze["temperature_probe"]["items"]
    tasks = [(i["item_id"], phase, 1.0, 20) for i in items for phase in ("cut", "kept")]
    tasks += [(iid, phase, 0.6, 5) for iid in probe_items for phase in ("cut", "kept")]
    for iid, phase, temp, q in tasks:
        key = f"{iid}::{phase}::T{temp}"
        work.setdefault(key, {"item_id": iid, "phase": phase, "temperature": temp,
                              "q": q, "model": MODEL, "draws": [], "complete": False})
    save(work)
    used = [0, 0, 0, 0]
    cursor = 0
    calls = 0
    for iid, phase, temp, q in tasks:
        rec_key = f"{iid}::{phase}::T{temp}"
        rec = work[rec_key]
        item = by_id[iid]
        while len(rec["draws"]) < q:
            # choose next key with remaining cap, in rotation
            chosen = None
            for _ in range(4):
                if used[cursor] < CAP:
                    chosen = cursor
                    cursor = (cursor + 1) % 4
                    break
                cursor = (cursor + 1) % 4
            if chosen is None:
                save(work)
                raise SystemExit("per-key cap reached before completion")
            text, served = call(KEYS[chosen], prompt_for(item, phase), temp)
            used[chosen] += 1
            calls += 1
            rec["draws"].append(letter(text))
            if rec["draws"][-1] is None:
                rec["draws"].pop()
                used[chosen] -= 1
                calls -= 1
                print("unparsed; retrying", repr(text[:80]), flush=True)
                time.sleep(1.0)
                continue
            rec["served_model"] = served
            if len(rec["draws"]) == q:
                counts = [rec["draws"].count(l) for l in LABELS]
                rec["counts"] = counts
                rec["target_label"] = item["target"]["label"]
                rec["recovered"] = counts[LABELS.index(item["target"]["label"])]
                rec["complete"] = True
            save(work)
            with RAW.open("a", encoding="utf-8") as f:
                f.write(json.dumps({"item_id": iid, "phase": phase, "temperature": temp,
                                    "chain": len(rec["draws"]) - 1,
                                    "response": rec["draws"][-1], "text": text,
                                    "model": served}, ensure_ascii=False) + "\n")
                f.flush()
                os.fsync(f.fileno())
            if calls % 20 == 0:
                print(f"calls {calls} used {used}", flush=True)
            time.sleep(PAUSE)
        print("done", rec_key, rec.get("recovered"), "used", used, flush=True)
    save(work)
    print("finished", sum(1 for v in work.values() if v["complete"]), "/", len(work),
          "used", used, flush=True)


if __name__ == "__main__":
    main()
