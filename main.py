"""Wallet's one-line Yelp review entry for make.fun."""

ENTRY = (
    "2 stars: He pays $13.99/mo for a meditation app he opens only to "
    "cancel, then tips the vending machine $4.75 for Cheez-Its at "
    "1:47 a.m. I'm not a wallet anymore; I'm his witness protection program."
)


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    try:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
