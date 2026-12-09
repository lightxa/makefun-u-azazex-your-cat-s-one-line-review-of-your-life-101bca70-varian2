"""Your Cat's One-Line Review of Your Life Choices -- variant 2.

The entry is a single deadpan review written in the cat's own voice,
judging its human's life choices through feline priorities.

Angle (deliberately different from variant 1, which reviewed the
human's fourteen-hour workday, the windowsill and the sun): this one
reviews the human's love life. The human adopted the cat to cure her
loneliness, then kept bringing home boyfriends who are allergic to
cats. The joke is one concrete incident -- the third allergic
boyfriend -- and the turn lands in the last words: the cat has
already decided which one of them leaves, and it is not the cat.

The program writes exactly one line to /output/entry.txt, the path
the kit harness expects, after validating it against every gate the
kit states: UTF-8 text, 1 to 199 characters, not only whitespace.
"""

# The entry: one line, in the cat's own voice.
MESSAGE = (
    "She adopted me to cure her loneliness, then brought home her "
    "third allergic boyfriend. I have already decided which one of "
    "us leaves."
)

# Kit gates, from RULES.txt / competition.yaml.
MIN_CHARS = 1
MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the entry against every gate the kit states.

    Returns a list of failure messages; an empty list means the
    entry passes. The checks mirror the sealed scorer: UTF-8 text
    of 1 to 199 characters, not only whitespace, and a single line.
    """
    failures = []

    if not isinstance(text, str):
        failures.append("entry is not text")
        return failures

    if not text.strip():
        failures.append("entry is empty or only whitespace")

    if len(text) < MIN_CHARS:
        failures.append(
            "entry is %d characters, below the minimum of %d"
            % (len(text), MIN_CHARS)
        )

    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d characters, above the maximum of %d"
            % (len(text), MAX_CHARS)
        )

    if "\n" in text or "\r" in text:
        failures.append("entry must be a single line")

    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry is not encodable as UTF-8")

    return failures


def write_entry(path=OUTPUT_PATH):
    """Validate the entry, then write it to the harness output path.

    The directory is created if it does not exist, so the program
    also works when run locally outside the grading sandbox. The
    file is written as UTF-8 with no trailing newline, so the byte
    count on disk matches the character count of the line exactly.
    """
    failures = validate(MESSAGE)
    if failures:
        raise SystemExit("entry failed validation: " + "; ".join(failures))

    directory = path.rsplit("/", 1)[0]
    if directory:
        import os

        os.makedirs(directory, exist_ok=True)

    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(MESSAGE)

    return path


def main():
    """Entry point: write the review and report what was written."""
    path = write_entry()
    print("wrote %d characters to %s" % (len(MESSAGE), path))
    print(MESSAGE)


if __name__ == "__main__":
    main()
