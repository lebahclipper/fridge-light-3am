"""Your Fridge Light Saw Everything at 3 A.M. — one-line entry.

The fridge light narrates: a concrete leftover, the mumbled excuse,
who gets blamed at breakfast, and a turn in the final clause.
"""

import os

# Built from the four beats the brief asks for, in order: the light
# switching on over a named leftover, the excuse mumbled mid-bite,
# the innocent who takes the blame at breakfast, and the turn.
BEATS = (
    "I light up at 3 a.m. for cold lasagna, eaten by hand: ",
    "'Just evening it out.' ",
    "At breakfast he'll blame the cat — ",
    "who, unlike him, was asleep on his pillow.",
)

LINE = "".join(BEATS)


def check_gate(text: str) -> None:
    """Mirror the sealed gate: UTF-8, 1-160 chars, one line, not blank."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-160")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # raises if not encodable


def main() -> None:
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
