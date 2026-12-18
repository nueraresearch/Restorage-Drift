#!/usr/bin/env python3
"""Build the 29 reviewer emails (9 follow-up reviewers + 20 new) into a private outbox.

Amy Orben is excluded because her automatic reply says she will not action
review requests. Each message is separate; no mass To list.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
NEW = HERE / "NEW-REVIEWERS-20.md"
OLD = ROOT / "registration-pack" / "osf" / "first-paper-review" / "REVIEWER-EMAILS.md"
OUT = ROOT / "registration-pack" / "followup-analyses" / "outbox.json"

PREPRINT = "https://zenodo.org/records/25386527"
REPORT = "https://zenodo.org/records/25349321"
BRIEF = ("https://github.com/nueraresearch/Restorage-Drift/blob/main/"
         "review-packs/followup/THEORY-BRIEF.md")
PACK = "https://github.com/nueraresearch/Restorage-Drift/tree/main/review-packs/followup"

SIGN = "\nThank you,\n\nJeremy Beebe\nIndependent Researcher\n"

def parse_new():
    text = NEW.read_text(encoding="utf-8")
    blocks = re.split(r"\n(?=\d+\.\s)", text.split("## Iterated learning", 1)[1])
    out = []
    for block in blocks:
        m = re.match(r"(\d+)\.\s+(.+)", block)
        if not m:
            continue
        name_line = m.group(2).strip()
        # Name is before the first comma; description follows the comma.
        name = name_line.split(",")[0].strip()
        em = re.search(r"Email:\s*(\S+)", block)
        qs = re.search(r"Questions:\s*(.*?)(?:\n\n|\Z)", block, re.S)
        if not em or not qs:
            continue
        qtext = " ".join(qs.group(1).split())
        qparts = re.split(r"\((\d)\)\s*", qtext)
        # qparts: ['', '1', '...', '2', '...']
        questions = [qparts[i + 1].strip() for i in range(1, len(qparts), 2)]
        out.append({"name": name, "email": em.group(1), "questions": questions})
    return out


def parse_old():
    text = OLD.read_text(encoding="utf-8")
    sections = re.split(r"\n## \d+\.\s+", text)[1:]
    out = []
    for sec in sections:
        name = sec.splitlines()[0].strip()
        to = re.search(r"To:\s*(\S+)", sec)
        qs = re.findall(r"^[12]\.\s+(.+)$", sec, re.M)
        if to and qs:
            out.append({"name": name, "email": to.group(1), "questions": qs[:2]})
    return out


def body_new(rec):
    qs = "\n".join(f"{i+1}. {q}" for i, q in enumerate(rec["questions"]))
    return (f"Hello {rec['name']},\n\n"
            "I am sharing the revised theory preprint \"Restorage Drift\" and the "
            "completed paired confirmatory follow-up report. I would value your check "
            "on two focused points.\n\n"
            f"{qs}\n\n"
            "You do not need to read the whole paper. Start here:\n"
            f"- Revised preprint (DOI 10.5281/zenodo.25386527): {PREPRINT}\n"
            f"- One-page theory brief: {BRIEF}\n"
            f"- Completed follow-up report (DOI 10.5281/zenodo.25349321): {REPORT}\n"
            f"- Review pack and checklist: {PACK}\n\n"
            "Please answer question 1 first; question 2 is optional. A short answer "
            "with question numbers and one sentence each is enough. More detail is "
            "welcome. No edits or new work are needed; send comments by email. A reply "
            "in two to three weeks would help.\n" + SIGN)


def body_old(rec):
    qs = "\n".join(f"{i+1}. {q}" for i, q in enumerate(rec["questions"]))
    extra = ""
    if rec["name"].startswith("Daniël"):
        extra = " Thank you for your earlier comments; the revision incorporates them."
    return (f"Hello {rec['name']},\n\n"
            "You received an earlier review request about the Restorage Drift theory. "
            "The revised theory now has a citable preprint (v1.3.1), and the completed "
            "paired follow-up report is published. Two focused questions remain."
            f"{extra}\n\n"
            f"{qs}\n\n"
            "You do not need to read the whole paper. Start here:\n"
            f"- Revised preprint (DOI 10.5281/zenodo.25386527): {PREPRINT}\n"
            f"- One-page theory brief: {BRIEF}\n"
            f"- Completed follow-up report (DOI 10.5281/zenodo.25349321): {REPORT}\n"
            f"- Review pack and checklist: {PACK}\n\n"
            "Please answer question 1 first; question 2 is optional. A short answer "
            "with question numbers and one sentence each is enough. More detail is "
            "welcome. No edits or new work are needed; send comments by email. A reply "
            "in two to three weeks would help.\n" + SIGN)


def main():
    new = parse_new()
    old = parse_old()
    assert len(new) == 20, f"new reviewers parsed {len(new)}"
    assert len(old) == 10, f"old reviewers parsed {len(old)}"
    both = new + old
    emails = {r["email"] for r in both}
    assert len(emails) == len(both), "duplicate email address"
    messages = []
    for r in old:
        if r["name"] == "Amy Orben":
            continue
        messages.append({"group": "followup", "name": r["name"], "email": r["email"],
                         "subject": "Revised Restorage Drift preprint and completed paired follow-up report",
                         "body": body_old(r)})
    for r in new:
        messages.append({"group": "new", "name": r["name"], "email": r["email"],
                         "subject": "Review request: Restorage Drift preprint and completed paired follow-up report",
                         "body": body_new(r)})
    OUT.write_text(json.dumps(messages, indent=1) + "\n", encoding="utf-8")
    print("built", len(messages), "messages:", sum(m["group"] == "followup" for m in messages),
          "follow-up +", sum(m["group"] == "new" for m in messages), "new")
    for m in messages:
        print(" ", m["group"], "|", m["name"], "|", m["email"])
    print("skipped: Amy Orben (automatic reply: no review requests)")


if __name__ == "__main__":
    main()
