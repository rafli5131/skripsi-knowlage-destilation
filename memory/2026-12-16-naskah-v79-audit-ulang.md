# Naskah v79 dan audit ulang, 16 Desember 2026

- **Ringkasan status:** tidak ada eksperimen atau sesi robot baru. Angka T01 sampai T45 tidak berubah. Naskah terbaru `Skripsi_KD_OP3_v80` (145 halaman; v80 hanya menambah sitasi Rossi, et al., 2024 di pembuka Subbab 1.1); titik bimbingan dosen tetap v44 (D37). Keputusan terakhir yang tercatat tetap D49.
- **Perubahan v79** (rincian di `CATATAN_SUNTING_v79.md` dan `AUDIT_v79.md` di folder naskah):
  - Setiap klaim yang belum berdasar diberi bukti: dasar 8 FPS (Lau dan Pottier, 2026, p. 12), register `dynamixel_power` (dokumentasi 19 Oktober), pengali ukuran *batch* (kode *loss* Ultralytics, referensi baru Ultralytics n.d.i).
  - Informasi berulang dipangkas: penyebutan pertama dipertahankan, berikutnya diganti rujukan subbab atau elaborasi (17 kasus).
  - Teori diselaraskan dengan kode: "rata-rata dua cabang *head*" dihapus karena YOLO11 tanpa `end2end` hanya punya satu cabang; AP Ultralytics memakai 101 titik dan aturan trapesium; distilasi kotak membandingkan *logit* DFL dengan Smooth L1.
  - Isi aturan seleksi terkunci (PROTOKOL_HYBRID_V2) ditulis di Lampiran G.2.
- **Tata letak:** tabel dan kode bersambung kini dipotong ulang dengan cara gabung, render tanpa potongan, lalu potong pada baris awal halaman berikutnya (`tata79` di `v79_tambal.py`). Hasil: 11 judul "(lanjutan)", semua di awal halaman.
- **Pekerjaan yang tersisa:** tanggal ujian, e-meterai pada PDF final, persetujuan pembimbing atas revisi sesudah v44.
