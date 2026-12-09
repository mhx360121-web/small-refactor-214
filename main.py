#!/usr/bin/env python3
"""Writes one line: the commit message for a 'small refactor' that touched 214 files."""
import os

LINE = "refactor: small cleanup, no behavior change (214 files changed, 41,208 insertions(+), 41,197 deletions(-))"

LIMIT = 140  # the competition caps the commit message at 140 characters


def main() -> None:
    assert len(LINE) <= LIMIT, f"message is {len(LINE)} characters, over the {LIMIT} cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
