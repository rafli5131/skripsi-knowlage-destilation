# Hasil pemeriksaan angka naskah

Sumber naskah: salinan Markdown di `laporan/draf-7-bab` (Naskah skripsi tujuh bab).
Generator: `scripts/cek_angka_naskah.py`. Tidak ada pelatihan, evaluasi ulang, atau run robot.

- Sel angka diperiksa: **688** pada 24 tabel (6.2, 6.3, 6.4, 6.5, 6.6, 6.7, 6.8, 6.9, 6.10, 6.11, 6.12, 6.13, 6.14, 6.15, 6.16, 6.17, 6.18, 6.19, 6.20, 6.21, C.1, D.1, F.1, F.2).
- Sel cocok: **688**; tidak cocok: **0**.
- Angka turunan pada teks diperiksa: **31**; tidak cocok: **0**.

## Log per frame dan confusion matrix

- 24 dari 24 run: frame, latensi rata-rata, FPS efektif, CPU, dan RSS dari log per frame sama dengan T36.
- Confusion matrix Set Kamera 1 (dokumentasi/model/gabungan/confusion_matrix_empat_model_jumlah.csv): diagonal sama dengan TP T38, dan kolom terlewat ditambah salah kelas sama dengan FN T38: ya.
- Set Kamera 2 (T43, combined): TP + FN = jumlah label untuk setiap kelas dan model, sehingga diagonal, kolom FN, dan baris FP Gambar 6.15 dapat dibaca langsung dari T43: ya.

## Rincian per tabel

| Tabel | Sel | Cocok | Berkas sumber |
|---|---|---|---|
| 6.2 | 25 | 25 | `analisis_performa/tabel/T04_ablasi_kd_val.csv`<br>`analisis_performa/tabel/T28_selisih_kd_hybrid_val.csv` |
| 6.3 | 54 | 54 | `runs/kd/yolo11_tiny_pure_kd_v4_locked_seed42/results.csv`<br>`runs/kd/yolo11_tiny_pure_kd_v4_seed1337/results.csv`<br>`runs/kd/yolo11_tiny_pure_kd_v4_seed2025/results.csv`<br>`runs/kd_hybrid/yolo11_tiny_hybrid_full_seed1337/results.csv`<br>`runs/kd_hybrid/yolo11_tiny_hybrid_full_seed2025/results.csv`<br>`runs/kd_hybrid/yolo11_tiny_hybrid_full_seed42/results.csv`<br>`runs/supervised/yolo11_tiny_supervised_seed1337/results.csv`<br>`runs/supervised/yolo11_tiny_supervised_seed2025/results.csv`<br>`runs/supervised/yolo11_tiny_supervised_seed42_retry1/results.csv` |
| 6.4 | 8 | 8 | `analisis_performa/lab_server/verifikasi_jalur_test_20261113/ringkasan_per_kelompok.csv`<br>`analisis_performa/lab_server/verifikasi_jalur_test_20261116_teacher/ringkasan_per_model.csv` |
| 6.5 | 8 | 8 | `analisis_performa/tabel/T30_kd_hybrid_test_berpasangan.csv` |
| 6.6 | 9 | 9 | `analisis_performa/tabel/T06_akurasi_per_kelas.csv`<br>`analisis_performa/tabel/T31_kd_hybrid_test_per_kelas.csv` |
| 6.7 | 16 | 16 | `analisis_performa/tabel/T44_jalur_tunggal_op3_t38_t43.csv` |
| 6.8 | 16 | 16 | `analisis_performa/tabel/T44_jalur_tunggal_op3_t38_t43.csv` |
| 6.9 | 12 | 12 | `analisis_performa/lab_server/verifikasi_jalur_test_20261113/ringkasan_per_kelompok.csv`<br>`analisis_performa/lab_server/verifikasi_jalur_test_20261116_teacher/ringkasan_per_model.csv` |
| 6.10 | 12 | 12 | `analisis_performa/tabel/T30_kd_hybrid_test_berpasangan.csv` |
| 6.11 | 36 | 36 | `analisis_performa/tabel/T06_akurasi_per_kelas.csv`<br>`analisis_performa/tabel/T31_kd_hybrid_test_per_kelas.csv` |
| 6.12 | 12 | 12 | `analisis_performa/lab_server/verifikasi_jalur_test_20261113/ringkasan_per_kelompok.csv`<br>`analisis_performa/lab_server/verifikasi_jalur_test_20261116_teacher/ringkasan_per_model.csv` |
| 6.13 | 20 | 20 | `analisis_performa/tabel/T38_akurasi_op3_empat_model_260.csv`<br>`analisis_performa/tabel/T44_jalur_tunggal_op3_t38_t43.csv` |
| 6.14 | 20 | 20 | `analisis_performa/tabel/T44_jalur_tunggal_op3_t38_t43.csv` |
| 6.15 | 12 | 12 | `analisis_performa/tabel/T43_sensitivitas_label_52.csv` |
| 6.16 | 24 | 24 | `analisis_performa/tabel/T36_runtime_live_setara_per_run.csv` |
| 6.17 | 24 | 24 | `analisis_performa/tabel/T36_runtime_live_setara_per_run.csv` |
| 6.18 | 48 | 48 | `analisis_performa/tabel/T45_rincian_latensi_dan_cpu_op3.csv` |
| 6.19 | 32 | 32 | `analisis_performa/tabel/T36_runtime_live_setara_per_run.csv` |
| 6.20 | 20 | 20 | `analisis_performa/tabel/T45_rincian_latensi_dan_cpu_op3.csv` |
| 6.21 | 4 | 4 | `analisis_performa/tabel/T42_ablasi_teacher_yolo11s_val.csv` |
| C.1 | 192 | 192 | `analisis_performa/tabel/T36_runtime_live_setara_per_run.csv` |
| D.1 | 60 | 60 | `analisis_performa/lab_server/verifikasi_jalur_test_20261113/ringkasan_per_model.csv`<br>`analisis_performa/lab_server/verifikasi_jalur_test_20261116_teacher/ringkasan_per_model.csv` |
| F.1 | 12 | 12 | `analisis_performa/lab_server/verifikasi_jalur_test_20261113/ringkasan_per_kelompok.csv`<br>`analisis_performa/lab_server/verifikasi_jalur_test_20261116_teacher/ringkasan_per_model.csv` |
| F.2 | 12 | 12 | `analisis_performa/tabel/T43_sensitivitas_label_52.csv` |

