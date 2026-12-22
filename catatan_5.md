# Refleksi

1. Prompt singkat di Langkah 1 hanya menghasilkan pembacaan dasar CSV tanpa perhitungan pendapatan per menu, total keseluruhan, maupun penyimpanan JSON. Prompt lengkap di Langkah 2 jauh lebih akurat karena memberi konteks mata kuliah, contoh baris bertanda kutip, batasan pustaka bawaan, dan target keluaran yang jelas. Bagian yang paling mengubah hasil adalah rincian struktur data beserta kewajiban encoding UTF-8 dan format ringkasan.json.

2. Kesalahan seperti pemecahan kolom yang keliru pada nilai ber-koma di K02 dan K04 sering tidak memunculkan error sintaks saat dijalankan. Perbedaan encoding seperti cp1252 pada tanda pisah K03 dan ketiadaan ensure_ascii=False pada JSON juga mudah terlewat jika hanya dicek sekilas. Tanpa membaca Modul 12 dan menjalankan percobaan di Langkah 3, masalah tersebut berisiko baru ketahuan setelah pengumpulan.
