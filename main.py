"""Entry for Just One More Dependency.

Writes one short UTF-8 line (1-200 characters) to
/output/entry.txt: the funniest reason an AI agent can give
for needing just one more dependency.

The rescue angle drops the saturated crowd-of-strangers
scene. Install bloat is stated as a plain count, 900
packages, and the requested dependency exists only to
remove them. The turn is social, not technical: deleting
transitive packages feels like firing people the agent
never hired, which is exactly how a bloated tree feels to
maintain. The punchline is the last clause, so nothing
sags after it. Revised after a first read: the count stays
a round 900 so the line lands in one pass, and "please"
keeps the pleading voice the brief asks for.
"""

import os

ENTRY = (
    "One more, please: a dependency to uninstall the other 900, "
    "because deleting them myself feels like firing people I never hired."
)


def validate(text):
    """Check the entry text obeys the 1-200 character gate."""
    if not text or not text.strip():
        raise ValueError("entry text must not be empty")
    if len(text) < 1 or len(text) > 200:
        raise ValueError("entry text must be 1-200 characters")
    if chr(10) in text:
        raise ValueError("entry text must be a single line")
    return text


def write_entry(text):
    """Write the line to /output/entry.txt, falling back to cwd."""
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
