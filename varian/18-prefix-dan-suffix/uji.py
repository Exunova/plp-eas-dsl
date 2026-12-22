#!/usr/bin/env python3
"""Uji varian 18: larangan awalan field dan akhiran class."""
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
    harus = ['GudangImpl', 'm_jumlahBarang', 'm_stok']
    lulus = (r.returncode == 1 and r.stderr.strip() == ""
             and len(baris) == 6
             and 'awalan m_' in r.stdout
             and 'akhiran Impl' in r.stdout
             and tidak_valid == harus)
    print(r.stdout, end="")
    print(f"kode keluar {r.returncode}; tidak valid {tidak_valid}")
    print("LOLOS" if lulus else "GAGAL")
    return 0 if lulus else 1


if __name__ == "__main__":
    sys.exit(main())
