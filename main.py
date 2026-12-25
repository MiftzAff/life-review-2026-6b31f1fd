"""One-line review of my own life in 2026 (177/200 chars), written to /output/entry.txt."""

import os

LINE = (
    "★★☆☆☆ — A slow-burn character study: the lead refreshes his bank app "
    "like a plot twist, calls instant noodles meal prep, and saves his big "
    "comeback for answering March's emails."
)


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
