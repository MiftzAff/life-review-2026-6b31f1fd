"""One-line review of my own life in 2026 (161/200 chars), written to /output/entry.txt."""

import os

LINE = "★★☆☆☆ — The year's most relatable epic: one man, three expired coupons, a leaking tap he's still 'monitoring,' and a New Year's resolution in witness protection."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "wb") as fh:
            fh.write(LINE.encode("utf-8"))
    except OSError:
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(beside, "wb") as fh:
            fh.write(LINE.encode("utf-8"))
    print(LINE)


if __name__ == "__main__":
    main()
