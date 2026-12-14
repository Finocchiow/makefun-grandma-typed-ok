#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants entry: writes the one line to entry.txt in the output dir."""
import os
from pathlib import Path

LINE = "At 7:12 a.m. Grandma typed 'ok' in the family chat; six AI assistants summarized it into a 400-word brief before anyone replied."
GATE = 140

def main() -> None:
    assert 1 <= len(LINE) <= GATE, len(LINE)
    assert "\n" not in LINE
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)}/{GATE} characters")

if __name__ == "__main__":
    main()
