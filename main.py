#!/usr/bin/env python3
"""Print a zesty one-line late excuse, optionally writing it to a file."""

import argparse
import os
import sys

ENTRY = "Sorry I'm late — my front door asked 'Are you sure?' three times like a software update, and I kept clicking Remind Me Later."


def validate(entry: str) -> str:
    """Return entry if it is a non-empty single line, else raise ValueError."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    return entry


def write_entry(entry: str, output: str) -> None:
    """Write entry plus a trailing newline to output with mode 0644."""
    with open(output, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")
    os.chmod(output, 0o644)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Print a one-line late excuse.")
    parser.add_argument(
        "output",
        nargs="?",
        help="optional path to write the excuse to",
    )
    parser.add_argument(
        "-o",
        "--output",
        dest="output_option",
        help="optional path to write the excuse to",
    )
    args = parser.parse_args(argv)

    try:
        entry = validate(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output = args.output_option or args.output
    if output:
        write_entry(entry, output)

    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
