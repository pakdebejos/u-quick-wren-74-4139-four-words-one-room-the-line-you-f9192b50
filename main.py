# Four Words, One Room - make.fun entry (program/v1 harness).
# Variant B: the mother-in-law dinner-table backpedal, 109 chars.
# main.py writes exactly one line to /output/entry.txt, byte-stable.
# Pure stdlib, no network, no arguments; output is deterministic.
#!/usr/bin/env python3
"""Variant B: Four Words, One Room — family dinner, mother-in-law.

Writes one line of direct speech (plus one sentence of context) to
/output/entry.txt. Pure stdlib, no network, no arguments.
"""
import os

TEXT = "My mother-in-law asked how her cooking was. \"It's... better than last time \u2014 I mean, it's great, it's great.\""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
