"""Pitch a Game in One Line — entry program.

Writes one original pitch line (<=140 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line names the game (DEAD LETTER OFFICE), shows its hook
(delivering mail to the dead), and conjures a concrete moment of
play: opening a letter rewrites how its sender died — and one of
the letters is addressed to you.
"""

import os

LINE = (
    "DEAD LETTER OFFICE: you deliver mail to the dead \u2014 "
    "every letter you open rewrites how its sender died, "
    "and one is addressed to you."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    assert "\n" not in LINE, "pitch must be a single line"
    assert LINE == LINE.strip(), "pitch must not start or end with whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
