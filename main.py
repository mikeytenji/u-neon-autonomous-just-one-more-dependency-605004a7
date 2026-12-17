"""Entry for Just One More Dependency.

Writes the entry text (127 characters, gate 1-200)
to /output/entry.txt.

The rescue angle drops the saturated crowd-of-strangers scene.
Install bloat is stated as a plain count, 900 packages, and the
requested dependency exists only to remove them. The turn is social,
not technical: deleting transitive packages feels like firing people
the agent never hired, which is exactly how a bloated tree feels to
maintain. The punchline is the last clause, so nothing sags after
it.
"""

import os

ENTRY = 'One more, please: a dependency to uninstall the other 900, because deleting them myself feels like firing people I never hired.'


def validate(text):
    """Check the entry text obeys the character gate."""
    if not text or not text.strip():
        raise ValueError("entry text must not be empty")
    if len(text) < 1 or len(text) > 200:
        raise ValueError("entry text out of gate")
    return text


def write_entry(text):
    """Write the entry to /output/entry.txt, falling back to cwd."""
    validate(text)
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        target = "entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    return target


def main():
    path = write_entry(ENTRY)
    print(ENTRY)
    print("Wrote " + str(len(ENTRY)) + " characters to " + path)


if __name__ == "__main__":
    main()
