#!/usr/bin/env python3
"""The Absurd Clause Contest — writes one absurd terms-of-service clause.

The clause is a single original English sentence (126 characters) of
deadpan legal boilerplate that quietly turns absurd: a Section 9.2
return-upon-termination clause for borrowed moonlight.
"""

import os

CLAUSE = (
    "Section 9.2: upon termination, the User shall return all borrowed "
    "moonlight in its original container, undamaged, by midnight."
)


def main():
    assert 1 <= len(CLAUSE) <= 200, "clause must be 1-200 characters"
    assert "\n" not in CLAUSE, "clause must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CLAUSE)


if __name__ == "__main__":
    main()
