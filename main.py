"""Best One Line of Python — entry program.

Design description
------------------
The entry is a single line of Python that validates an IBAN the way banks do,
with no library and no lookup table:

1. Move the first four characters of the IBAN to the end.
2. Turn every letter into its number (A = 10, B = 11, ... Z = 35). That is
   exactly what int(c, 36) returns, so no mapping table is needed.
3. Read the resulting digit string as one big integer and check that it
   leaves remainder 1 when divided by 97 (the ISO 13616 mod-97 check).

The demo IBAN is the textbook-valid GB29 NWBK 6016 1331 9268 19, so the line
prints True. Change any single digit and it prints False: the check really
discriminates, it does not just print a constant.

This program writes that one line, exactly, to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt), with no
trailing newline, after checking the line is a single line of 1-500
characters. Python 3, standard library only.
"""

import os

LINE = "print((lambda s:int(''.join(str(int(c,36))for c in s[4:]+s[:4]))%97==1)('GB29NWBK60161331926819'))"


def validate(line: str) -> None:
    """Reject control characters and enforce the 1-500 character gate."""
    if any(ord(c) < 32 or ord(c) == 127 for c in line):
        raise ValueError("entry must not contain control characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 500:
        raise ValueError("entry must be 1-500 characters, got %d" % len(line))


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
