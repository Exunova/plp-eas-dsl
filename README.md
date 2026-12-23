# Simulasi EAS PLP Teori 2B 2026

Nama  : Kemal Ardian
NIM   : 251524053
Kelas : 2B

Kumpulan varian proyek untuk bersiap EAS PLP dengan tema DSL pemeriksa penamaan identifier Java.
Semua studi kasus A/B/C adalah karangan sendiri karena isi bagian A/B/C dari kertas ujian tidak
diketahui. Setiap varian berdiri sendiri dan sudah diuji dengan Python, Lark, dan Tree-sitter.

Panduan belajar utama ada dalam satu PDF 116 halaman:
[Panduan_EAS_PLP_2B_Lengkap.pdf](<Panduan_EAS_PLP_2B_Lengkap.pdf>). Isinya sampul, daftar
varian dengan nomor halaman, lalu dua puluh bagian varian. PDF per varian tetap disimpan sebagai arsip
di `_build/pdf_varian/`.

Penekanan persiapan:
- Soal 1 dan 2 (tertulis): token, regex, EBNF, valid dan invalid contoh perintah.
- Soal 3 dan 4 (praktik): berkas di folder tiap varian siap disalin; PDF menjelaskan isi keluaran.
- Soal 5 adalah prediksi pengujian karena tidak ada di gambar soal.

## Konteks ujian dan kuis

Semua bahan asli yang menjadi dasar simulasi ada di [konteks/README.md](konteks/README.md):

- [Konteks_EAS_2B_2026.md](konteks/Konteks_EAS_2B_2026.md): salinan teks screenshot EAS, ketentuan
  dua sesi, dan detail Soal 1-4. Soal 5 tidak ada di screenshot dan dicatat sebagai prediksi.
- [Kuis_PLP_21_Des_2026.md](konteks/Kuis_PLP_21_Des_2026.md): salinan kuis terakhir 21 Desember
  2026 tentang konstanta, reserved keyword, dan duplikasi nama atribut.
- [Starter_DSL_Penamaan_Java.md](konteks/Starter_DSL_Penamaan_Java.md): ringkasan project starter
  kelas sebelum kuis/EAS.
- [Simulasi_EAS_PLP_1-5_teman.pdf](konteks/Simulasi_EAS_PLP_1-5_teman.pdf): simulasi 5 soal
  buatan teman beserta kunci. Bukan soal resmi dan bukan kebocoran.

## Varian

| Folder | Fokus | Hasil uji | Halaman di PDF lengkap |
|---|---|---|---|
| `varian/01-kasir-dasar` | `check ... uses ...`; class, field, method, constant, local | 10 identifier, 5 tidak valid | 2-7 |
| `varian/02-kuis-keyword-duplikat` | Tambahan kuis: konstanta, reserved keyword, duplikat atribut | 11 identifier, 5 tidak valid; uji tambahan 15 identifier, 4 tidak valid | 8-14 |
| `varian/03-java-lengkap` | 13 jenis deklarasi Java termasuk interface, enum, record, annotation, constructor, parameter, type parameter | 24 identifier, 8 tidak valid | 15-21 |
| `varian/04-sintaks-alternatif` | Sintaks `periksa ... pakai ...` dan jenis berbahasa Indonesia | 10 identifier, 5 tidak valid | 22-26 |
| `varian/05-konvensi-ketat` | Empat konvensi ketat: tanpa angka, tanpa kapital berurutan | 12 identifier, 7 tidak valid | 27-31 |
| `varian/06-uji-dan-error` | Komentar `//`, aturan kurang (`DILEWATI`), aturan ganda/rusak, source rusak | 10 identifier, 4 tidak valid, 2 dilewati | 32-36 |
| `varian/07-lingkup-deklarasi` | Lingkup bersarang, konstanta interface, for-each, try-with-resources, catch, lambda, duplikat per lingkup | 32 identifier, 5 tidak valid; uji duplikat 11 identifier, 1 tidak valid | 37-44 |
| `varian/08-package-dan-import` | Package dan import diabaikan; deklarasi tetap dibaca | 10 identifier, 5 tidak valid | 45-49 |
| `varian/09-larangan-angka` | Semua konvensi tanpa angka | 11 identifier, 6 tidak valid | 50-54 |
| `varian/10-panjang-minimum` | Nama minimal tiga karakter | 9 identifier, 5 tidak valid | 55-59 |
| `varian/11-konstruktor-dan-parameter` | Konstruktor dan parameter method | 11 identifier, 3 tidak valid | 60-65 |
| `varian/12-interface-dan-enum` | Interface, enum, enum_constant, field interface | 13 identifier, 2 tidak valid | 66-71 |
| `varian/13-modifier-dan-konstanta` | Urutan modifier `static final` | 12 identifier, 1 tidak valid | 72-77 |
| `varian/14-kata-kerja-method` | Method harus diawali kata kerja | 7 identifier, 2 tidak valid | 78-82 |
| `varian/15-method-boolean` | Method boolean diawali is/has/can | 11 identifier, 1 tidak valid | 83-88 |
| `varian/16-konvensi-campuran` | Konvensi per jenis dari DSL, bukan hardcode | 7 identifier, 2 tidak valid | 89-93 |
| `varian/17-nama-satu-huruf` | Nama satu huruf dan akronim | 10 identifier, 3 tidak valid | 94-98 |
| `varian/18-prefix-dan-suffix` | Larangan awalan dan akhiran nama | 6 identifier, 3 tidak valid | 99-104 |
| `varian/19-duplikat-konstanta` | Duplikat constant per class | 6 identifier, 1 tidak valid | 105-110 |
| `varian/20-generik-dan-anotasi` | Annotation, type_parameter, generic method | 11 identifier, 1 tidak valid | 111-116 |
| [varian/21-kode-gudang](varian/21-kode-gudang/) | Kode field dengan blok karakter tetap | 6 identifier, 3 tidak valid | [PDF 21](_build/pdf_varian/Panduan_21_Kode_Gudang.pdf) |
| [varian/22-severity-opsional](varian/22-severity-opsional/) | Severity opsional dengan default warning | 11 identifier, 6 tidak valid, 1 error | [PDF 22](_build/pdf_varian/Panduan_22_Severity_Opsional.pdf) |

