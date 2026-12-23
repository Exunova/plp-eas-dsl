# 22. Severity Opsional

Tim toko mengizinkan tingkat pelanggaran per jenis. Jika severity tidak ditulis, gunakan warning. Hanya pelanggaran error yang memblokir pemeriksaan. Parameter, field, dan method memakai camelCase. Class memakai PascalCase, konstanta UPPER_SNAKE_CASE dan variabel lokal snake_case. Package di luar cakupan.

[Panduan soal 1–5](../../_build/pdf_varian/Panduan_22_Severity_Opsional.pdf)

tokoOnline memicu error karena huruf awal kecil. Stok, Jumlah, Cetak, totalItem dan batasBeli memicu warning. Enam pelanggaran menghasilkan kode keluar 1. Sintaks rusak menghasilkan 2.

Ubah severity class menjadi warning. Keenam nama tetap bermasalah, tetapi kode keluar menjadi 0 karena tidak ada error. Jika kata severity ditulis tanpa level, Lark menolak input.

    python pipeline.py aturan.dsl contoh.java
    python pipeline.py aturan_uji.dsl contoh.java
    python uji.py
