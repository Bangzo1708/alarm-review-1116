"""One-line alarm clock review entry.

The review is a single fixed line: a sunrise-glow clock that was
supposed to wake its owner gently, reviewed by someone who has
clearly lost every negotiation with its snooze button since.
"""

# The entry text. Kept under the 140-character gate with room to
# spare, and written as a review of this one clock: its promised
# gentle glow, the exact time it turns on its owner, and the
# nine-minute terms its snooze button offers.
REVIEW = (
    "Bought it for the gentle sunrise glow; it chose violence at "
    "6:30, and its snooze button negotiates only in nine-minute "
    "hostage deals."
)


def main() -> None:
    """Write the review where the grader reads it.

    The harness provides /output, so this only creates the file
    inside it and never touches the directory itself.
    """
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
