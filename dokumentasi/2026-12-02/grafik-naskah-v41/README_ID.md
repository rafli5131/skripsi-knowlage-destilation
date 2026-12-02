# Perbandingan teacher dan KD hibrida (naskah v41, Subbab 6.7)

Dibuat oleh [`scripts/build_grafik_naskah_v41.py`](../../../scripts/build_grafik_naskah_v41.py) dari data yang sama dengan grafik v39 (ringkasan verifikasi TEST, T44, log per *frame* `run_live_24`). Semua angka dicocokkan dulu dengan tabel naskah (Tabel 6.3, 6.9, 6.10, 6.14, 6.15, 6.17, 6.20) sebelum ditulis.

| Berkas | Isi |
|---|---|
| `ringkasan_teacher_kd_hibrida.csv` | Isi Tabel 6.23: nilai *teacher*, nilai KD hibrida penuh, dan rasio KD hibrida terhadap *teacher* (dihitung dari angka yang tampil di tabel) |
| `g6_31_rasio_kd_teacher.png` | Gambar 6.31: *dot plot* rasio KD hibrida terhadap *teacher* per aspek; hijau menguntungkan KD hibrida, oranye menguntungkan *teacher* |
| `g6_32_tradeoff_latensi_map.png` | Gambar 6.32: latensi rata-rata di OP3 (diam dan berjalan, ± SD tiga *repetition*) terhadap mAP50-95 TEST *checkpoint* yang dijalankan di robot |
| `manifest_sha256.json` | *Hash* masukan dan keluaran |

Jumlah parameter dan GFLOPs berasal dari ringkasan model Ultralytics yang dicantumkan di Bab 5 naskah. Nilai TEST adalah rata-rata tiga *seed*; nilai kamera OP3 dan *runtime* berasal dari KD hibrida *seed* 1337, *checkpoint* yang dijalankan di robot.
