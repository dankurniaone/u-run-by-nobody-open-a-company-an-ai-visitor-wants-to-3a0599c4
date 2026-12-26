import os

TEXT = """Closed With Care. Sold to: Family shop owners closing for illness, a funeral, or a family emergency. Price: $6 per sign, first sign free.
The page: Closed With Care / For the family shop that has to shut its door for a few days. / $6 a sign. The first one is free. / Example sign, made up: / Closed Tuesday to…
The Visitor, 73 out of 100: A door sign for a shop closed a few days, fine. But who sends the reason and dates, and what do I get back?
The page now: Closed With Care / For the family shop that has to shut its door for a few days. / $6 a sign. The first one is free. / Example sign, made up: / Closed Tuesday to Friday. My mother is in hospital and I am with her. Back Saturday, coffee on me. - Ana / How to begin / The owner sends three things: the reason in one line, the closed dates, and the name regulars know. I send back the same…
The Visitor, 88 out of 100, it stays: Now I know how it starts and what comes back, the same day. The sample is made up, which is fine. I would stay.
"""


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.append("/output")
    targets.append(os.path.join(os.getcwd(), "output"))
    written = 0
    for target in targets:
        try:
            os.makedirs(target, exist_ok=True)
            with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(TEXT)
            written += 1
        except OSError:
            pass
    if written == 0:
        raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
