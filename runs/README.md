# Keluaran eksperimen (`runs/`)

Folder ini menyimpan keluaran mentah pelatihan dan evaluasi menurut eksperimen. Isinya tidak dipindah karena manifest dan skrip membaca jalurnya langsung. Kaitan setiap folder dengan tabel dan gambar naskah ada di [`PETA_DATA_DAN_HASIL.md`](../PETA_DATA_DAN_HASIL.md).

Berkas besar seperti gambar, label, prediksi per *frame*, dan bobot `last.pt` diabaikan oleh `.gitignore` dan hanya ada di mesin tempat eksperimen dijalankan.

## Pelatihan

| Folder | Isi | Dipakai di naskah |
|---|---|---|
| [`supervised/`](supervised/) | Tiga *seed student supervised*: `results.csv`, `args.yaml`, manifest | Tabel 6.3, Gambar 6.3 |
| [`kd_hybrid/`](kd_hybrid/) | Tiga *seed* KD hibrida dan varian fitur *seed* 42; `failures/` mencatat percobaan gagal | Tabel 6.3, Gambar 6.3 |
| [`kd/`](kd/) | KD murni v1 sampai v4; v4 tiga *seed* adalah KD murni pada naskah | Tabel 6.3, Gambar 6.3 |
| [`kd_hybrid_v2/`](kd_hybrid_v2/) | Penyaringan varian KD hibrida v2 (S1 sampai S8) | Tidak; lihat T40 dan T41 |
| [`kd_teacher_ablation/`](kd_teacher_ablation/) | Ablasi *teacher* YOLO11n dan YOLO11s di server2 | Tabel G.1, Gambar G.1 |
| [`kd_smoke/`](kd_smoke/) | Uji asap singkat sebelum pelatihan penuh | Tidak |
| [`student_training_queue_logs/`](student_training_queue_logs/), [`kd_hybrid_logs/`](kd_hybrid_logs/) | Keluaran konsol antrean pelatihan dan evaluasi VAL | Tidak langsung |

## Evaluasi pada VAL dan TEST

| Folder | Isi | Dipakai di naskah |
|---|---|---|
| [`val_ablation/`](val_ablation/) | JSON metrik VAL setiap varian | Tabel 6.2 |
| [`val_diagnostics/`](val_diagnostics/) | Prediksi VAL dan diagnosis objektif KD | Gambar 6.17 (T11) |
| [`val_sweeps/`](val_sweeps/) | Sapuan ambang dan parameter pada VAL | Tidak (T12, T13) |
| [`kd_diagnosis/`](kd_diagnosis/) | Diagnosis *loss head* pada VAL | Tidak (T39) |
| [`final_test/`](final_test/) | Metrik TEST per *checkpoint* dan manifest | Tabel 6.4 sampai 6.11, D.1 |
| [`final_evaluation_logs/`](final_evaluation_logs/) | Log evaluasi TEST dan benchmark inferensi | Tidak langsung |
| [`benchmarks/`](benchmarks/) | Benchmark inferensi di server | Tidak (T13, T35) |

## Evaluasi dan uji di OP3

| Folder | Isi | Dipakai di naskah |
|---|---|---|
| [`op3_single_path_eval/`](op3_single_path_eval/) | Perbandingan jalur evaluasi Set Kamera 1 dan 2, uji identitas, *replay* CPU | Tabel 6.7, 6.8, 6.13, 6.14, 6.20 |
| [`op3_t43_evaluation/`](op3_t43_evaluation/) | Evaluasi Set Kamera 2 (260 *frame*) | Tabel 6.14 |
| [`op3_t43_sensitivity/`](op3_t43_sensitivity/) | Kepekaan terhadap *confidence* dan label | Tabel 6.15, F.2 |
| [`op3_multi_session_eval/`](op3_multi_session_eval/), [`op3_reviewed_session_eval/`](op3_reviewed_session_eval/) | Evaluasi sesi kamera yang sudah ditinjau sebelum Set Kamera 1 akhir | Tidak (T27, T34; T38 merujuk keluaran sesi 5 November yang tidak ada di folder ini) |
| [`op3_camera_eval/`](op3_camera_eval/), [`op3_detection_error_audit/`](op3_detection_error_audit/) | Evaluasi eksploratif dan audit deteksi salah 21 Oktober | Tidak |
| [`op3_pytorch/`](op3_pytorch/) | Log *runtime* sesi *live* 19 sampai 23 Oktober | Tidak (sesi sebelum 24 *run* utama) |
| [`op3_head_ball_tracking/`](op3_head_ball_tracking/), [`op3_idle_trial/`](op3_idle_trial/), [`op3_tracking_runtime_report/`](op3_tracking_runtime_report/) | Percobaan pelacakan dan uji diam awal | Tidak |

Log 24 *run* yang menjadi dasar Tabel 6.16 sampai 6.19 dan Lampiran C tidak berada di sini, tetapi di [`bukti_kebutuhan/log/run_live_24/`](../bukti_kebutuhan/log/run_live_24/) dan [`log_op3_pelengkap/live_24_run/`](../log_op3_pelengkap/README.md).
