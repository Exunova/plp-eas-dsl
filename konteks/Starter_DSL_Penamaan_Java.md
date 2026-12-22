# Starter DSL Penamaan Java

Ringkasan project starter kelas `Tugas Kelas PLP DSL Penamaan Java (untuk Kelas 2B)`. Starter
bukan soal EAS, tetapi menjadi titik awal sebelum kuis 21 Desember.

## Isi starter

- `kode/grammar.ebnf` dan `kode/grammar.lark`: grammar Java sederhana dengan pemeriksaan
  class (PascalCase), atribut (camelCase), dan method (camelCase).
- `kode/periksa.py`: parser Lark, Visitor yang memeriksa gaya nama, dan kode keluar 0 (valid),
  1 (ada pelanggaran), 2 (salah grammar).
- `kode/tree-sitter-penamaan/`: grammar Tree-sitter sederhana untuk subset Java yang sama.
- `kode/contoh/`: positif, negatif, dan salah sintaks.
- `latihan/L1` sampai `L10`: variasi konstanta, interface, parameter, package, larangan angka,
  panjang minimum, kata kerja method, modifier, method boolean, dan class bersarang.
- `bahan-belajar/`: Rangkuman Belajar, Latihan Improve, Lembar Hafalan.

## Bagian penting grammar EBNF starter

```
program      = kelas , { kelas } ;
kelas        = "class" , nama_kelas , "{" , { atribut | method } , "}" ;
atribut      = tipe , nama_atribut , ";" ;
method       = tipe , nama_method , "(" , ")" , "{" , "}" ;

nama_kelas   = pascal_case ;
nama_atribut = camel_case ;
nama_method  = camel_case ;

pascal_case  = huruf_besar , { huruf_besar | huruf_kecil | angka } ;
camel_case   = huruf_kecil , { huruf_besar | huruf_kecil | angka } ;
```

Di Lark, nama diterima dengan token `NAMA` longgar lalu gayanya diperiksa interpreter lewat
`parser.parse(nama, start=gaya)`. Akibatnya semua nama bisa dilaporkan walau ada yang salah,
sedangkan kesalahan struktur tetap menjadi kode keluar 2.

## Hubungan dengan kuis dan EAS

- Kuis 21 Desember melanjutkan starter: menambah konstanta `UPPER_SNAKE_CASE`, menolak reserved
  keyword Java, dan mendeteksi duplikat atribut.
- EAS meminta perancangan DSL aturan penamaan yang lebih umum: token, regex, EBNF, grammar Lark,
  Tree-sitter, dan pipeline interpreter. Simulasi teman memakai aturan berbentuk
  `check <jenis> uses <konvensi>;`.
- Varian 01 dan 02 di repo ini memakai aturan bentuk tersebut. Varian 02 menggabungkan ketiga
  perluasan dari kuis.
