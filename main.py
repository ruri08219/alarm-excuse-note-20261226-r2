"""Write the alarm clock's excuse note to /output/entry.txt.

Two candidates were drafted against the judge brief (on-subject note,
big laugh, clock's own voice owning the blame, fast single line, fresh
twist):
  A) "Please excuse him: I screamed for nine straight minutes. He sat
     up, looked me dead in the display, said 'five more,' and lay back
     down like I was a suggestion."
  B) the line below — the clock confesses it chose mercy, which owns
     the blame harder and lands the twist in the last words.
Candidate B won: A deflects blame to the owner, B's clock proudly
takes it, matching criterion 3.
"""

import os

LINE = (
    "Sorry he's late: I rang at 6:30, saw him sleeping that peacefully, "
    "and thought, who am I to ruin the only thing he's good at? "
    "So I let him. My fault. My finest work."
)


def main() -> None:
    # Gate: UTF-8 text of 1-200 characters, not only whitespace.
    assert LINE.strip() and 1 <= len(LINE) <= 200, len(LINE)
    assert len(LINE.encode("utf-8")) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
