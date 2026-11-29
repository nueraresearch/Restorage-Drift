#!/usr/bin/env python3
"""Preflight for scratch-branch rehearsals: refuse to run on a dirty tree.

A rehearsal checks out a scratch branch, commits, tags, and finally restores with
`git checkout -f <branch>`. That restore discards uncommitted work in the branch it returns
to: on 2026-11-29 a rehearsal's own cleanup wiped the uncommitted `--inventory --verify`
changes it was about to exercise, and the loss surfaced on the next turn, after the run had
been reported as done. The restore belongs to whichever script performs it; what this module
adds is the precondition - a rehearsal is only safe to start from a tree with nothing
uncommitted, and untracked files count.

    python tests/rehearsal_guard.py     # prints the branch, or aborts and lists the changes
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)


def require_clean_tree() -> str:
    """Return the branch a rehearsal will restore to, or abort before anything is checked out."""
    if git("rev-parse", "--show-toplevel").returncode != 0:
        sys.exit("rehearsal: not a git checkout, so there is no branch to restore")
    changes = git("status", "--porcelain").stdout.strip()
    if changes:
        listed = "\n".join("  " + line for line in changes.splitlines())
        sys.exit("rehearsal: the tree has uncommitted changes, and the cleanup restores this\n"
                 "branch with git checkout -f, which would discard them:\n" + listed +
                 "\ncommit or stash, then rehearse")
    return git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()


if __name__ == "__main__":
    where = require_clean_tree()
    print(f"clean: {where}; a rehearsal may start and will restore to it")
