"""What the Elevator Would Say: write the funniest one line a talking
elevator could say, in the elevator's own voice.

The program writes a single line to /output/entry.txt. The line is the
whole entry: the elevator calls out the one thing every passenger does --
pressing the call button twice, as if that hurries it up -- and answers
with deadpan patience. The joke lands on the first read, comes straight
from the elevator's own job (its buttons and its waiting), and belongs to
no other machine: only an elevator gets summoned, waits, and arrives
while its passenger is still jabbing at the button.
"""

import os

LINE = (
    "You pressed the button twice, like that makes me hurry. "
    "It doesn't. I was already coming."
)


def main() -> None:
    # The gate only accepts 1-120 characters of non-blank text on one line,
    # so refuse to write anything that would fail it instead of guessing.
    if not LINE.strip() or "\n" in LINE or not 1 <= len(LINE) <= 120:
        raise ValueError(
            f"entry line must be one line of 1-120 characters, got {len(LINE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
