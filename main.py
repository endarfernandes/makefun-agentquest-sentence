import os

SENTENCE = (
    "Give each daily check-in a streak badge that upgrades to a "
    "rarer badge at 7, 30 and 100 days in a row, so one missed day "
    "breaks the visible streak on the user's profile."
)


def main():
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
