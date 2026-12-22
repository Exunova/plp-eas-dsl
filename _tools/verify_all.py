#!/usr/bin/env python3
"""Jalankan uji semua varian dan periksa berkas hasil serta PDF.

Nama  : Kemal Ardian
NIM   : 251524053
Kelas : 2B

Pemakaian (dari akar repo):
    python _tools/verify_all.py
"""
import importlib
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
VAR = BASE / "varian"
LAPORAN = BASE / "_tools" / "verifikasi_hasil.txt"


def pilih_python():
    try:
        importlib.import_module("lark")
        importlib.import_module("tree_sitter")
        importlib.import_module("tree_sitter_java")
        return sys.executable
    except ImportError:
        raise SystemExit(
            "ERROR: jalankan dengan Python yang punya lark, tree-sitter, "
            "dan tree-sitter-java. Pasang dari requirements.txt.")


def main():
    python = pilih_python()
    folders = sorted(p for p in VAR.iterdir() if p.is_dir())
    catatan = []
    ok = True
    for folder in folders:
        baris = []
        wajib = ["grammar.lark", "grammar.ebnf", "aturan.dsl", "contoh.java",
                 "pipeline.py", "uji.py", "hasil.txt"]
        hilang = [x for x in wajib if not (folder / x).exists()]
        if hilang:
            ok = False
            baris.append("GAGAL: berkas hilang " + ", ".join(hilang))
        hasil = folder / "hasil.txt"
        sebelum = hasil.read_text(encoding="utf-8") if hasil.exists() else None
        if hasil.exists():
            teks = hasil.read_text(encoding="utf-8")
            for kunci in ("PARSE TREE DSL (LARK)", "TREE-SITTER CST", "identifier,"):
                if kunci not in teks:
                    ok = False
                    baris.append("GAGAL: hasil.txt tanpa " + kunci)
        uji = folder / "uji.py"
        if uji.exists():
            r = subprocess.run([python, str(uji)], cwd=folder, capture_output=True,
                               text=True, encoding="utf-8")
            if r.returncode != 0 or "LOLOS" not in r.stdout:
                ok = False
                baris.append("GAGAL uji: " + r.stdout.strip()[-500:] + r.stderr.strip()[-500:])
            else:
                baris.append("uji: " + r.stdout.splitlines()[-1])
            sesudah = hasil.read_text(encoding="utf-8") if hasil.exists() else None
            if sebelum != sesudah:
                ok = False
                baris.append("GAGAL: hasil.txt berubah saat uji; commit hasil.txt terbaru")
        print(folder.name + ": " + " | ".join(baris))
        catatan.append(folder.name + ": " + " | ".join(baris))

    pdf = BASE / "Panduan_EAS_PLP_2B_Lengkap.pdf"
    if not pdf.exists():
        ok = False
        catatan.append("GAGAL: PDF utama tidak ada")
    else:
        data = pdf.read_bytes()
        if not data.startswith(b"%PDF-") or len(data) < 500000:
            ok = False
            catatan.append("GAGAL: PDF utama tidak valid atau terlalu kecil")
        else:
            catatan.append(f"PDF utama ok: {pdf.name} ({len(data)} byte)")

    arsip = BASE / "_build" / "pdf_varian"
    arsip_pdf = sorted(arsip.glob("Panduan_*.pdf")) if arsip.exists() else []
    if len(arsip_pdf) != len(folders) or any(
            not p.read_bytes().startswith(b"%PDF-") for p in arsip_pdf):
        ok = False
        catatan.append(
            f"GAGAL: arsip PDF varian tidak lengkap ({len(arsip_pdf)} dari {len(folders)})")
    else:
        catatan.append(f"Arsip PDF varian ok: {len(arsip_pdf)} berkas")

    catatan.append("SEMUA LOLOS" if ok else "ADA KEGAGALAN")
    LAPORAN.write_text("\n".join(catatan) + "\n", encoding="utf-8",
                        newline="\n")
    print(catatan[-1])
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
