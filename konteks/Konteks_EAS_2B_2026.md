# Konteks EAS PLP Teori 2B 2026

Disalin dari screenshot soal EAS yang diberikan. Screenshot hanya memuat bagian D (daftar soal)
dan potongan Soal 4. Isi bagian A, B, dan C tidak ikut terlihat.

## Ketentuan pengerjaan

- Sesi 1: Soal 1 dan 2 dikerjakan secara tertulis dan closed book.
- Sesi 2: Soal 3, 4, dan 5 dikerjakan menggunakan laptop dengan mengimplementasikan hasil
  perancangan pada Soal 1 dan 2. Implementasi DSL diperbolehkan memanfaatkan project starter yang
  sudah ada sebelumnya. Hasil pengerjaan dikumpulkan via
  https://s.id/JawabanEASPLPTeori2A-2B.
- Soal berdasarkan deskripsi kasus, aturan penamaan identifier, dan potongan source code pada
  bagian A, B, dan C.

## Soal 1 - Identifikasi Token dan Perancangan Regex (15 Poin)

Identifikasi token yang diperlukan dalam sintaks DSL. Selanjutnya, tentukan pola Regex untuk
mengenali token-token tersebut serta pola Regex untuk memvalidasi masing-masing dari empat
konvensi penamaan identifier pada bagian B.

## Soal 2 - Perancangan Grammar EBNF (25 Poin)

Rancang grammar menggunakan EBNF untuk mendefinisikan struktur sintaks DSL yang memungkinkan
pengguna menentukan aturan pemeriksaan penamaan identifier berdasarkan jenis identifier dan
konvensi penamaannya.

## Soal 3 - Implementasi Grammar dan Parsing (25 Poin)

Implementasikan grammar DSL yang telah dirancang menggunakan Lark. Jalankan proses parsing
terhadap contoh aturan DSL dan tampilkan parse tree yang dihasilkan. Selanjutnya, gunakan
Tree-sitter untuk melakukan parsing terhadap potongan source code pada bagian C. Tampilkan hasil
parsing dan identifikasi nama-nama identifier yang ditemukan berdasarkan jenisnya.

## Soal 4 - Implementasi Pipeline Interpreter (20 Poin)

Rancang dan implementasikan pipeline Interpreter yang menggunakan aturan DSL hasil parsing Lark
dan identifier hasil ekstraksi Tree-sitter. Interpreter harus dapat mencocokkan setiap identifier
dengan aturan penamaan yang sesuai dan menentukan status valid atau tidak valid. Diperbolehkan
memanfaatkan pipeline dari tugas DSL sebelumnya.

## Soal 5

Tidak muncul di screenshot. File `Simulasi_EAS_PLP_1-5_teman.pdf` menambahkan Soal 5 sebagai
latihan tambahan: memperbaiki nama yang gagal, mengganti aturan `local` menjadi camelCase,
memprediksi nama yang berubah status, dan menjelaskan mengapa jumlah pelanggaran saja belum cukup
untuk menguji program. Teks itu prediksi teman, bukan teks resmi.

## Batas yang belum diketahui

- Isi bagian A, B, dan C tidak ada di screenshot. Nama empat konvensi dan jenis identifier
  sebenarnya juga belum terlihat.
- Kuis terakhir memakai `UPPER_SNAKE_CASE` untuk konstanta. Simulasi teman memakai empat nama
  standar: PascalCase, camelCase, snake_case, UPPER_SNAKE_CASE.
- Starter kelas memakai istilah `class`, `atribut`, `method`; simulasi teman memakai `class`,
  `field`, `method`, `constant`, `local`.
