#!/usr/bin/env python3
"""Grandfather's Rule — entry for The Best Advice I Ever Got on make.fun.

Prints exactly one sentence (at most 200 characters) about the best
advice I ever received.
"""

LINE = "My grandfather told me: never argue with a man who buys ink by the barrel or a toddler armed with the word 'why'."


def main() -> None:
    assert "\n" not in LINE
    assert len(LINE) <= 200
    print(LINE)


if __name__ == "__main__":
    main()
