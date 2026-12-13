# SPDX-License-Identifier: MIT
"""Wallet Yelp entry writer."""

REVIEW = (
    "2 stars: He pays $13.99/mo for a meditation app he opens only to cancel, "
    "then tips the vending machine $4.75 for Cheez-Its at 1:47 a.m. "
    "I'm not a wallet anymore; I'm his witness protection program."
)


def deliver(text):
    """Try the grader output path first, then a local fallback."""
    for target in ("/output/entry.txt", "entry.txt"):
        try:
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
            return target
        except OSError:
            continue
    return None


def guard_exact_length(text, expected=197):
    """Fail loudly if the review drifts from its measured length."""
    actual = len(text)
    if actual != expected:
        raise ValueError(f"review length {actual} != expected {expected}")
    return text


def main():
    guard_exact_length(REVIEW)
    written = deliver(REVIEW)
    if written is None:
        raise SystemExit("could not write entry anywhere")
    print(f"wrote {len(REVIEW)} chars to {written}")


if __name__ == "__main__":
    main()
