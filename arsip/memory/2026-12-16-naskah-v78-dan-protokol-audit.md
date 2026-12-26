# Naskah v78 dan protokol audit, 16 Desember 2026

- **Ringkasan status:** tidak ada eksperimen atau sesi robot baru, dan model tidak dilatih ulang. Angka T01 sampai T45 tidak berubah. Naskah terbaru `Skripsi_KD_OP3_v78` (145 halaman); titik bimbingan dosen tetap v44, sedangkan v45 sampai v78 revisi mandiri (D37). Keputusan terakhir yang tercatat D49.
- **Perubahan v77 sampai v78:**
  - Bab 3 disusun per rumusan masalah dengan tabel rancangan kosong.
  - Setiap persamaan dijelaskan perannya, asal hiperparameter dicantumkan, dan naskah menyatakan tidak ada *grid search*.
  - Backbone, neck, dan head dijelaskan dengan gambar dan tabel parameter; Saran menyebut YOLO26.
  - Laju belajar AdamW 0,001 bersandar pada Kingma dan Ba (2015) serta Loshchilov dan Hutter (2019), dan *patience* 30 pada Prechelt (1998).
  - Rincian ada di [log 25 November](../../dokumentasi/2026-11-25/LOG_PROGRES_SKRIPSI.md).
- **Tata cara audit naskah** kini baku di [`laporan/alat/PROTOKOL_AUDIT_LAPORAN.md`](../../laporan/alat/PROTOKOL_AUDIT_LAPORAN.md), termasuk daftar berkas yang diperbarui setiap ada progres. Panduan Skripsi FILKOM v3.0 (PDF) disimpan lokal di folder yang sama dan diabaikan Git karena hak milik FILKOM.
- **Judul "(lanjutan)"** dipakai untuk tabel dan kode yang terpenggal (D40, sesuai Panduan). Naskah tetap tidak menyebut kode T-nn (D30) maupun SHA.
- **Ruang kosong yang tersisa di tengah bab (v78):**
  - sekitar 11% sebelum Persamaan 3.2;
  - 12% sebelum Gambar 5.13 dan 23% sebelum Gambar 5.15;
  - 11% sampai 13% di beberapa halaman Bab 6 sebelum grafik.

  Semuanya karena objek besar atau persamaan yang tidak boleh dipisah.
- **Pekerjaan yang tersisa:** tanggal ujian, e-meterai pada PDF final, persetujuan pembimbing atas revisi sesudah v44, serta salinan kedua bobot teacher di drive pribadi.
