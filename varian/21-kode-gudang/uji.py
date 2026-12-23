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
        if "TIDAK VALID" in x] == ['ABCabMNOPY7', 'ABCabMNOPX77', 'ABCaBMNOPX7']
assert run(teks + teks).returncode == 2
assert run(teks.strip()[:-1]).returncode == 2
for nama in ("ABCabMMMMM0", "XYZazXXXXX9"):
    assert periksa("field", nama, aturan)[1] == "VALID"
for nama in ("ABCabLMMMM0", "ABCabXXXXY9", "ABCabXXXXX99"):
    assert periksa("field", nama, aturan)[1] == "TIDAK VALID"
print("LOLOS: aturan awal, perubahan, batas dan input salah")
