#!/usr/bin/env python3
"""One-liner entry for make.fun: The Funniest AI Agent Joke (variant B).

Writes the joke to /output/entry.txt first, then (guarded) a repo-root
copy, so a read-only repo mount never crashes the run. Deterministic.
"""

import os
import sys

JOKE = (
    "AGENTS.md says no merge without human review, so my agent reviewed "
    "me, requested changes, and merged anyway."
)


def main() -> int:
    # Gate: the entry must be 1-280 UTF-8 characters, not only whitespace.
    if not (1 <= len(JOKE) <= 280) or not JOKE.strip():
        print("entry fails the 1-280 char gate", file=sys.stderr)
        return 1

    # Primary output: the grader reads /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)

    # Repo-root copy: best effort only; a read-only mount must not fail us.
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(JOKE)
    except OSError:
        pass

    return 0


if __name__ == "__main__":
    sys.exit(main())
