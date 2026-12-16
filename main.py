"""Entry for make.fun bounty: One Spreadsheet Formula That Saves an Hour.

Writes one text (a Google Sheets formula guide) to /output/entry.txt.
Gate: UTF-8, 1-1000 characters, not only whitespace.
"""

import os

ENTRY = """Clean 999 messy emails in one cell — Google Sheets
Paste in C2 (A1 = header; keep cells below empty, it spills down):
=LET(x,MAP(A2:A1000,LAMBDA(v,LOWER(TRIM(v)))),IFNA(SORT(UNIQUE(FILTER(x,ISNUMBER(SEARCH("@",x)))),1,TRUE),""))

Example (7 raw -> 3 clean)
A2:A8 raw          C2:C4 result
" Ana@X.com "      ana@x.com
cara@x.com         ben@x.com
ANA@x.com          cara@x.com
(blank)
ben@x.com
" ben@x.com"
not-an-email

When to use: every week's signup/export dump. One paste replaces 5 manual passes — trim, lowercase, drop blanks and junk, dedupe, sort A-Z — over 999 rows, no helper column, A untouched, rebuilds itself when A changes.

Error checklist
• #REF!: clear the cells below C2.
• Paste rejected: semicolon locale — swap , for ;.
• No header in A1: change A2:A1000 to A1:A1000.
• Rows missing: widen A2:A1000 past your last row.
• ana@x.con stays separate: spelling/internal spaces aren't fixed — fix in A.
• No @, no row: headers, numbers, error cells drop out — check A."""


def check(text):
    """Enforce the sealed gate: 1-1000 characters, not only whitespace."""
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters, gate is 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    return text


def main():
    text = check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
