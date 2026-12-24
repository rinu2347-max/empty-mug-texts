#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM - make.fun entry validator / fallback printer.
Stdlib only. Prints the one-line entry and validates: single line, <=160 chars.
"""
import pathlib, sys
FALLBACK = "3PM: It's me, your empty mug. You've stared at me 6 times like I'll refill myself. Spoiler: I'm a mug, not your coworker. Kettle. Now. \u2615"
def load():
    p = pathlib.Path(__file__).with_name("entry.txt")
    try:
        lines = [l.rstrip("\n") for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
        if len(lines) > 1:
            raise ValueError(f"entry.txt must hold exactly one line, got {len(lines)}")
        return lines[0] if lines else FALLBACK
    except OSError:
        return FALLBACK
def main():
    text = load()
    assert "\n" not in text, "entry must be one line"
    assert 0 < len(text) <= 160, f"entry must be 1..160 chars, got {len(text)}"
    print(text)
    print(f"OK: 1 line, {len(text)}/160 chars", file=sys.stderr)
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
