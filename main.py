"""Write one Yelp-style review line (149 characters) to /output/entry.txt."""

import os

LINE = (
    "★☆☆☆☆ Your Sim here. Sul sul? No. You removed the pool ladder, "
    "watched me drown, then sold my urn for a hot tub. "
    "Would not be simulated by you again."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
