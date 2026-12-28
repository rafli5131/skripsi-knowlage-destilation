# Peta kode program untuk sidang

Halaman ini menunjukkan letak kode yang dibahas di naskah. Lokasi kode tidak dipindah, sehingga perintah di dokumentasi, tes, dan perintah di robot tetap berlaku. Nomor baris adalah awal fungsi pada saat halaman ini dibuat (26 Desember 2026); bila berkas diubah, cari nama fungsinya.

Letak data mentah dan hasil untuk setiap tabel dan gambar naskah ada di [`PETA_DATA_DAN_HASIL.md`](PETA_DATA_DAN_HASIL.md).

## 1. Kode Program di naskah

| Kode Program | Isi | Berkas | Fungsi atau baris |
|---|---|---|---|
| 5.1 | Konfigurasi model *student* YOLO11 skala t | [`models/yolo11_tiny_kd.yaml`](models/yolo11_tiny_kd.yaml) | seluruh berkas |
| 5.2 | Konfigurasi pelatihan KD hibrida | [`configs/kd_hybrid_full.yaml`](configs/kd_hybrid_full.yaml) | seluruh berkas |
| 5.3 | Fungsi *loss* KD hibrida | [`scripts/train_kd.py`](scripts/train_kd.py) | `hybrid_full_loss`, mulai baris 286 |
| 5.4 | Pemuatan model pada *node* deteksi | [`scripts/op3_pytorch_detector.py`](scripts/op3_pytorch_detector.py) | `__init__`, mulai baris 58 |
| 5.5 | Inferensi pada *callback node* deteksi | [`scripts/op3_pytorch_detector.py`](scripts/op3_pytorch_detector.py) | `on_image`, mulai baris 272 |
| E.1 | Pemanggilan pelatihan *student* KD hibrida | [`scripts/train_kd.py`](scripts/train_kd.py) | `main`, mulai baris 497 |
| E.2 | Pencatatan data *runtime* per *frame* | [`scripts/op3_pytorch_detector.py`](scripts/op3_pytorch_detector.py) | di dalam `on_image`, penulisan CSV sekitar baris 326 |

## 2. Kode menurut bagian penelitian

### Pelatihan model (Bab 5, Subbab 6.2 penyaringan)

| Berkas | Kegunaan |
|---|---|
| [`scripts/train_kd.py`](scripts/train_kd.py) | Pelatihan *student* KD murni dan KD hibrida |
| [`scripts/kd_losses.py`](scripts/kd_losses.py), [`scripts/kd_losses_v2.py`](scripts/kd_losses_v2.py) | Suku *loss* distilasi (fitur, kotak, kelas) |
| [`scripts/train_supervised_baseline.py`](scripts/train_supervised_baseline.py) | Pelatihan *student supervised* |
| [`scripts/run_student_training_queue.py`](scripts/run_student_training_queue.py) | Antrean pelatihan tiga *seed* |
| [`scripts/run_hybrid_v2_screen.py`](scripts/run_hybrid_v2_screen.py), [`scripts/run_hybrid_v2_confirmation.py`](scripts/run_hybrid_v2_confirmation.py) | Penyaringan dan konfirmasi varian KD hibrida pada VAL |
| [`scripts/train_t42_teacher.py`](scripts/train_t42_teacher.py), [`scripts/run_t42_teacher_ablation.py`](scripts/run_t42_teacher_ablation.py) | Ablasi ukuran *teacher* (pengujian tambahan) |
| [`configs/`](configs/) | Semua konfigurasi pelatihan; `model_registry.yaml` mencatat *checkpoint* dan SHA-256-nya |
| [`models/yolo11_tiny_kd.yaml`](models/yolo11_tiny_kd.yaml) | Definisi arsitektur *student* |

### Akurasi pada TEST (RM1 dan RM2)

| Berkas | Kegunaan |
|---|---|
| [`scripts/evaluate_locked_test.py`](scripts/evaluate_locked_test.py), [`scripts/evaluate_hybrid_locked_test.py`](scripts/evaluate_hybrid_locked_test.py) | Evaluasi TEST melalui *validator path* |
| [`scripts/verify_test_inference_path.py`](scripts/verify_test_inference_path.py) | Evaluasi ulang TEST melalui *predict path* |
| [`scripts/build_kd_hybrid_test_tables.py`](scripts/build_kd_hybrid_test_tables.py) | Tabel TEST dan selisih berpasangan |
| [`analisis_performa/tabel/`](analisis_performa/tabel/) | Tabel hasil T01 sampai T45 |

