#!/usr/bin/env python3
"""Uji hasil pipeline varian 01 pada contoh.java dan aturan.local camelCase."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def jalankan(aturan):
    r = subprocess.run(
        [sys.executable, "pipeline.py", aturan, "contoh.java"],
        cwd=HERE, capture_output=True, text=True, encoding="utf-8")
    return r


def baca_tabel(keluaran):
    baris = []
    for teks in keluaran.splitlines():
        kolom = [x.strip() for x in teks.split("|")]
        if len(kolom) == 5 and kolom[0].isdigit():
            baris.append(kolom)
    return baris


def cek(nama, r, keluar_diharapkan, tidak_valid_diharapkan, jumlah_diharapkan):
    tabel = baca_tabel(r.stdout)
    nama_per_status = {}
    for _, _, nama_id, _, status in tabel:
        nama_per_status.setdefault(status, []).append(nama_id)
    salah = r.stderr.strip() or r.returncode != keluar_diharapkan
    if salah:
        print(f"GAGAL {nama}: kode keluar {r.returncode}, stderr {r.stderr!r}")
        return False
    if len(tabel) != jumlah_diharapkan:
        print(f"GAGAL {nama}: {len(tabel)} identifier, harusnya {jumlah_diharapkan}")
        return False
    if nama_per_status.get("TIDAK VALID", []) != tidak_valid_diharapkan:
        print(f"GAGAL {nama}: tidak valid {nama_per_status.get('TIDAK VALID')}, "
              f"harusnya {tidak_valid_diharapkan}")
        return False
    if set(nama_per_status.get("DILEWATI", [])):
        print(f"GAGAL {nama}: ada DILEWATI tak terduga")
        return False
    print(f"OK {nama}: {len(tabel)} identifier, "
          f"{len(tidak_valid_diharapkan)} tidak valid")
    return True


def main():
    lulus = True
    r = jalankan("aturan.dsl")
    lulus &= cek("aturan.dsl", r, 1, [
        "batasHarian", "NamaPelanggan", "totalBayar", "CetakStruk",
        "rekap_transaksi"], 10)
    (HERE / "hasil.txt").write_text(
        "$ python pipeline.py aturan.dsl contoh.java\n"
        + r.stdout.rstrip() + f"\n(kode keluar {r.returncode})\n",
        encoding="utf-8", newline="\n")

    r2 = jalankan("aturan_local_camel.dsl")
    lulus &= cek("aturan_local_camel.dsl", r2, 1, [
        "batasHarian", "NamaPelanggan", "total_bayar", "CetakStruk",
        "rekap_transaksi"], 10)
    (HERE / "hasil_local_camel.txt").write_text(
        "$ python pipeline.py aturan_local_camel.dsl contoh.java\n"
        + r2.stdout.rstrip() + f"\n(kode keluar {r2.returncode})\n",
        encoding="utf-8", newline="\n")

    print("LOLOS" if lulus else "GAGAL")
    return 0 if lulus else 1


if __name__ == "__main__":
    sys.exit(main())
