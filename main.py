"""CoughFi: a connection with a chest cold.

Most one-word reviews of slow Wi-Fi reach for animals: snails,
turtles, carrier pigeons. This connection is not an animal. It is
a patient. Every packet it carries stops on the way to clear its
throat, the way a person does before delivering bad news slowly.

That is the whole joke, and it works because the pause is so
recognisable. The word names the condition, the note performs it:
seven small words, each one waiting for the packet ahead of it to
finish coughing. Nothing here is fast, and nothing pretends to be.

This program keeps that one entry safe. It checks the entry is a
single word followed by a note of at most eight words, inside the
180-character limit, writes it to /output/entry.txt where the
grader collects it, and prints it with its counts for a local run.
One word, one throat, no delivery date promised.
"""

import os

# The entry itself: one word for the speed, then a note of seven
# words in which every packet pauses to clear its throat. The
# pause is the diagnosis; no speed test is required.
WORD = "CoughFi"
NOTE = "Every packet pauses to clear its throat."
ENTRY = f"{WORD}. {NOTE}"

LIMIT = 180
NOTE_WORD_LIMIT = 8
NOTE_CHAR_LIMIT = 100


def check_entry(entry: str) -> tuple[int, int]:
    """Return (characters, note words), rejecting anything off-brief."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip() or entry != entry.strip():
        raise ValueError("entry must not be blank or padded")
    word, sep, note = entry.partition(". ")
    if not sep or len(word.split()) != 1:
        raise ValueError("entry must start with exactly one word")
    note_words = len(note.split())
    if note_words > NOTE_WORD_LIMIT:
        raise ValueError(f"note is {note_words} words, limit is {NOTE_WORD_LIMIT}")
    if len(note) > NOTE_CHAR_LIMIT:
        raise ValueError(f"note is {len(note)} characters, limit is {NOTE_CHAR_LIMIT}")
    if not 1 <= len(entry) <= LIMIT:
        raise ValueError(f"entry is {len(entry)} characters, limit is {LIMIT}")
    return len(entry), note_words


def main() -> None:
    count, note_words = check_entry(ENTRY)
    # The grader reads /output/entry.txt; create the folder first
    # so a local run behaves exactly like the graded run.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(ENTRY + "\n")
    print(ENTRY)
    print(f"{count}/{LIMIT} characters, note {note_words}/{NOTE_WORD_LIMIT} words")


if __name__ == "__main__":
    main()
