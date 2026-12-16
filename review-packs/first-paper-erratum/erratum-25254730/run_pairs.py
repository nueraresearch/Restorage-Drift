#!/usr/bin/env python3
"""Run the paired phase: 20 draws per item per text condition.

Conditions
  cut    the passage without the target sentence. This is the screening
         condition: an item qualifies when the target label is chosen fewer
         than 9 times in 20 draws.
  kept   the same passage with the target sentence restored.

Every draw is stored with its raw reply as it lands. A stopped run resumes at the
draw it stopped on; the chain index fixes the prompt, so a resumed draw is the
same draw.

Environment:
  PHASE        cut | kept | both   (default both)
  ITEMS        default items.pairs.v3.jsonl
  WORK        default pairs.v3.work.json
  RAW          default pairs.v3.raw.jsonl
  MAX_CALLS    stop cleanly after this many calls (0 = no cap)
  WORKERS      default 3
  MIN_INTERVAL default 2.0 seconds between calls, all workers together
  MODEL        default openai/gpt-oss-120b
"""
import json
import os
import re
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PACK = Path(__file__).resolve().parent
ITEMS = Path(os.environ.get("ITEMS", str(PACK / "items.pairs.v3.jsonl")))
WORK = Path(os.environ.get("WORK", str(PACK / "pairs.v3.work.json")))
RAW = Path(os.environ.get("RAW", str(PACK / "pairs.v3.raw.jsonl")))
MODEL = os.environ.get("MODEL", "openai/gpt-oss-120b")
BASE = os.environ.get("OPENAI_BASE_URL", "https://api.groq.com/openai/v1").rstrip("/")
KEY = (os.environ.get("OPENAI_API_KEY", "").strip()
       or os.environ.get("GROQ_API_KEY", "").strip())
WORKERS = int(os.environ.get("WORKERS", "3"))
GAP = float(os.environ.get("MIN_INTERVAL", "2"))
MAX_TOKENS = int(os.environ.get("MAX_TOKENS", "1024"))
MAX_CALLS = int(os.environ.get("MAX_CALLS", "0"))
IDLE_STOP = float(os.environ.get("IDLE_STOP", "240"))
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/120.0.0.0 Safari/537.36")
LABELS = "ABCD"
PHASE = os.environ.get("PHASE", "both")

lock = threading.Lock()
state = {"next": 0.0, "calls": 0, "last_ok": time.time()}
stop = threading.Event()
wall = {}


def log(msg):
    line = f"{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} {msg}"
    print(line, flush=True)
    with open(PACK / "pairs.v3.log", "a", encoding="utf-8") as f:
        f.write(line + "\n")


def gate():
    with lock:
        now = time.time()
        wait = state["next"] - now
        if wait > 0:
            time.sleep(wait)
        state["next"] = max(now, state["next"]) + GAP


def backoff(seconds):
    with lock:
        state["next"] = max(state["next"], time.time() + seconds)


def prompt_for(item, condition):
    text = item["variants"][condition]
    cands = "\n".join(f"{c['label']}. {c['text']}" for c in item["candidates"])
    return (f"{text}\n\n{item['probe']}\n\n{cands}\n\n"
            f"Answer with one letter, A, B, C or D.")


