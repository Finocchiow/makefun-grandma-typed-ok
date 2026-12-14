#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants.

Grandma types two letters, 'ok', in the family chat at 7:12 a.m.; six
AI assistants turn it into a 400-word brief before any human replies.
One counted mechanism, and the damage is already done by the last word.
The program writes that one line, and nothing else, to entry.txt.
"""
import os
from pathlib import Path

LINE = (
    "At 7:12 a.m. Grandma typed 'ok' in the family chat; six AI "
    "assistants summarized it into a 400-word brief before anyone "
    "replied."
)
GATE = 140


def validate(line: str) -> None:
    """Hold the line to the bounty gate: one line, at most 140 characters."""
    if not 1 <= len(line) <= GATE:
        raise ValueError(f"line is {len(line)} characters, gate is {GATE}")
    if "\n" in line or "\r" in line:
        raise ValueError("the joke must stay on one line")
    if not line.strip():
        raise ValueError("the joke must not be only white space")


def output_dir() -> Path:
    """The harness names the output directory; locally it is ./out."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))


def main() -> None:
    validate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)}/{GATE} characters")


if __name__ == "__main__":
    main()