Varian 21 dan 22 adalah suplemen mandiri di luar PDF utama dan generator DOCX 01–20.
Jalankan juga `python pipeline.py aturan_uji.dsl contoh.java` di folder masing-masing untuk melihat dampak perubahan aturan.

Ringkasan tertulis ada di [RINGKASAN_EBNF_REGEX.md](RINGKASAN_EBNF_REGEX.md).

## Isi tiap varian

```
varian/<nama>/
  aturan.dsl                 aturan DSL
  contoh.java                source code Java
  grammar.ebnf               jawaban tertulis Soal 2
  grammar.lark               jawaban praktik Soal 3
  pipeline.py                Lark + Tree-sitter + interpreter (Soal 3 dan 4)
  uji.py                     uji otomatis, menulis hasil.txt
  hasil.txt                  keluaran asli: parse tree, CST, tabel status
```

Beberapa varian punya berkas uji tambahan (`aturan_local_camel.dsl`, `contoh_rusak.java`,
`aturan_duplikat.dsl`, `aturan_rusak.dsl`, `contoh_tambahan.java`, `contoh_duplikat.java`,
`hasil_duplikat.txt`) yang dijelaskan di PDF.
DOCX sumber panduan ada di `_build/docx/`, arsip PDF per varian di `_build/pdf_varian/`.

## Menjalankan

Lingkungan yang dipakai: Python 3.12 dengan lark 1.3.1, tree-sitter 0.25.2, dan
tree-sitter-java 0.23.5. Dependensi ada di `requirements.txt`.

Dari akar repo:

```powershell
python -m pip install -r requirements.txt
python _tools/verify_all.py
```

Menguji satu varian:

```powershell
cd varian\01-kasir-dasar
python uji.py
```

Menjalankan pipeline langsung:

```powershell
python pipeline.py aturan.dsl contoh.java
```

Kode keluar: 0 semua valid, 1 ada nama tidak valid, 2 aturan atau source tidak dapat dipakai.

## Tree-sitter

Pipeline memakai `tree-sitter-java` untuk membaca source Java. Grammar Java resmi sudah mengenali
`static final`, method, local variable, dan deklarasi modern; yang disesuaikan ada di fungsi
ekstraksi `pipeline.py`. Padanan untuk grammar Tree-sitter sederhana milik starter (khusus
konstanta) ditulis di PDF varian 02. Varian 02 juga memakai tree-sitter-java untuk membaca source
yang memakai `return` dan `static` sebagai nama; ekstraksi deklarasi tetap berhasil.

## Membangun ulang panduan

1. Jalankan `_tools/verify_all.py` agar `hasil.txt` tiap varian terbaru. Skrip ini gagal jika
   `hasil.txt` berubah selama pengujian; commit berkas hasil yang baru lalu jalankan ulang.
2. Bangun DOCX tiap varian dengan Python yang punya `python-docx`:
   `python _tools/build_panduan.py`.
3. Ekspor semua DOCX ke PDF ke `_build/pdf_varian/`.
4. Gabungkan dengan cover dan indeks memakai Python yang punya `pymupdf` (tercantum di
   `requirements.txt`):
   `python _tools/build_panduan_lengkap.py`. Hasilnya `Panduan_EAS_PLP_2B_Lengkap.pdf`.
