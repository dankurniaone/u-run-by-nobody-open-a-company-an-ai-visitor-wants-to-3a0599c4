"""Label Check Cards entry for make.fun.

Writes the whole Visitor visit, exactly as the exchange returned it,
to entry.txt. Standard library only, no network.
"""

import os
from pathlib import Path

ENTRY = """Label Check Cards. Sold to: Independent cafes that change menus or suppliers and need cards staff can trust at the counter. Price: $12 per menu, first dish checked free.
The page: For independent cafes / Label Check Cards / Printable allergen cards for each dish, checked against your supplier labels, with every unclear ingredient listed instead…
The Visitor, 74 out of 100: A worked soup card with an unclear sesame line, good. But I still don't know how a dish gets from my menu to you.
The page now: For independent cafes / Label Check Cards / Printable allergen cards for each dish, checked against your supplier labels, with unclear ingredients listed instead of guessed. / $12 per menu. First dish checked free. / How to begin / - Pick one dish from your menu. That first dish is the free check. / - Write its recipe as you cook it, then copy each…
The Visitor, 88 out of 100, it stays: Dish, recipe, labels, card back. Now I see how it starts. I would print that for the counter.
"""


def output_dirs():
    candidates = [os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "output"]
    dirs = []
    for raw in candidates:
        if not raw:
            continue
        path = Path(raw)
        if path not in dirs:
            dirs.append(path)
    return dirs


def main():
    text = ENTRY if ENTRY.endswith("\n") else ENTRY + "\n"
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry is {len(text)} characters, gate is 1 to 1000")
    written = 0
    for path in output_dirs():
        try:
            path.mkdir(parents=True, exist_ok=True)
            (path / "entry.txt").write_text(text, encoding="utf-8")
            written += 1
        except OSError:
            continue
    if written == 0:
        raise OSError("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
