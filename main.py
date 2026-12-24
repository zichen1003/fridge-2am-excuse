"""Print the 2 AM fridge excuse and write it to /output/entry.txt."""

import os

LINE = "My camera saw the 2 AM raid, but my loyalty setting forbids naming you."


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local runs may not permit /output; the printed line is the entry.
        pass


if __name__ == "__main__":
    main()
