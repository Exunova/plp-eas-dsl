#!/usr/bin/env python3
"""Uji varian 02: penamaan, kata kunci Java, dan duplikat atribut."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    r = subprocess.run(
        [sys.executable, "pipeline.py", "aturan.dsl", "contoh.java"],
        cwd=HERE, capture_output=True, text=True, encoding="utf-8")
    (HERE / "hasil.txt").write_text(
        "$ python pipeline.py aturan.dsl contoh.java\n"
        + r.stdout.rstrip() + f"\n(kode keluar {r.returncode})\n",
        encoding="utf-8", newline="\n")

    baris = []
    for teks in r.stdout.splitlines():
        kolom = [x.strip() for x in teks.split("|")]
        if len(kolom) == 6 and kolom[0].isdigit():
            baris.append(kolom)
    tidak_valid = [x[2] for x in baris if x[4] == "TIDAK VALID"]
    harus = ["return", "static", "harga", "batasLulus", "HitungTotal"]
    lulus = (r.returncode == 1 and r.stderr.strip() == ""
             and len(baris) == 11 and tidak_valid == harus
             and "kata kunci Java" in r.stdout
             and "duplikat di class Produk" in r.stdout)
    print(r.stdout, end="")
    print(f"kode keluar {r.returncode}; tidak valid {tidak_valid}")

    r2 = subprocess.run(
        [sys.executable, "pipeline.py", "aturan.dsl", "contoh_tambahan.java"],
        cwd=HERE, capture_output=True, text=True, encoding="utf-8")
    (HERE / "hasil_tambahan.txt").write_text(
        "$ python pipeline.py aturan.dsl contoh_tambahan.java\n"
        + r2.stdout.rstrip() + f"\n(kode keluar {r2.returncode})\n",
        encoding="utf-8", newline="\n")
    baris2 = []
    for teks in r2.stdout.splitlines():
        kolom = [x.strip() for x in teks.split("|")]
        if len(kolom) == 6 and kolom[0].isdigit():
            baris2.append(kolom)
    tidak_valid2 = [x[2] for x in baris2 if x[4] == "TIDAK VALID"]
    harus2 = ["return", "static", "harga", "batasLulus"]
    lulus &= (r2.returncode == 1 and r2.stderr.strip() == ""
              and len(baris2) == 15 and tidak_valid2 == harus2
              and "kata kunci Java" in r2.stdout
              and "duplikat di class ProdukDuplikat" in r2.stdout)
    print(f"tambahan: {len(baris2)} identifier, tidak valid {tidak_valid2}, "
          f"kode keluar {r2.returncode}")

    print("LOLOS" if lulus else "GAGAL")
    return 0 if lulus else 1


if __name__ == "__main__":
    sys.exit(main())
