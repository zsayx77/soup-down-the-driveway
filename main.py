"""Writes one loading screen tip for surviving everyday adult life."""

import os

TIP = "Tip: Splurge on trash bags; the cheap ones make you carry soup down the driveway by hand."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TIP + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(TIP + "\n")


if __name__ == "__main__":
    main()
