#!/usr/bin/env python3
"""Write the session-expired one-liner to /output/entry.txt.

The program is deterministic: it always emits the same single line,
creates the output directory if needed, and prints the line to stdout.
No arguments, no network, no randomness — the expiry is, unlike the
real thing, perfectly reproducible.
"""

from pathlib import Path

LINE = (
    "Log in again. Your session expired, your work is gone, "
    "and the autosave was, in hindsight, decorative."
)


def main() -> None:
    """Create /output, write the line with a trailing newline, and print it."""
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
