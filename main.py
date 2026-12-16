"""Entry: One Spreadsheet Formula That Saves an Hour.

Writes the entry text to /output/entry.txt. Gate: UTF-8, 1-1000
characters, not whitespace-only.
"""

import os

ENTRY = """Clean 999 messy emails in one cell - Google Sheets
Paste in C2 (A1=header; keep cells below empty - results spill down):
=LET(x,MAP(A2:A1000,LAMBDA(v,LOWER(TRIM(v)))),IFNA(SORT(UNIQUE(FILTER(x,ISNUMBER(SEARCH("@",x)))),1,TRUE),""))

Example: 7 raw become 3 clean
raw A2:A8            -> result C2:C4
" Ana@X.com "        -> ana@x.com
cara@x.com           -> ben@x.com
ANA@x.com            -> cara@x.com
(blank)
ben@x.com
" ben@x.com"
not-an-email

When to use: weekly signup/export dump - one paste replaces 5 manual steps (trim, lowercase, drop blanks/junk, dedupe, sort A-Z) over 999 rows; no helper column, A untouched, results rebuild when A changes.

Errors:
#REF! below C2 filled -> clear it
Semicolon locale rejects paste -> commas become semicolons
No A1 header -> A2:A1000 becomes A1:A1000
Rows missing -> widen A2:A1000 past last row
Typo ana@x.con stays separate; spelling/inner spaces unfixed -> fix in A
No-@ rows (headers, numbers, error cells) dropped -> check A if rows vanish"""


def check(text):
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    assert text.strip(), "entry must not be whitespace-only"


def main():
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
