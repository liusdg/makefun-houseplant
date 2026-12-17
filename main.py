#!/usr/bin/env python3
"""Entry for make.fun bounty: Houseplant's One-Line Complaint."""
import os

LINE = "Day 7. I'm a decorative twig now and I've started photosynthesizing pure spite. Please tell the fern I asked about her."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
