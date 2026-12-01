# Grafik naskah v38 (2 Desember 2026)

Folder ini berisi 28 grafik Bab 6 naskah `Skripsi_KD_OP3_v38` (Gambar 6.2 sampai 6.29; Gambar 6.1 adalah foto *preview*). Semua grafik dibuat ulang oleh [`scripts/build_grafik_naskah_v38.py`](../../../scripts/build_grafik_naskah_v38.py) dari berkas data di repo.

## Perubahan dari v37

- Resolusi 600 dpi, lebar 6,3 inci, huruf Calibri atau Carlito (metrik setara) agar tajam saat dicetak dan diperbesar.
- Tidak ada lagi grafik batang untuk perbandingan model. Data tiga *seed* memakai *box plot*; data satu nilai per model memakai *dot plot* (titik per model, digeser sedikit secara tegak agar angka tidak bertumpuk).
- Sumbu mendatar diperbesar mengikuti sebaran nilai dan tidak dimulai dari nol, sehingga selisih 0,001 sampai 0,01 terlihat. Angka rata-rata tertulis di samping setiap kotak atau titik, sehingga besar selisih dibaca dari angka, bukan dari panjang kotak.
- Satu grafik untuk satu gambar. Grafik per kelas dipecah per kelas (6.7 sampai 6.9), grafik kamera dipecah per metrik (6.10 dan 6.11), dan P/R/F1 kamera dipecah per set (6.19 dan 6.20).
- CPU tetap dalam persen kapasitas 16 CPU logis (0 sampai 100%), seperti v37 (D29).

## Daftar berkas

| Berkas | Gambar naskah | Data |
|---|---|---|
| `g6_02_lintasan_bola.png` | 6.2 | `bukti_kebutuhan/KF-03_id_pelacakan/bukti_id_bola_per_frame.csv` |
| `g6_03_val_per_epoch.png` | 6.3 | `runs/*/results.csv` (sembilan *run*) |
| `g6_04_box_map50_test.png`, `g6_05_box_map50_95_test.png` | 6.4, 6.5 | ringkasan verifikasi jalur TEST (kolom `resmi_*`) |
| `g6_06_box_selisih_map.png` | 6.6 | T30 |
| `g6_07` sampai `g6_09_box_map50_95_<kelas>.png` | 6.7 sampai 6.9 | T31 dan T06 |
| `g6_10_dot_kamera_map50.png`, `g6_11_dot_kamera_map50_95.png` | 6.10, 6.11 | T44 (`historical_valAP_predictPR`) |
| `g6_12_dot_kepekaan_map50_95.png` | 6.12 | T43 sensitivitas label |
| `g6_13_dot_jalur_map50_95.png` | 6.13 | T44 (dua jalur evaluasi) |
| `g6_14` sampai `g6_16_box_<metrik>_test.png` | 6.14 sampai 6.16 | ringkasan verifikasi jalur TEST |
| `g6_17_box_selisih_prf.png` | 6.17 | T30 |
| `g6_18_sapuan_confidence.png` | 6.18 | T11 |
| `g6_19_dot_prf_set1.png`, `g6_20_dot_prf_set2.png` | 6.19, 6.20 | T44 |
| `g6_21_confusion_set1.png`, `g6_22_confusion_set2.png` | 6.21, 6.22 | matriks kebingungan gabungan; T43 (TP, FN, FP) |
| `g6_23_dot_kepekaan_f1.png` | 6.23 | T43 sensitivitas label |
| `g6_24_latensi_fps.png`, `g6_25_runtime_per_waktu.png` | 6.24, 6.25 | T36 dan log per *frame* `run_live_24` |
| `g6_26_latensi_per_tahap.png` | 6.26 | T45 |
| `g6_27_cpu_rss.png`, `g6_28_replay_cpu.png` | 6.27, 6.28 | T36, T37, T45; CSV konversi CPU v37 |
| `g6_29_ablasi_teacher.png` | 6.29 | T42 |

Sebelum menggambar, skrip mencocokkan nilai yang juga ada di tabel naskah (T36, T15, dan ringkasan TEST). *Hash* SHA-256 setiap masukan dan keluaran dicatat di `manifest_sha256.json`.

## Menjalankan ulang

```
python scripts/build_grafik_naskah_v38.py
```

Skrip menolak menimpa grafik yang sudah ada. Pindahkan folder ini lebih dulu bila ingin membuat ulang.
