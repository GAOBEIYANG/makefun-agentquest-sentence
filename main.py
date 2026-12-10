#!/usr/bin/env python3
"""Entry for make.fun bounty: One Sentence to Grow AgentQuest.

Writes one sentence -- our best idea for more badge mints and more
daily check-ins -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: same bytes on every run.
"""

import os

SENTENCE = (
    "Give every check-in a streak shield to protect one missed day, "
    "and let each protected streak unlock a rarer badge variant, "
    "so missing a day costs something real and returning feels like "
    "saving a collection instead of restarting one."
)


def main() -> None:
    # Output dir is /output in the grader sandbox; honour the env override
    # locally so the same code can be tested without root.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"sentence is {len(text)} chars"
    assert text.strip(), "sentence must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
