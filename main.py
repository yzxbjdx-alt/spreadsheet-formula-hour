"""Entry program for the make.fun bounty
"One Spreadsheet Formula That Saves an Hour".

Running this file writes the contest entry to /output/entry.txt
and prints the same text to stdout.
"""

import os

ENTRY = """FORMULA (Google Sheets, paste in C2):
=SORT(UNIQUE(FILTER(ARRAYFORMULA(LOWER(TRIM(SUBSTITUTE(A2:A1000,CHAR(160)," ")))),ARRAYFORMULA(TRIM(SUBSTITUTE(A2:A1000,CHAR(160)," ")))<>"")))
EXAMPLE — A2:A6 in, C2 spills out:
Ana@Mail.com␣ | ana@mail.com
bob@mail.com  | bob@mail.com
ANA@mail.com  | cara@mail.com
␣Cara@mail.com|
bob@mail.com  |
WHEN: a pasted mailing list (mine was 847 rows) full of duplicates, shouty caps and stray spaces — this returns one clean, sorted, de-duplicated list in a single cell, no helper columns, no drag-down. It also eats non-breaking spaces from web pastes and drops spaces-only rows, the two traps that make plain UNIQUE look broken.
ERROR CHECKLIST: #REF! = something already sits in C3:C1000, clear the spill area. #N/A = every row was blank, check you pasted into A. Plus-addresses (ana+news@) count as different people here — strip them first if your list treats them as one. Numbers stored as text sort oddly — this formula is for text lists."""

OUTPUT_PATH = "/output/entry.txt"
MAX_ENTRY_CHARS = 1000


def validate_entry(text=ENTRY, limit=MAX_ENTRY_CHARS):
    """Fail loudly if the entry ever grows past the contest limit."""
    length = len(text)
    if length > limit:
        raise ValueError(
            f"entry is {length} characters, over the {limit}-character limit"
        )
    if "FORMULA" not in text or "ERROR CHECKLIST" not in text:
        raise ValueError("entry is missing a required section")
    return length


def write_entry(path=OUTPUT_PATH, text=ENTRY):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return path


def main():
    validate_entry()
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
