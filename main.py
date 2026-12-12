"""One-line Yelp review, spoken by the noodles themselves."""

import os

# Two stars, and a dating verdict: he is not over anything yet.
LINE = (
    "★★☆☆☆ Would not date again: boiled me at 2:07, set my 3-minute timer, "
    "ignored it for his ex's voice note, ate me lukewarm typing 'I'm over "
    "it.' I'm the only thing here that's actually done."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
