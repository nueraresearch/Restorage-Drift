#!/usr/bin/env python3
"""Fail when a citation or author metadata surface does not use Beebe, J.B.T."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUTHOR = "Beebe, J.B.T."
PROBLEMS = []


def report(surface, message):
    PROBLEMS.append(f"{surface}: {message}")


def read_text(relative):
    path = ROOT / relative
    if not path.is_file():
        report(relative, "missing file")
        return None
    return path.read_text(encoding="utf-8-sig")


def check_zenodo():
    relative = ".zenodo.json"
    text = read_text(relative)
    if text is None:
        return
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        report(relative, f"invalid JSON: {exc}")
        return
    creators = data.get("creators")
    if not isinstance(creators, list):
        report(relative, "missing creators list")
        return
    names = [item.get("name") if isinstance(item, dict) else None for item in creators]
    if names != [AUTHOR]:
        report(f"{relative} creators", f"expected {[AUTHOR]!r}, found {names!r}")


def check_readme():
    text = read_text("README.md")
    if text is None:
        return
    authors = re.findall(r"^\s*author\s*=\s*\{([^{}]*)\}\s*,?\s*$", text, re.M)
    if not authors:
        report("README.md BibTeX author", "missing author field")
    elif any(value != AUTHOR for value in authors):
        report("README.md BibTeX author", f"expected {AUTHOR!r}, found {authors!r}")
    bylines = re.findall(r"^([^\n]+?)\s+·\s+ORCID\b.*$", text, re.M)
    if bylines != [AUTHOR]:
        report("README.md byline", f"expected {[AUTHOR]!r}, found {bylines!r}")


def main():
    check_zenodo()
    check_readme()
    if PROBLEMS:
        for problem in PROBLEMS:
            print(f"AUTHOR DRIFT  {problem}", file=sys.stderr)
        print(f"check-author: {len(PROBLEMS)} surface(s) do not use {AUTHOR}", file=sys.stderr)
        return 1
    print(f"check-author: every citation and author metadata surface uses {AUTHOR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
