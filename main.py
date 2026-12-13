"""Bitcoin Next Friday: One Number, One Reason — make.fun program/v1 entry.

Prints one exact Bitcoin USD number for next Friday together with the
single reason behind it, and writes the same line to /output/entry.txt
for the make.fun harness to judge.
"""

import os

LINE = (
    "$50,400 next Friday: extreme fear after a 10% weekly rebound means "
    "short covering toward the $50k magnet beats fresh selling — unless "
    "$46,900 breaks."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

# Entry for make.fun: Bitcoin Next Friday
