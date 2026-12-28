# Peta data mentah dan hasil untuk sidang

Halaman ini menunjukkan letak data mentah dan hasil olahan untuk setiap tabel dan gambar hasil di naskah v85. Pasangannya untuk kode adalah [`PETA_KODE_PROGRAM.md`](PETA_KODE_PROGRAM.md).

Folder data dan hasil tidak dipindah. Ratusan manifest SHA-256, skrip pembangun tabel dan grafik, serta [`scripts/cek_angka_naskah.py`](scripts/cek_angka_naskah.py) membaca jalur yang tetap, sehingga pemindahan akan memutus jejak bukti. Pada 28 Desember 2026, skrip tersebut dijalankan ulang terhadap salinan naskah v85: 688 sel angka pada 24 tabel dan 31 angka turunan di teks cocok dengan berkas sumbernya, tanpa satu pun selisih ([ringkasan](dokumentasi/2026-12-01/jejak-angka-naskah/RINGKASAN.md)).

Cara membaca kolom:

- **Hasil olahan** adalah tabel bernomor di repositori (T01 sampai T45, masing-masing dalam Markdown dan CSV) atau ringkasan evaluasi.
- **Data mentah** adalah berkas asal yang diolah menjadi hasil tersebut.
- Tanda **(lokal)** berarti berkas tidak masuk Git dan hanya ada di laptop, server lab, atau komputer OP3. Folder di repositori hanya memuat metadata, manifest, dan SHA-256-nya.

## 1. Tabel dan gambar hasil di naskah