def chat(messages):
    payload = {"model": MODEL, "messages": messages, "temperature": 1.0,
               "max_tokens": MAX_TOKENS, "reasoning_effort": "low"}
    data = json.dumps(payload).encode()
    headers = {"Content-Type": "application/json",
               "Authorization": f"Bearer {KEY}", "User-Agent": UA}
    while not stop.is_set():
        with lock:
            if MAX_CALLS and state["calls"] >= MAX_CALLS:
                raise SystemExit(3)
            state["calls"] += 1
        gate()
        req = urllib.request.Request(f"{BASE}/chat/completions", data=data,
                                     headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                body = json.loads(resp.read().decode())
            choice = body["choices"][0]
            text = choice["message"].get("content") or ""
            if text.strip() and choice.get("finish_reason") != "length":
                with lock:
                    state["last_ok"] = time.time()
                return text, body.get("model")
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")
            if e.code == 429:
                m = re.search(r"try again in ([0-9.]+)s", detail)
                backoff(min((float(m.group(1)) + 2.0) if m else 20.0, 120.0))
                if time.time() - state["last_ok"] > IDLE_STOP:
                    wall["reason"] = "quota wall: " + detail[:200]
                    stop.set()
                    break
                continue
            raise RuntimeError(f"HTTP {e.code}: {detail[:200]}")
        except SystemExit:
            raise
        except Exception as e:  # timeout, reset, bad body
            if time.time() - state["last_ok"] > IDLE_STOP:
                wall["reason"] = f"{type(e).__name__}: {e}"
                stop.set()
                break
            backoff(5.0)
    raise SystemExit(3)


def letter(text):
    m = re.search(r"\b([ABCD])\b", text.strip().upper())
    return m.group(1) if m else None


def save(done):
    tmp = WORK.with_suffix(".tmp")
    tmp.write_text(json.dumps(done, indent=1, sort_keys=True), encoding="utf-8")
    tmp.replace(WORK)


def append_raw(row):
    with lock:
        with RAW.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
            f.flush()
            os.fsync(f.fileno())


def main():
    if not KEY:
        raise SystemExit("GROQ_API_KEY is not set")
    items = [json.loads(l) for l in ITEMS.read_text(encoding="utf-8").splitlines()
             if l.strip()]
    by_id = {i["item_id"]: i for i in items}
    done = json.loads(WORK.read_text()) if WORK.exists() else {}
    phases = ["cut", "kept"] if PHASE == "both" else [PHASE]
    todo = []
    for phase in phases:
        for item in items:
            key = f"{item['item_id']}::{phase}"
            rec = done.setdefault(key, {"item_id": item["item_id"], "phase": phase,
                                        "q": 20, "model": MODEL, "draws": [],
                                        "complete": False})
            if len(rec["draws"]) < 20:
                todo.append(key)
    log(f"start: {len(todo)} item-conditions to draw, {len(items)} items, "
        f"model {MODEL}, phases {phases}, workers {WORKERS}")

    def run(key):
        rec = done[key]
        item = by_id[rec["item_id"]]
        while not stop.is_set() and len(rec["draws"]) < 20:
            chain = len(rec["draws"])
            try:
                text, served = chat([{"role": "user",
                                      "content": prompt_for(item, rec["phase"])}])
            except SystemExit:
                break
            pick = letter(text)
            if pick is None:
                backoff(2.0)
                continue
            with lock:
                rec["draws"].append(pick)
                rec["served_model"] = served
                if len(rec["draws"]) == 20:
                    counts = [rec["draws"].count(l) for l in LABELS]
                    rec["counts"] = counts
                    rec["target_label"] = item["target"]["label"]
                    rec["recovered"] = counts[LABELS.index(item["target"]["label"])]
                    rec["complete"] = True
                    if rec["phase"] == "cut":
                        rec["passes"] = rec["recovered"] < 9
                save(done)
            append_raw({"item_id": item["item_id"], "phase": rec["phase"],
                        "chain": chain, "response": pick, "text": text,
                        "model": served})

    try:
        with ThreadPoolExecutor(max_workers=WORKERS) as pool:
            list(pool.map(run, todo))
    finally:
        save(done)
        complete = [k for k, v in done.items() if v.get("complete")]
        parts = [k for k, v in done.items() if not v.get("complete")]
        log(f"stop: complete {len(complete)}/{len(done)} item-conditions, "
            f"partial {len(parts)}, draws this run {state['calls']}"
            + (f", wall: {wall['reason']}" if wall else ""))
    if wall:
        log("wall reached; rerun later resumes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
