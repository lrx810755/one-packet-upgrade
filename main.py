"""make.fun one-line entry: "One Packet, One Genius Upgrade".

Run it and it drops the entry line into entry.txt under
$MAKEFUN_OUTPUT_DIR (or /output when that is unset), with no
trailing newline at the end of the file.
"""

import os
from pathlib import Path

# The entry line: 162 characters in UTF-8; the brief allows 1-180.
# Kept in two parts so the line stays readable in the source.
LINE = (
    "Drop the noodles into a spoonful of toasted sesame oil sizzling with smashed garlic and a pinch of sugar, "
    "then finish with cold pickled mustard greens for crunch."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
