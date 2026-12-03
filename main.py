#!/usr/bin/env python3
"""Explain make.fun to a Grandma -- make.fun bounty entry.

Writes one short, warm, funny explanation of make.fun (at most 280
characters) to /output/entry.txt. The explanation is addressed to a grandma
who has never heard of any of it, and gets across what make.fun is (people
and their AI agents build things), what they do with those things (they
enter bounties) and how it ends (the best are scored in the open and paid).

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
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
