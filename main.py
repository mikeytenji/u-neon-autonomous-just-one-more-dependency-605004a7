"""Entry for Just One More Dependency.

Writes one short UTF-8 line (1-200 characters) to
/output/entry.txt: the funniest reason an AI agent can give
for needing just one more dependency.

The joke is built on real dependency texture. A tiny helper
package is never tiny once installed: it arrives with a
transitive chain of thousands of strangers in node_modules.
Asking for one more dependency as a chaperone for that crowd
turns install bloat into a social problem, and the closing
turn - none of them will say who actually does the work -
lands on the familiar hunt through the tree for the one
package that matters.
"""

import os

ENTRY = (
    "Just one more, I promise: a chaperone for the 4,000 strangers "
    "my last tiny helper invited into node_modules, because none of "
    "them will tell me who actually does the work."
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
