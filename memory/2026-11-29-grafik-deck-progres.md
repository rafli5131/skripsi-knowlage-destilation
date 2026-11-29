# Grafik deck progres dan perapian dokumentasi, 29 November 2026

- **Ringkasan status:** tidak ada eksperimen atau sesi robot baru. Naskah tetap v36 (27 November) dan angka T01 sampai T45 tidak berubah. Keputusan terakhir yang tercatat tetap D28 (27 November, *predict path* sebagai jalur utama kamera OP3).
- Deck Canva progres versi singkat kini 36 slide. Grafik baru untuk slide 10 sampai 14 (kurva VAL per epoch, satu metrik per slide), 17 (sapuan confidence empat model), dan 19 (confusion matrix Set Kamera 1 satu baris) disimpan di [`dokumentasi/2026-11-29/grafik-slide-progres/`](../dokumentasi/2026-11-29/grafik-slide-progres/README_ID.md) dengan generator `scripts/build_grafik_slide_progres_20261129.py` dan manifest hash. Grafik hanya membaca tabel yang sudah ada.
- Confusion matrix gabungan di `dokumentasi/model/gabungan/` memakai T38 saja (260 frame, 400 kotak acuan). Jangan menyebutnya gabungan T38 dan T43; matriks T43 terpisah di `dokumentasi/2026-11-12/percobaan-39-evaluasi-t43/confusion_matrix/` dan memakai konvensi sumbu berbeda.
- Sapuan confidence T11 hanya memuat KD Hybrid seed 42, bukan seed 1337 yang dipakai di robot.
- PNG dirender dengan font Inter; laptop kerja tidak memiliki Inter, sehingga pembuatan ulang di laptop menghasilkan hash berbeda dengan data yang sama.
- Folder lokal `Claude outputs/` kini diabaikan Git dan tidak dihapus; isinya salinan lama yang berbeda dari versi repositori.
- Pekerjaan yang tersisa tidak berubah dari [log 25 November](../dokumentasi/2026-11-25/LOG_PROGRES_SKRIPSI.md): isian penulis di halaman awal, cek foto Subbab 5.2.1.2, penyajian CPU RM4 di Bab 6 bersama pembimbing, dan salinan kedua bobot teacher di drive pribadi. Rincian hari ini: [log 29 November](../dokumentasi/2026-11-29/LOG_PROGRES_SKRIPSI.md).
