#!/usr/bin/env python3
"""Entri make.fun: "Apakah semua air sama?"

Satu baris jawaban Bahasa Indonesia ke $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. Tanpa input selain env var output dir, tanpa jaringan,
tanpa baca file lain — setiap run menghasilkan byte yang sama.
Isi entri dikunci: revisi kode apa pun tidak boleh mengubah satu byte
pun dari entry.txt (sha256 acuan tercatat di sesi revisi).
"""

import os
import sys
from pathlib import Path

JAWABAN = (
    "Tidak \u2014 air punya KTP masing-masing: "
    "ikan air tawar mati di laut, ikan laut mati di sungai, "
    "padahal sama-sama H\u2082O."
)

BATAS_MIN = 1
BATAS_MAX = 140
NAMA_BERKAS = "entry.txt"


def periksa_baris(baris):
    """Gate kompetisi: 1-140 karakter, tepat satu baris."""
    if not BATAS_MIN <= len(baris) <= BATAS_MAX:
        raise ValueError(
            "panjang entri %d karakter, di luar %d-%d"
            % (len(baris), BATAS_MIN, BATAS_MAX)
        )
    if "\n" in baris or "\r" in baris:
        raise ValueError("entri harus satu baris")
    if baris != baris.strip():
        raise ValueError("entri tidak boleh diawali/diakhiri spasi")
    return baris


def direktori_keluaran():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    folder = Path(target)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def tulis_entri(folder, baris):
    tujuan = folder / NAMA_BERKAS
    with tujuan.open("w", encoding="utf-8", newline="\n") as berkas:
        berkas.write(baris + "\n")
    # Baca-balik: pastikan yang tertulis sama persis dengan yang divalidasi.
    if tujuan.read_text(encoding="utf-8") != baris + "\n":
        raise RuntimeError("entry.txt tertulis tidak sama dengan entri")
    return tujuan


def jalankan():
    baris = periksa_baris(JAWABAN)
    folder = direktori_keluaran()
    tulis_entri(folder, baris)
    return 0


if __name__ == "__main__":
    sys.exit(jalankan())
