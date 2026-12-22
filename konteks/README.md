# Konteks Ujian dan Kuis

Folder ini menyimpan bahan asli yang menjadi dasar simulasi di `varian/`.

| Berkas | Isi |
|---|---|
| `Konteks_EAS_2B_2026.md` | Salinan teks soal EAS dari screenshot: ketentuan sesi, Soal 1-4, dan catatan Soal 5. |
| `Kuis_PLP_21_Des_2026.md` | Salinan teks kuis terakhir 21 Desember 2026: konstanta, reserved keyword, duplikat. |
| `Starter_DSL_Penamaan_Java.md` | Ringkasan project starter kelas dan titik awalnya sebelum kuis/EAS. |
| `Simulasi_EAS_PLP_1-5_teman.pdf` | Simulasi 5 soal buatan teman, lengkap dengan A/B/C dan kunci. Bukan soal resmi. |

## Peta ke varian

| Varian | Bagian dari konteks yang diwakili |
|---|---|
| `01-kasir-dasar` | Struktur 5 soal simulasi teman: DSL `check ... uses ...`, 5 jenis identifier, 4 konvensi. |
| `02-kuis-keyword-duplikat` | Kuis 21 Desember: konstanta UPPER_SNAKE_CASE, reserved keyword, duplikat atribut. |
| `03-java-lengkap` | Antisipasi source Java yang memakai interface, enum, record, annotation, constructor, parameter, type parameter. |
| `04-sintaks-alternatif` | Antisipasi token DSL yang berbeda dari tebakan simulasi. |
| `05-konvensi-ketat` | Antisipasi definisi empat konvensi yang lebih ketat di bagian B. |
| `06-uji-dan-error` | Antisipasi Soal 5 dan penanganan aturan kurang, aturan ganda, aturan rusak, source rusak. |
| `07-lingkup-deklarasi` | Latihan starter mengenai class bersarang dan deklarasi tersembunyi: konstanta interface, for-each, try-with-resources, catch, lambda. Duplikat dihitung per lingkup. |

Yang belum diketahui sampai ujian: isi sebenarnya bagian A (deskripsi kasus), B (empat konvensi dan
aturan penamaan), C (potongan source code), dan teks resmi Soal 5. Karena itu semua varian memakai
studi kasus buatan.
