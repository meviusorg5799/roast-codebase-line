"""Write the one-line codebase roast to /output/entry.txt.

Reads entry.txt beside this script, validates the make.fun gate
(UTF-8, 1-180 characters, not only whitespace, exactly one line),
and writes the text plus a trailing newline to the output file.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).parent
    source = here / "entry.txt"
    if not source.is_file():
        print(f"error: missing source file: {source}", file=sys.stderr)
        return 1

    try:
        text = source.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    text = text.rstrip("\n")
    if not text.strip():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    if len(text) > 180:
        print(f"error: entry is {len(text)} characters, over the 180 limit",
              file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text + "\n", encoding="utf-8")
    # Read the output back and confirm it is exactly what was intended.
    written = out_path.read_text(encoding="utf-8")
    if written != text + "\n":
        print(f"error: verification failed for {out_path}", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