## Angka turunan pada teks

| Angka | Letak | Perhitungan | Hasil | Status |
|---|---|---|---|---|
| 95,8% | Abstrak; Subbab 6.2.4 dan 7.1 | mAP50-95 KD hibrida / mAP50-95 teacher = 0,7469 / 0,7800 | 95,8% | cocok |
| 92,6% | Abstrak; Subbab 6.2.4 dan 7.1 | mAP50-95 supervised / mAP50-95 teacher = 0,7225 / 0,7800 | 92,6% | cocok |
| 85,0% | Abstrak; Subbab 6.2.4 dan 7.1 | mAP50-95 KD murni / mAP50-95 teacher = 0,6630 / 0,7800 | 85,0% | cocok |
| 31% | Subbab 4.1 dan 6.2.4 | parameter student / teacher = 810.649 / 2.590.425 | 31% | cocok |
| 37% | Subbab 6.2.4 dan 6.4.4 | GFLOPs student / teacher = 2,43 / 6,50 | 37% | cocok |
| 1,49 | Subbab 6.4.4 | latensi teacher / KD hibrida, diam = 96,24 / 64,70 | 1,49 | cocok |
| 1,34 | Subbab 6.4.4 | latensi teacher / KD hibrida, berjalan = 95,85 / 71,47 | 1,34 | cocok |
| 1,38 | Subbab 6.4.4 | FPS KD hibrida / teacher, diam = 13,60 / 9,88 | 1,38 | cocok |
| 1,27 | Subbab 6.4.4 | FPS KD hibrida / teacher, berjalan = 12,54 / 9,87 | 1,27 | cocok |
| 6,77 | Subbab 6.4.4 | latensi KD hibrida berjalan - diam = 71,47 - 64,70 | 6,77 | cocok |
| 83,68 | Subbab 6.5.3 | CPU teacher diam / 16 CPU logis = 1.338,90 / 16 | 83,68 | cocok |
| 13,39 | Subbab 6.5.3 | CPU teacher diam / 100% per CPU logis = 1.338,90 / 100 (setara jumlah CPU logis penuh) | 13,39 | cocok |
| 32,93 | Subbab 6.5.3 | CPU teacher - KD hibrida, diam (% satu CPU logis) | 32,93 | cocok |
| 29,77 | Subbab 6.5.3 | CPU teacher - KD hibrida, berjalan (% satu CPU logis) | 29,77 | cocok |
| 2,06 | Subbab 6.5.3 | selisih diam dalam % kapasitas = 32,93 / 16 | 2,06 | cocok |
| 1,86 | Subbab 6.5.3 | selisih berjalan dalam % kapasitas = 29,77 / 16 | 1,86 | cocok |
| 11,71 | Subbab 6.5.3 | RSS teacher - KD hibrida, diam (MiB) | 11,71 | cocok |
| 16,11 | Subbab 6.5.3 | RSS teacher - KD hibrida, berjalan (MiB) | 16,11 | cocok |
| 3,2% | Subbab 6.5.4 | selisih RSS diam / RSS teacher | 3,2% | cocok |
| 4,3% | Subbab 6.5.4 | selisih RSS berjalan / RSS teacher | 4,3% | cocok |
| 2,5% | Subbab 6.5.4 | selisih CPU diam / CPU teacher | 2,5% | cocok |
| 2,2% | Subbab 6.5.4 | selisih CPU berjalan / CPU teacher | 2,2% | cocok |
| 1,51 | Subbab 6.5.3 | laju replay KD hibrida / teacher, terendah dari lima varian | 1,51 | cocok |
| 2,07 | Subbab 6.5.3 | laju replay KD hibrida / teacher, tertinggi dari lima varian | 2,07 | cocok |
| 2,33 | Subbab 6.4.3 | P95 / median Tabel 6.18, terendah | 2,33 | cocok |
| 3,18 | Subbab 6.4.3 | P95 / median Tabel 6.18, tertinggi | 3,18 | cocok |
| 21 | Abstrak (sepertiga) | frame negatif Set Kamera 1 dengan FP pada KD hibrida (dari 60) | 21 | cocok |
| 17.090 | Tabel 6.1 UJ-KF-01 | jumlah kolom frames 24 run | 17.090 | cocok |
| 9,69 | Tabel 6.1 UJ-KNF-01 | FPS efektif terendah dari 24 run | 9,69 | cocok |
| 0,0297 | Subbab 6.2.3.1 | rata-rata selisih mAP50-95 VAL KD hibrida - supervised tiga seed | 0,0297 | cocok |
| 72,5% | Subbab 6.3.3.1 | anotasi gawang / seluruh anotasi TEST = 532 / 734 | 72,5% | cocok |
