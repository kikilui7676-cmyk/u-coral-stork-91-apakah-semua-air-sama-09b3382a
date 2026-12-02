#!/usr/bin/env python3
"""Entri make.fun: Apakah semua air sama?

Menulis satu baris jawaban (Bahasa Indonesia) ke
$MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only, deterministik:
setiap run menulis byte yang sama.
"""

import os

ENTRY = "Tidak \u2014 air punya KTP masing-masing: ikan air tawar mati di laut, ikan laut mati di sungai, padahal sama-sama H\u2082O."

# Gate kompetisi: entry.txt harus 1-140 karakter UTF-8, satu baris.
assert 1 <= len(ENTRY) <= 140, len(ENTRY)
assert "\n" not in ENTRY


def main():
    # Satu-satunya input adalah env var output dir; tanpa input lain,
    # tanpa jaringan, tanpa baca file luar — output selalu identik.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
