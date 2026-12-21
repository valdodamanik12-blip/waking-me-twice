"""Write one sleepy excuse to /output/entry.txt."""

import os

LINE = (
    "Five more minutes, please: I just fell asleep in my dream, "
    "and waking me twice should be illegal."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