### Akurasi pada citra kamera OP3 (RM1 dan RM2)

| Berkas | Kegunaan |
|---|---|
| [`ros2_packages/op3_camera_eval/`](ros2_packages/op3_camera_eval/) | Fungsi evaluasi mAP, *precision*, *recall*, F1 pada *frame* berlabel |
| [`ros2_packages/op3_reviewed_session_eval/`](ros2_packages/op3_reviewed_session_eval/), [`ros2_packages/op3_multi_session_eval/`](ros2_packages/op3_multi_session_eval/) | Evaluasi sesi kamera yang sudah ditinjau (Set Kamera 1, lihat `dokumentasi/2026-11-05/percobaan-37-evaluasi-t38-empat-model/`) |
| [`ros2_packages/op3_t43_evaluation/`](ros2_packages/op3_t43_evaluation/) | Evaluasi Set Kamera 2 (260 *frame*) |
| [`ros2_packages/op3_t43_sensitivity/`](ros2_packages/op3_t43_sensitivity/) | Kepekaan terhadap label peninjau kedua, konvensi kotak, dan ambang *confidence* |
| [`ros2_packages/op3_single_path_eval/`](ros2_packages/op3_single_path_eval/) | Perbandingan *validator path* dan *predict path* (T44), *replay* CPU |
| [`ros2_packages/op3_confusion_matrix/`](ros2_packages/op3_confusion_matrix/) | *Confusion matrix* |

### Latensi, FPS, CPU, dan RAM di robot (RM3 dan RM4)

| Berkas | Kegunaan |
|---|---|
| [`scripts/op3_pytorch_detector.py`](scripts/op3_pytorch_detector.py) | *Node* deteksi ROS 2 yang dijalankan di OP3 |
| [`scripts/op3_runtime_metrics.py`](scripts/op3_runtime_metrics.py), [`scripts/op3_tracking.py`](scripts/op3_tracking.py) | Pengukuran *runtime* dan pelacakan BoT-SORT |
| [`ros2_packages/op3_equal_live_walk/`](ros2_packages/op3_equal_live_walk/) | Memulai *gait* setelah *warm-up* pada kondisi berjalan |
| [`ros2_packages/op3_runtime_audit_24/`](ros2_packages/op3_runtime_audit_24/) | Audit 24 *run* dan tabel T36/T37 |
| [`bukti_kebutuhan/log/run_live_24/`](bukti_kebutuhan/log/run_live_24/) | Log per *frame* 24 *run* (sumber Tabel C.1, 6.17, 6.18, 6.20) |

### Pengujian fungsional dan pemeriksaan angka naskah

| Berkas | Kegunaan |
|---|---|
| [`scripts/build_bukti_kebutuhan.py`](scripts/build_bukti_kebutuhan.py), [`bukti_kebutuhan/`](bukti_kebutuhan/) | Bukti uji KF dan KNF (Tabel 6.1) |
| [`scripts/cek_angka_naskah.py`](scripts/cek_angka_naskah.py) | Pencocokan angka naskah dengan tabel |
| [`scripts/build_grafik_naskah_v82.py`](scripts/build_grafik_naskah_v82.py) | Grafik Bab 6 versi terbaru (versi lama tetap disimpan untuk jejak) |
| [`tests/`](tests/) | Tes otomatis untuk skrip pendukung |

### Alat bantu operasi robot (bukan bagian hasil)

Package `op3_*_guard`, `op3_servo_*`, `op3_head_*`, `op3_opencr_bus_power`, `op3_t43_*_ready`, `op3_fullscreen_preview`, `op3_live_monitor`, dan package peninjau label (`op3_*reviewer`) dipakai untuk menyiapkan robot, merekam, dan meninjau label. README di setiap package menjelaskan kegunaannya.

## 3. Folder lain

| Folder | Isi |
|---|---|
| [`laporan/`](laporan/) | Salinan Markdown naskah, diagram, dan alat konversi |
| [`dokumentasi/`](dokumentasi/) | Dokumentasi percobaan dan log progres menurut tanggal; [`INDEKS.md`](dokumentasi/INDEKS.md) |
| [`docs/`](docs/) | Protokol eksperimen, audit, dan catatan keputusan ([`DECISIONS.md`](docs/DECISIONS.md)) |
| [`runs/`](runs/), [`artifacts/`](artifacts/) | Hasil mentah run dan artefak audit |
| [`arsip/`](arsip/) | Berkas kerja asisten AI (prompt, catatan memory, handoff, panduan agen); tidak dipakai sebagai bukti di naskah |
