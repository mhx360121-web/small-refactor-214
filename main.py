#!/usr/bin/env python3
"""Writes one line: the commit message for a 'small refactor' that touched 214 files."""
import os

LINE = "refactor: small cleanup, no behavior change (214 files changed, 41,208 insertions(+), 41,197 deletions(-))"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
