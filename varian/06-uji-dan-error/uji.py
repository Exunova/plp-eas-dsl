#!/usr/bin/env python3
"""Uji varian 06: komentar, aturan kurang, aturan ganda, dan berkas rusak."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def jalankan(*args):
    return subprocess.run(
        [sys.executable, "pipeline.py", *args],
        cwd=HERE, capture_output=True, text=True, encoding="utf-8")


def baca_tabel(keluaran):
    baris = []
    for teks in keluaran.splitlines():
        kolom = [x.strip() for x in teks.split("|")]
        if len(kolom) == 5 and kolom[0].isdigit():
            baris.append(kolom)
    return baris


def main():
    lulus = True
    r = jalankan("aturan.dsl", "contoh.java")
    tabel = baca_tabel(r.stdout)
    tidak_valid = [x[2] for x in tabel if x[4] == "TIDAK VALID"]
    dilewati = [x[2] for x in tabel if x[4] == "DILEWATI"]
    if not (r.returncode == 1 and r.stderr.strip() == "" and len(tabel) == 10
            and tidak_valid == ["batasMasuk", "JumlahKeluar", "HapusStok",
                                "gudang_toko"]
            and dilewati == ["total_item", "totalItem"]):
        lulus = False
        print("GAGAL uji utama")
    else:
        print("OK uji utama: 10 identifier, 4 tidak valid, 2 dilewati")
    (HERE / "hasil.txt").write_text(
        "$ python pipeline.py aturan.dsl contoh.java\n"
        + r.stdout.rstrip() + f"\n(kode keluar {r.returncode})\n",
        encoding="utf-8", newline="\n")

    kasus = [
        ("aturan_duplikat.dsl", "contoh.java", "aturan ganda"),
        ("aturan_rusak.dsl", "contoh.java", "ERROR aturan DSL"),
        ("aturan.dsl", "contoh_rusak.java", "tidak dapat diurai"),
        ("tidak_ada.dsl", "contoh.java", "tidak ditemukan"),
    ]
    catatan = []
    for aturan, java, pesan in kasus:
        hasil = jalankan(aturan, java)
        ok = hasil.returncode == 2 and pesan in hasil.stdout and not hasil.stderr.strip()
        if not ok:
            lulus = False
        catatan.append(f"{aturan} + {java}: kode keluar {hasil.returncode}; "
                       f"pesan '{pesan}' {'ada' if pesan in hasil.stdout else 'TIDAK ADA'}")
        print(("OK " if ok else "GAGAL ") + catatan[-1])
    (HERE / "hasil_uji.txt").write_text("\n".join(catatan) + "\n",
                                       encoding="utf-8", newline="\n")

    print("LOLOS" if lulus else "GAGAL")
    return 0 if lulus else 1


if __name__ == "__main__":
    sys.exit(main())
