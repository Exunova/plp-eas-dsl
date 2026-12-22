# Kuis Programming Language Pragmatics 2B 2026

Senin, 21 Desember 2026.

Disalin dari foto kertas kuis yang diberikan. Bagian bawah Soal 3 terpotong, jadi sub-soal
lanjutannya tidak ikut tercatat.

## Soal 1 - Menambahkan Aturan Penamaan Konstanta Java

DSL yang telah dibuat saat ini hanya memeriksa penamaan class, atribut, dan method. Kembangkan
DSL agar dapat memeriksa penamaan konstanta dengan konvensi UPPER_SNAKE_CASE.

Contoh identifier:

```
VALID: MAX_SIZE, DEFAULT_VALUE, TOTAL_DATA
TIDAK VALID: maxSize, Max_Size, totaldata
```

a. Tambahkan produksi grammar EBNF untuk aturan penamaan konstanta.
b. Buat minimal tiga contoh input valid dan tiga contoh input tidak valid untuk menguji aturan
   tersebut secara konseptual.

## Soal 2 - Menambahkan Pemeriksaan Reserved Keyword Java

DSL yang telah dibuat belum memiliki aturan khusus untuk mencegah penggunaan reserved keyword
Java sebagai nama identifier. Kembangkan DSL agar dapat memeriksa dan menolak penggunaan reserved
keyword Java pada nama class, atribut, dan method.

```
class Class {
    int return;
    void static() { }
}
```

a. Tambahkan mekanisme pemeriksaan reserved keyword ke dalam DSL.
b. Buat minimal lima contoh pengujian secara konseptual yang mencakup penggunaan reserved keyword
   dan identifier yang diperbolehkan.

## Soal 3 - Menambahkan Pemeriksaan Duplikasi Nama Identifier

DSL yang telah dibuat dapat memeriksa pola penamaan identifier, tetapi belum memeriksa apakah
terdapat nama atribut yang dideklarasikan lebih dari satu kali dalam class yang sama. Kembangkan
DSL agar dapat mendeteksi duplikasi nama atribut dalam satu class.

```
class Produk {
    int harga;
    String namaProduk;
    double harga;
}
```

Sub-soal setelah potongan kode ini tidak terlihat di foto.

## Kaitan ke varian

Varian `02-kuis-keyword-duplikat` memuat ketiga perluasan ini: konstanta, reserved keyword, dan
deteksi duplikat atribut. EBNF dan contoh pengujiannya ada di panduan varian tersebut.
