#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Experiment E2 — render the public integer-factorization record.

Renders the published challenge/record table (hardcoded public constants,
from research note 02) as text. A data-shape check for the note — no
computation against any key, no capability of any kind.
"""
RECORDS = [
    # (name, bits, date, published effort)
    ("RSA-140", 463, "1999-02", "—"),
    ("RSA-155 / RSA-512", 512, "1999-08", "~8,000 MIPS-years"),
    ("RSA-200", 663, "2005-05", "—"),
    ("RSA-768", 768, "2009-12", "~1,500 CPU-years (Kleinjung et al.)"),
    ("RSA-250", 829, "2020-02", "~2,700 core-years (Boudot et al.)"),
]


def main():
    print("public general-composite factorization record (as published)")
    print("=" * 74)
    print("%-20s %5s  %-9s  %s" % ("number", "bits", "date", "effort (published)"))
    print("-" * 74)
    for name, bits, date, effort in RECORDS:
        print("%-20s %5d  %-9s  %s" % (name, bits, date, effort))
    print("-" * 74)
    bits, years = [], []
    for _, b, d, _ in RECORDS:
        years.append(int(d[:4]))
        bits.append(b)
    for i in range(1, len(RECORDS)):
        dy = years[i] - years[i - 1]
        db = bits[i] - bits[i - 1]
        if dy:
            print("step %d: %+d bits over %d years (%.1f bits/yr)"
                  % (i, db, dy, db / dy))
        else:
            print("step %d: %+d bits within the same year (rate undefined)"
                  % (i, db))
    print("\nextrapolating this curve is an EXTRAPOLATION — see research note 02")
    print("for what it does and does not license. Record data: public sources.")


if __name__ == "__main__":
    main()
