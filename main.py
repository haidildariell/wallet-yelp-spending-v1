"""Witness Protection Wallet — Wallet Yelp entry."""

import os

TITLE = "Witness Protection Wallet"


def entry_line():
    return "2 stars: He pays $13.99/mo for a meditation app he opens only to cancel, then tips the vending machine $4.75 for Cheez-Its at 1:47 a.m. I'm not a wallet anymore; I'm his witness protection program."


def main():
    line = entry_line()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass


if __name__ == "__main__":
    main()
