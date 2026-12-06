"""One Line, 2027 — entry writer.

Writes a single bold prediction sentence to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when set).
"""

import os
import sys

LINE = (
    "In 2027 Bitcoin crosses $250,000, and the bank that warned you "
    "against it will sell it to you with a smile and a fee."
)


def choose_output_dir():
    """Honour OUTPUT_DIR, else /output when it exists, else ./output."""
    env_dir = os.environ.get("OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return "./output"


def main():
    line = LINE

    # Gate checks, mirroring the sealed scorer: UTF-8 text, 1-200
    # characters, not only whitespace, exactly one line.
    if not line or not line.strip():
        print("error: entry is blank", file=sys.stderr)
        return 1
    if len(line) > 200:
        print(f"error: entry is {len(line)} characters, over the 200 limit",
              file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    data = line.encode("utf-8")  # raises on any non-UTF-8 content

    out_dir = choose_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Write exactly the line, with no trailing newline.
    with open(path, "wb") as handle:
        handle.write(data)

    # Read it back and prove the bytes on disk are identical.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        print("error: file on disk does not match the entry line",
              file=sys.stderr)
        return 1
    text = written.decode("utf-8")
    if len(text) != len(line) or text.strip() != line.strip():
        print("error: round-trip text mismatch", file=sys.stderr)
        return 1

    print(f"Wrote {path} ({len(line)} characters, {len(data)} bytes)")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
