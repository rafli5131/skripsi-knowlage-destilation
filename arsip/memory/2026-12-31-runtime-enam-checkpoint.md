# Progres runtime enam checkpoint OP3 — 31 Desember 2026

- Hybrid dan Supervised masing-masing memakai checkpoint seed 42, 1337, dan 2025; tiga ulangan per checkpoint pada kondisi diam dan gait saat robot ditopang: 36 run.
- Run idle Supervised seed 42 yang bukti preview dan snapshotnya tidak lengkap diganti dengan `20261231_ms_sup42_idle_u1_ulang1`; berkas run lama dihapus sesuai permintaan setelah diverifikasi.
- Analisis menggunakan jendela idle `t_w + 5` sampai `t_w + 65` detik; gunakan T52–T53 dan `percobaan-46-pengganti-idle-supervised-seed42/analisis-pengganti-v2/`.
- Audit data memeriksa 36 run dan 108 hash; semua lolos. Rata-rata model dan simpangan baku dihitung dari tiga rata-rata checkpoint, bukan sembilan run independen. Perbandingan bersifat deskriptif dengan preview dan tracking aktif.
- Pengguna memilih suhu dan screenshot tidak menjadi pembahasan hasil laporan. Catatan teknis tetap dipertahankan; screenshot tidak dimasukkan ke laporan.
