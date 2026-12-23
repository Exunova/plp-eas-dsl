# 21. Kode Gudang

Setiap field adalah kode rak dengan tepat tiga kapital, dua huruf kecil, lima huruf M sampai X dan satu digit. Class memakai PascalCase dan method memakai camelCase.

[Panduan soal 1–5](../../_build/pdf_varian/Panduan_21_Kode_Gudang.pdf)

Y di posisi 10 melebihi X. Akhiran 77 menambah satu digit. B kapital di posisi 5 melanggar syarat huruf kecil. ABCabMNOPX7 lolos. Gunakan fullmatch agar seluruh nama diperiksa.

Ubah hanya field menjadi PascalCase. Ketiga kesalahan tadi menghilang karena pola baru menerima semua huruf dan angka setelah kapital pertama. Coba juga batas M dan X serta karakter di luarnya.

    python pipeline.py aturan.dsl contoh.java
    python pipeline.py aturan_uji.dsl contoh.java
    python uji.py
