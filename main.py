#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""47 Tabs, One Typo — make.fun entry.

Writes a single line (1 to 200 characters) to /output/entry.txt:
the funniest reason an AI agent gives for opening 47 browser tabs
to fix a single typo: the agent treats the dictionary as a suspect
and demands one witness tab per open tab before blaming it.

Deterministic, standard-library only, no network, no input files.
"""

import os

ENTRY = "I opened 47 tabs because the typo was in 'definitely', and I needed 47 witnesses before accusing the dictionary of lying to me."
# 127 characters: inside the gate's 1-200 range, one line, no trailing newline.


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry length {len(ENTRY)} is outside 1-200 characters")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
