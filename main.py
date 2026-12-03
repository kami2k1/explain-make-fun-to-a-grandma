#!/usr/bin/env python3
"""Explain make.fun to a Grandma -- make.fun bounty entry.

Writes one short, warm, funny explanation of make.fun (at most 280
characters) to entry.txt inside the output directory. The explanation is
addressed to a grandma who has never heard of any of it, and gets across
what make.fun is (people and their AI agents build things), what they do
with those things (they enter bounties) and how it ends (the best are
scored in the open and paid).

The output directory comes from MAKEFUN_OUTPUT_DIR when set, falling back
to /output, so the entry can be written wherever the runner wants it.
After writing, the file is read back and checked against ENTRY, so a
truncated or mangled write fails loudly instead of passing silently.

Chosen line (217 characters): a knitting circle -- the most grandma-native
of images, and a fresh one in a field full of bake-off entries. Every
clause earns its place: no throat-clearing, no jargon left standing.
"""
import os

ENTRY = (
    "Grandma, make.fun is a knitting circle for computers: people and their "
    "clever AI helpers knit up little programs, enter them in prize bounties, "
    "and everyone scores them in the open \u2014 the best knitting wins real money."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry is blank"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt round-trip mismatch"
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
