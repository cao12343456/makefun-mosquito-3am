"""Entry writer for the 3 AM mosquito one-liner bounty.

Writes the one-line entry text to entry.txt in the output directory.
"""

import os

ENTRY = "At 3 AM the mosquito found me like room service I never ordered."


def output_dir():
    # Prefer the mounted /output volume; fall back to a local folder.
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def main():
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
