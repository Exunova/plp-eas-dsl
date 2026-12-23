"""Periksa keluaran CLI tanpa menimpa hasil.txt."""
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from pipeline import baca_aturan, buat_parser_dsl, periksa

HERE = Path(__file__).resolve().parent


def run(teks):
    with TemporaryDirectory() as folder:
        path = Path(folder) / "uji.dsl"
        path.write_text(teks, encoding="utf-8")
        return subprocess.run([sys.executable, "pipeline.py", str(path), "contoh.java"],
                              cwd=HERE, capture_output=True, text=True, encoding="utf-8")


teks = (HERE / "aturan.dsl").read_text(encoding="utf-8")
aturan = baca_aturan(buat_parser_dsl().parse(teks))
awal = run(teks)
baru = run((HERE / "aturan_uji.dsl").read_text(encoding="utf-8"))
assert awal.returncode == 1 and baru.returncode == 0
assert [x.split("|")[2].strip() for x in awal.stdout.splitlines()
        if "TIDAK VALID" in x] == ['tokoOnline', 'batasBeli', 'Stok', 'Jumlah', 'totalItem', 'Cetak']
assert run(teks + teks).returncode == 2
assert run(teks.strip()[:-1]).returncode == 2
assert aturan["parameter"] == ("camelCase", "warning")
assert aturan["class"] == ("PascalCase", "error")
assert "6 tidak valid, 1 error" in awal.stdout
assert "6 tidak valid, 0 error" in baru.stdout
assert run("check class uses PascalCase severity;").returncode == 2
print("LOLOS: aturan awal, perubahan, batas dan input salah")
