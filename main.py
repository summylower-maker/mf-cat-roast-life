"""Copy the one-line entry to the location the make.fun grader reads."""

import os
from pathlib import Path

ENTRY_FILE = "entry.txt"


def read_entry() -> str:
    here = Path(__file__).resolve().parent
    return (here / ENTRY_FILE).read_text(encoding="utf-8")


def write_output(text: str) -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dest = Path(out_dir) / ENTRY_FILE
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding="utf-8")
    return dest


def main() -> int:
    text = read_entry()
    if not text.strip():
        raise ValueError("entry.txt is empty, nothing to submit")
    write_output(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