Nama berkas grafik Bab 6 tercantum di [bagian 2](#2-berkas-grafik-bab-6).

| Di naskah | Isi | Hasil olahan | Data mentah |
|---|---|---|---|
| Tabel 6.1, Gambar 6.1 | Kasus uji KF-01 sampai KF-05 dan KNF-01, *preview* empat model | [`bukti_kebutuhan/`](bukti_kebutuhan/README.md), [`kasus_uji_kf_knf.csv`](bukti_kebutuhan/kasus_uji_kf_knf.csv) | Tangkapan *preview* di [`KF-05_preview/`](bukti_kebutuhan/KF-05_preview/README.md); log 24 *run* di [`bukti_kebutuhan/log/`](bukti_kebutuhan/log/README.md) |
| Gambar 6.2 | Lintasan bola ber-ID 2 | [`KF-03_id_pelacakan/`](bukti_kebutuhan/KF-03_id_pelacakan/README.md) | [`bukti_id_bola_per_frame.csv`](bukti_kebutuhan/KF-03_id_pelacakan/bukti_id_bola_per_frame.csv), log sesi di [`bukti_kebutuhan/log/pelacakan_percobaan_27/`](bukti_kebutuhan/log/pelacakan_percobaan_27/) |
| Tabel 6.2 | Penyaringan varian *student* pada VAL | [T04](analisis_performa/tabel/T04_ablasi_kd_val.md), [T28](analisis_performa/tabel/T28_selisih_kd_hybrid_val.md) | JSON evaluasi VAL di [`runs/val_ablation/`](runs/val_ablation/) |
| Tabel 6.3, Gambar 6.3 | *Epoch* terbaik dan kurva VAL per *epoch* | Kolom `metrics/mAP50-95(B)` pada `results.csv` | `results.csv` sembilan *run* di [`runs/supervised/`](runs/supervised/), [`runs/kd_hybrid/`](runs/kd_hybrid/), [`runs/kd/`](runs/kd/) |
| Tabel 6.4, Gambar 6.4 dan 6.5 | mAP50 dan mAP50-95 pada TEST | [Verifikasi jalur TEST *student*](analisis_performa/lab_server/verifikasi_jalur_test_20261113/RINGKASAN.md) dan [*teacher*](analisis_performa/lab_server/verifikasi_jalur_test_20261116_teacher/RINGKASAN.md), [T05](analisis_performa/tabel/T05_akurasi_test_keseluruhan.md) | Metrik per *checkpoint* di [`runs/final_test/`](runs/final_test/); himpunan data TEST dan bobot model (lokal) |
| Tabel 6.5, Gambar 6.6 | Selisih berpasangan mAP KD hibrida dikurangi *supervised* | [T30](analisis_performa/tabel/T30_kd_hybrid_test_berpasangan.md) | Sama dengan Tabel 6.4 |
| Tabel 6.6, Gambar 6.7 sampai 6.9 | mAP50-95 per kelas pada TEST | [T06](analisis_performa/tabel/T06_akurasi_per_kelas.md), [T31](analisis_performa/tabel/T31_kd_hybrid_test_per_kelas.md) | Sama dengan Tabel 6.4 |
| Tabel 6.7, Gambar 6.10 dan 6.11 | mAP pada citra kamera OP3 (*predict path*) | [T44](analisis_performa/tabel/T44_jalur_tunggal_op3_t38_t43.md) | [`runs/op3_single_path_eval/`](runs/op3_single_path_eval/); *frame* dan label Set Kamera 1 dan 2 (lokal, lihat bagian 3) |
| Tabel 6.8, Gambar 6.12 | mAP50-95 kamera OP3 menurut jalur evaluasi | [T44](analisis_performa/tabel/T44_jalur_tunggal_op3_t38_t43.md) | Sama dengan Tabel 6.7 |
| Tabel 6.9, Gambar 6.13 sampai 6.15 | *Precision*, *recall*, F1 pada TEST | Sama dengan Tabel 6.4 | Sama dengan Tabel 6.4 |
| Tabel 6.10, Gambar 6.16 | Selisih berpasangan P, R, F1 | [T30](analisis_performa/tabel/T30_kd_hybrid_test_berpasangan.md) | Sama dengan Tabel 6.4 |
| Tabel 6.11 | P, R, F1 per kelas pada TEST | [T06](analisis_performa/tabel/T06_akurasi_per_kelas.md), [T31](analisis_performa/tabel/T31_kd_hybrid_test_per_kelas.md) | Sama dengan Tabel 6.4 |
| Tabel 6.12, Tabel F.1 | F1 dan mAP50-95 TEST menurut jalur evaluasi dan ambang | [Verifikasi jalur TEST](analisis_performa/lab_server/verifikasi_jalur_test_20261113/RINGKASAN.md) (D23, D24) | Log server teacher di [`log_lab_server_pelengkap/verifikasi_teacher_20261116/`](log_lab_server_pelengkap/README.md) |
| Gambar 6.17 | P, R, F1 VAL terhadap ambang *confidence* | [T11](analisis_performa/tabel/T11_sapuan_confidence.md) | Prediksi VAL di [`runs/val_diagnostics/official_split_20261020/`](runs/val_diagnostics/official_split_20261020/) |
| Tabel 6.13, Gambar 6.18 dan 6.20 | P, R, F1 dan *confusion matrix* Set Kamera 1 | [T38](analisis_performa/tabel/T38_akurasi_op3_empat_model_260.md), [T44](analisis_performa/tabel/T44_jalur_tunggal_op3_t38_t43.md), [*confusion matrix*](dokumentasi/model/gabungan/README.md) | Metadata *capture* di [`log_op3_pelengkap/t38_capture/`](log_op3_pelengkap/t38_capture/); dokumentasi [percobaan 37](dokumentasi/2026-11-05/percobaan-37-evaluasi-t38-empat-model/); *frame* dan label (lokal) |
| Tabel 6.14, Gambar 6.19 dan 6.21 | P, R, F1 dan *confusion matrix* Set Kamera 2 | [T43](analisis_performa/tabel/T43_akurasi_op3_empat_model_260.md), [T44](analisis_performa/tabel/T44_jalur_tunggal_op3_t38_t43.md) | [`data/op3_camera_eval/experiments/t43_20261112/`](data/op3_camera_eval/README.md), [`runs/op3_t43_evaluation/20261112_reviewed_260/`](runs/op3_t43_evaluation/20261112_reviewed_260/), [`log_op3_pelengkap/t43_capture/`](log_op3_pelengkap/t43_capture/); *frame* dan label (lokal) |
| Tabel 6.15, Tabel F.2, Gambar 6.22 dan F.1 | Kepekaan F1 dan mAP50-95 terhadap label pada 52 *frame* | [T43 sensitivitas label](analisis_performa/tabel/T43_sensitivitas_label_52.md) | [`data/op3_camera_eval/experiments/t43_sensitivity_20261112_01/`](data/op3_camera_eval/experiments/t43_sensitivity_20261112_01/), [`runs/op3_t43_sensitivity/`](runs/op3_t43_sensitivity/); label peninjau kedua (lokal) |
| Tabel 6.16 dan 6.17, Gambar 6.23 dan 6.24 | Latensi dan FPS efektif saat diam dan berjalan | [T36](analisis_performa/tabel/T36_runtime_live_setara_per_run.md), [T37](analisis_performa/tabel/T37_runtime_live_setara_ringkasan.md), [audit 24 *run*](dokumentasi/2026-11-03/percobaan-36-audit-runtime-24-run/README_ID.md) | `jendela_runtime.csv` setiap *run* di [`bukti_kebutuhan/log/run_live_24/`](bukti_kebutuhan/log/run_live_24/) dan [`log_op3_pelengkap/live_24_run/`](log_op3_pelengkap/README.md); log penuh di luar jendela ukur (lokal di OP3) |
| Tabel 6.18, Gambar 6.25 | Rincian latensi per tahap | [T45](analisis_performa/tabel/T45_rincian_latensi_dan_cpu_op3.md) | Log 24 *run* yang sama, manifest di [`bukti_kebutuhan/log/cek_log_mentah_T45/`](bukti_kebutuhan/log/cek_log_mentah_T45/) |
| Tabel 6.19, Gambar 6.26 dan 6.27 | CPU proses dan RSS | [T36](analisis_performa/tabel/T36_runtime_live_setara_per_run.md), [T15 lingkungan uji](analisis_performa/tabel/T15_lingkungan_uji_op3.md) | Log 24 *run* yang sama |
| Tabel 6.20, Gambar 6.28 | CPU pada *replay offline* per varian | [T45](analisis_performa/tabel/T45_rincian_latensi_dan_cpu_op3.md), [CSV *thread*](analisis_performa/tabel/T45_cpu_thread_replay.csv) | [`runs/op3_single_path_eval/20261116_runtime_01/`](runs/op3_single_path_eval/) |
| Tabel 6.21, Gambar 6.29 dan 6.30 | Ringkasan *teacher* dan KD hibrida | Dirangkum dari Tabel 5.1, 6.4, 6.8, 6.9, 6.13, 6.14, dan 6.16; parameter dan GFLOPs dari [T01](analisis_performa/tabel/T01_spesifikasi_model.md) | Sumber masing-masing tabel di atas |
| Tabel B.1 | Distribusi anotasi per kelas | [Audit himpunan data](docs/AUDIT_DATASET_SKRIPSI.md) | Himpunan data Roboflow (lokal di server lab, lihat [`datasheet/`](datasheet/README.md)); sidik berkas di [`advance_vision_dataset_fingerprint.json`](artifacts/advance_vision_dataset_fingerprint.json) |
| Tabel C.1 | *Runtime* setiap *run* | [T36](analisis_performa/tabel/T36_runtime_live_setara_per_run.md) | Log 24 *run* yang sama |
| Tabel D.1 | Akurasi setiap *seed* pada TEST | [`ringkasan_per_model.csv`](analisis_performa/lab_server/verifikasi_jalur_test_20261113/ringkasan_per_model.csv) *student* dan [*teacher*](analisis_performa/lab_server/verifikasi_jalur_test_20261116_teacher/ringkasan_per_model.csv) | Sama dengan Tabel 6.4 |
| Tabel G.1, Gambar G.1 | Ablasi ukuran *teacher* pada VAL | [T42](analisis_performa/tabel/T42_ablasi_teacher_yolo11s_val.md) | [`runs/kd_teacher_ablation/`](runs/kd_teacher_ablation/), log mentah di [`log_lab_server_pelengkap/t42_server2/`](log_lab_server_pelengkap/README.md) |

## 2. Berkas grafik Bab 6

Semua grafik Bab 6 dan lampiran hasil ada di [`dokumentasi/2026-12-16/grafik-naskah-v82/`](dokumentasi/2026-12-16/grafik-naskah-v82/) dan dibuat oleh [`scripts/build_grafik_naskah_v82.py`](scripts/build_grafik_naskah_v82.py). Revisi v83 sampai v85 tidak mengubah grafik Bab 6, sehingga berkas ini tetap dipakai pada v85. Daftar berkas masukan dan SHA-256-nya ada di [`manifest_sha256.json`](dokumentasi/2026-12-16/grafik-naskah-v82/manifest_sha256.json).

Nomor pada nama berkas tidak selalu sama dengan nomor gambar, karena urutan gambar di naskah berubah setelah grafik dibuat.

| Gambar | Berkas | Gambar | Berkas |
|---|---|---|---|
| 6.1 | tangkapan di [`KF-05_preview/`](bukti_kebutuhan/KF-05_preview/README.md) | 6.16 | `g6_17_box_selisih_prf.png` |
| 6.2 | `g6_02_lintasan_bola.png` | 6.17 | `g6_18_sapuan_confidence.png` |
| 6.3 | `g6_03_val_per_epoch.png` | 6.18 | `g6_19_dot_prf_set1.png` |
| 6.4 | `g6_04_box_map50_test.png` | 6.19 | `g6_20_dot_prf_set2.png` |
| 6.5 | `g6_05_box_map50_95_test.png` | 6.20 | `g6_21_confusion_set1.png` |
| 6.6 | `g6_06_box_selisih_map.png` | 6.21 | `g6_22_confusion_set2.png` |
| 6.7 | `g6_07_box_map50_95_bola.png` | 6.22 | `g6_23_dot_kepekaan_f1.png` |
| 6.8 | `g6_08_box_map50_95_gawang.png` | 6.23 | `g6_24_latensi_fps.png` |
| 6.9 | `g6_09_box_map50_95_robot.png` | 6.24 | `g6_25_runtime_per_waktu.png` |
| 6.10 | `g6_10_dot_kamera_map50.png` | 6.25 | `g6_26_latensi_per_tahap.png` |
| 6.11 | `g6_11_dot_kamera_map50_95.png` | 6.26 | `g6_27_cpu.png` |
| 6.12 | `g6_13_dot_jalur_map50_95.png` | 6.27 | `g6_28_rss.png` |
| 6.13 | `g6_14_box_precision_test.png` | 6.28 | `g6_29_replay_cpu.png` |
| 6.14 | `g6_15_box_recall_test.png` | 6.29 | `g6_31_rasio_kd_teacher.png` |
| 6.15 | `g6_16_box_f1_test.png` | 6.30 | `g6_32_tradeoff_latensi_map.png` |
| F.1 | `g6_12_dot_kepekaan_map50_95.png` | G.1 | `g6_30_ablasi_teacher.png` |

## 3. Data mentah menurut jenisnya

| Data mentah | Lokasi | Di Git |
|---|---|---|
| Himpunan data Roboflow (TRAIN 4.600, VAL 1.213, TEST 592 citra) | Server lab; asal dan versinya di [`datasheet/`](datasheet/README.md), sidik setiap berkas di [`artifacts/advance_vision_dataset_fingerprint.json`](artifacts/advance_vision_dataset_fingerprint.json) | Hanya metadata dan sidik |
| Bobot model (`*.pt`) | Laptop, server lab, dan OP3; SHA-256 setiap *checkpoint* di [`configs/model_registry.yaml`](configs/model_registry.yaml) | Tidak, kecuali `models/weights/kd_student_best.pt` (cocokkan SHA-256-nya dengan registri) |
| Log pelatihan per *epoch* | `results.csv` dan `args.yaml` di [`runs/supervised/`](runs/supervised/), [`runs/kd_hybrid/`](runs/kd_hybrid/), [`runs/kd/`](runs/kd/); *teacher* di [`log_op3_pelengkap/teacher_training/`](log_op3_pelengkap/teacher_training/) | Ya |
| Keluaran konsol pelatihan | [`runs/student_training_queue_logs/`](runs/student_training_queue_logs/), [`log_lab_server_pelengkap/t42_server2/`](log_lab_server_pelengkap/README.md) | Ya |
| Hasil evaluasi TEST per *checkpoint* | [`runs/final_test/`](runs/final_test/), [`runs/final_evaluation_logs/`](runs/final_evaluation_logs/), [`analisis_performa/lab_server/`](analisis_performa/lab_server/README.md) | Ya |
| *Frame* kamera OP3 dan label Set Kamera 1 dan 2 | `data/op3_camera_eval/sessions/` dan folder `images/`, `labels_*` di bawah `runs/op3_*` (lokal); manifest dan rencana di [`data/op3_camera_eval/`](data/op3_camera_eval/README.md); metadata *capture* di [`log_op3_pelengkap/`](log_op3_pelengkap/README.md) | Hanya manifest dan metadata |
| Prediksi per *frame* kamera | `predictions*.jsonl` di `runs/op3_single_path_eval/`, `runs/op3_t43_evaluation/`, `runs/op3_t43_sensitivity/` (lokal); ringkasan `results.json` dan `summary.csv` di folder yang sama | Hanya ringkasan |
| Log *runtime* per *frame* 24 *run* | Jendela ukur 60 detik di [`bukti_kebutuhan/log/run_live_24/`](bukti_kebutuhan/log/run_live_24/) dan [`log_op3_pelengkap/live_24_run/`](log_op3_pelengkap/README.md); log penuh di komputer OP3 | Jendela ukur saja |
| Spesifikasi perangkat dan lingkungan | [`environment/`](environment/README.md), [T15](analisis_performa/tabel/T15_lingkungan_uji_op3.md) | Ya |
| Waktu pelatihan, evaluasi, dan *run* | [`jejak_waktu/`](jejak_waktu/README.md) | Ya |
| Video dan tangkapan layar deteksi | [`dokumentasi/2026-11-09/visualisasi-tambahan-empat-model/media/`](dokumentasi/2026-11-09/visualisasi-tambahan-empat-model/README.md); video diam dan berjalan setiap model di `dokumentasi/2026-11-25/video-*` dan `dokumentasi/2026-11-26/video-*` | Ya |

## 4. Hasil olahan menurut folder

| Folder | Isi |
|---|---|
| [`analisis_performa/tabel/`](analisis_performa/INDEKS.md) | Tabel bernomor T01 sampai T45 (Markdown untuk dibaca, CSV untuk diolah) |
| [`analisis_performa/lab_server/`](analisis_performa/lab_server/README.md) | Verifikasi jalur TEST, *bootstrap*, dan benchmark server |
| [`dokumentasi/model/`](dokumentasi/model/README.md) | Grafik dan *confusion matrix* per model dan gabungan |
| [`dokumentasi/2026-12-16/grafik-naskah-v82/`](dokumentasi/2026-12-16/grafik-naskah-v82/) | Grafik Bab 6 dan lampiran naskah (bagian 2) |
| [`bukti_kebutuhan/`](bukti_kebutuhan/README.md) | Bukti uji KF dan KNF |
| [`jejak_waktu/`](jejak_waktu/README.md) | Kronologi dan garis waktu kegiatan |
| [`dokumentasi/2026-12-01/jejak-angka-naskah/`](dokumentasi/2026-12-01/jejak-angka-naskah/RINGKASAN.md) | Hasil pencocokan setiap angka tabel naskah dengan berkas sumbernya |
| [`dokumentasi/INDEKS.md`](dokumentasi/INDEKS.md) | Daftar percobaan menurut tanggal |
| [`runs/`](runs/README.md) | Keluaran mentah pelatihan dan evaluasi per eksperimen |

## 5. Memeriksa ulang

Kedua perintah dijalankan dari akar repositori dan tidak melatih model, mengevaluasi ulang, atau menjalankan robot.

```bash
python scripts/cek_angka_naskah.py                 # cocokkan angka tabel naskah dengan data; kode keluar 1 bila ada selisih
python scripts/build_grafik_naskah_v82.py --timpa   # buat ulang grafik Bab 6; --timpa menulis ulang berkas yang ada
```

Perintah pertama menimpa isi `dokumentasi/2026-12-01/jejak-angka-naskah/`, yang selalu dapat dibuat ulang dari naskah dan data.
