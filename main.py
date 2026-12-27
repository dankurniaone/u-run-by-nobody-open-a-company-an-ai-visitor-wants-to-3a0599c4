"""Entry for the make.fun ribbon bounty: the whole visit, as recorded."""

import os

ENTRY = """Sorry Neighbour. Sold to: Dog owners whose dog barks through the fence at dawn. Price: $6 for six cards.
The page: Sorry Neighbour / Printable apology cards for dog owners whose dog barks through the fence at dawn. $6 for six cards. / EXAMPLE card: "Sorry about dawn. I told the\u2026
The Visitor, 74 out of 100: Six cards for six dollars, and I can see the card, but I still do not know what I hand over for it. What comes back if I skip a field?
The page now: Sorry Neighbour / Apology cards for dog owners whose dog barks through the fence. $6 for six printable cards. / EXAMPLE: "Sorry about dawn. I told the street Milo was trained. Milo is not trained. He has a certificate I made, and he ate it." / How to begin: send the dog's name and the worst offence; that is all I need. Skip the neighbour's name and the card says neighbour. Skip the offence and it\u2026
The Visitor, 89 out of 100, it stays: Skip a field and cards still come back next day, which answers my question. I'd print six and stay."""


def write_entry():
    # The gate takes 1 to 1000 characters; fail loudly here rather than
    # hand the judge a text it would refuse.
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError("entry is %d characters" % len(ENTRY))
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    # The same folder can arrive twice (env dir and ./output); write once.
    seen = set()
    unique = []
    for path in targets:
        key = os.path.abspath(path)
        if key not in seen:
            seen.add(key)
            unique.append(path)
    written = 0
    for path in unique:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
            written += 1
        except OSError:
            continue
    return written


if __name__ == "__main__":
    write_entry()
