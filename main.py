"""One Line, 2027.

Writes a single sharp prediction about Bitcoin in 2027: a specific
price call with a twist -- the same banks that dismissed Bitcoin as
a bubble end up selling it back to you, packaged, for a fee.

Python 3 standard library only. Deterministic: the same bytes on
every run.
"""

LINE = (
    "In 2027 Bitcoin hits $250,000, and the bank that called it a "
    "bubble sells you a Bitcoin ETF for 2% a year."
)


import os
import sys


def resolve_output_path():
    """Output dir from MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    if not 1 <= len(LINE) <= 200:
        print(f"error: line is {len(LINE)} characters, must be 1-200",
              file=sys.stderr)
        sys.exit(1)
    if LINE != LINE.strip() or "\n" in LINE:
        print("error: line must be a single non-blank line",
              file=sys.stderr)
        sys.exit(1)

    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # Confirm what landed on disk is exactly the line, byte for byte.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE + "\n":
        print("error: read-back mismatch in entry.txt", file=sys.stderr)
        sys.exit(1)

    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
