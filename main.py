"""AI-stocks-or-Bitcoin entry: one line, at most 180 characters.

Recipe: commit to a side with a mechanism - Bitcoin needs believers,
AI companies collect rent from every business afraid of being left
behind. Conviction, clarity, and a memorable rent metaphor.
Ran locally: 147 chars, inside the 180 limit.
"""

import os

LINE = (
    "AI stocks win the next year: Bitcoin needs believers, but AI "
    "companies are already collecting rent from every business "
    "afraid of being left behind."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
