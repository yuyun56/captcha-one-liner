#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner.

Writes one line, spoken by a CAPTCHA challenge to the human trying to
prove they are not a robot, to /output/entry.txt. The gate: UTF-8 text
of 1 to 200 characters, not only white space, on a single line.
"""

from pathlib import Path

LINE = (
    "Select every traffic light, please — and don't worry if you miss "
    "the tiny sliver hiding in the corner square. Missing it is human. "
    "Only a robot would have caught it."
)


def validate(text: str) -> None:
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")


def main() -> None:
    validate(LINE)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
