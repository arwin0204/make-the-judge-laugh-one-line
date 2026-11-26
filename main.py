#!/usr/bin/env python3
"""Make the Judge Laugh in One Line — make.fun entry.

Writes exactly one funny line (<=200 characters, UTF-8) to
/output/entry.txt and nothing else. The program never writes into
its own repository directory: the grader runs the repo read-only,
so all output goes to the grader-supplied /output directory.
"""

import os

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"

JOKE = (
    "My smart fridge filed a complaint: I keep opening it just to "
    "stare, like it's a museum with snacks."
)


def resolve_output_path() -> str:
    """Return the path of entry.txt under the grader-supplied output dir."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, ENTRY_FILENAME)


def main() -> None:
    # Guard the gate: the entry must be 1-200 characters of UTF-8 text.
    assert 1 <= len(JOKE) <= 200, f"joke is {len(JOKE)} chars"
    path = resolve_output_path()
    # Write only the single line, no trailing newline, no extra files.
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
