"""Funniest One-Line Review of Your Own Life in 2026.

One line, at most 160 characters, written to entry.txt.
Written as a star-rated critic's review of the year.
"""
import os

# The star rating up front makes it read as a review, and the
# unopened hobby gear is the specific detail that lands it;
# "character growth" is the critic's final sting.
# Kept under the limit so it reads aloud in one breath.
TEXT = (
    "2/5 stars: 365-day slow burn where the protagonist buys "
    "$400 of hobby gear, never opens it, and calls crying in a "
    "Trader Joe's parking lot \"character growth.\""
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 160, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
