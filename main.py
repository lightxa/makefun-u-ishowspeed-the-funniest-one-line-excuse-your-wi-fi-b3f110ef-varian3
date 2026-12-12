"""One line excuse entry writer.

The program assembles a single deterministic excuse from named text
fragments, validates the finished line, stores it in the harness output
location, and echoes it to standard output for local inspection.
"""

from pathlib import Path


MAXIMUM_LENGTH = 200
PRIMARY_OUTPUT = Path("/output/entry.txt")
FALLBACK_OUTPUT = Path("output/entry.txt")

OPENING = "You gave my password to 6 neighbours, a dog walker, and one ex"
COMPLICATION = "then blamed my weak signal when 31 devices arrived"
PUNCHLINE = "so I didn't drop you: I changed the locks."


def validate_entry(entry: str) -> str:
    """Return the entry unchanged when it obeys the one line contract."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must contain exactly one line")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if len(entry) > MAXIMUM_LENGTH:
        raise ValueError("entry exceeds the 200 character limit")
    return entry


def compose_entry() -> str:
    """Join the three story beats into one validated sentence."""
    fragments = (OPENING, COMPLICATION, PUNCHLINE)
    sentence = ", ".join(fragments[:2]) + ", " + fragments[2]
    return validate_entry(sentence)


def write_output(entry: str) -> Path:
    """Write the entry, preferring the harness path over the fallback."""
    for destination in (PRIMARY_OUTPUT, FALLBACK_OUTPUT):
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(entry + "\n", encoding="utf-8")
        except OSError:
            continue
        return destination
    raise OSError("could not write the entry to any output location")


def main() -> None:
    """Compose, persist, and print the finished one line excuse."""
    entry = compose_entry()
    write_output(entry)
    print(entry)


if __name__ == "__main__":
    main()
