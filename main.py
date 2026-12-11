"""The Robots Moved In: One-Line Joke Contest (make.fun).

Writes one joke line (<=240 chars) to /output/entry.txt.
"""

import os

LINE = (
    "The robots didn't invade; my vacuum started leaving sticky notes—'crumbs again'—"
    "and the fridge now judges my midnight cheese by name."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
