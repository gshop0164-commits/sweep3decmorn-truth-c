"""One Sentence, One Unpopular Truth -- variant C (food / cooking / taste).

Writes a single brutally honest sentence about food to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only whitespace, exactly one sentence.
"""

import os

TRUTH = (
    "The secret ingredient in every family recipe is not love, it is butter, "
    "salt, and the fact that nobody dares to say it tastes average."
)


def validate(sentence: str) -> None:
    """Gate check: 1-200 chars, exactly one sentence (one terminal period)."""
    if not 1 <= len(sentence) <= 200:
        raise ValueError(f"sentence must be 1-200 chars, got {len(sentence)}")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(TRUTH)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TRUTH)


if __name__ == "__main__":
    main()
