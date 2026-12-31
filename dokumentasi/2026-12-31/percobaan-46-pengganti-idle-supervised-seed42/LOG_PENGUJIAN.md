# Log pengujian runtime tambahan

- Enam checkpoint Hybrid dan Supervised seed 42, 1337, dan 2025 diuji tiga ulangan untuk masing-masing kondisi diam dan gait ditopang.
- Setelah 13 run gait, preview sempat terputus dan pengujian dilanjutkan pada hari yang sama setelah sambungan pulih. Gait sudah berhenti sebelum jeda.
- Analisis idle dihitung ulang dengan jendela `t_w + 5` sampai `t_w + 65` detik. Hasil sebelumnya tidak digunakan sebagai ringkasan terkini.
- Satu run idle Supervised seed 42 diulang karena bukti preview dan snapshot sebelumnya tidak lengkap. Run baru dan log terkait digunakan; data run lama diganti atas permintaan pengguna.
- Audit data memeriksa 36 run, 108 hash, jendela ukur, identitas checkpoint, log preview, snapshot proses, serta sinkronisasi gait. Hasil: 36 lulus pemeriksaan data. Pemeriksaan snapshot proses tidak membuktikan bahwa beban proses lain tidak pernah berubah di luar waktu snapshot.
- Sesuai pilihan pengguna, suhu dan screenshot tidak dijadikan pembahasan hasil laporan; catatan teknis yang sudah tersimpan tetap dipertahankan.
- Package audit baca-saja memeriksa ulang 36 run dan 108 hash dengan toleransi 1e-6; tidak ditemukan perbedaan.
