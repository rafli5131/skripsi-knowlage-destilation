# Analisis runtime setelah penggantian run idle

Dataset berisi 18 run idle dan 18 run gait ditopang; masing-masing checkpoint memiliki tiga ulangan. Run `20261230_ms2_sup42_idle_u1` digantikan oleh `20261231_ms_sup42_idle_u1_ulang1`. Jendela idle adalah `t_w + 5` hingga `t_w + 65`; jendela gait adalah ack + 2 hingga ack + 62 detik. Seluruh 36 run lulus pemeriksaan data; perbandingan bersifat deskriptif.

Audit data lanjutan memeriksa 36 run, identitas checkpoint, jendela ukur, log preview, snapshot proses dan 108 hash. Semua lulus pemeriksaan data. Snapshot proses tidak merupakan pemantauan menyeluruh sepanjang run; catatan teknis tetap tersimpan.

- `per_run.csv` dan `ringkasan_checkpoint.csv`: 36 run dan 12 ringkasan checkpoint/kondisi.
- `ringkasan_model.csv`: rerata ± simpangan baku sampel tiga rata-rata checkpoint.
- `perbandingan_seed.csv`, `konsistensi_selisih.csv` dan `perbandingan_T37_seed1337.csv`: perbandingan deskriptif.
- `audit_data_36.csv` dan `audit_data_36.json`: hasil pemeriksaan data per run dan ringkasan.
- `manifest_log_mentah.json`: SHA-256 108 log. Grafik ID/EN masing-masing 4350 × 2100 piksel.

Tidak ada klaim signifikansi atau sebab percepatan oleh KD. Hasil berlaku pada satu robot dengan preview dan tracking aktif.

## Tautan

- [T52 per run](../../../../analisis_performa/tabel/T52_runtime_op3_pengganti_per_run.md) · [T53 per checkpoint](../../../../analisis_performa/tabel/T53_runtime_op3_pengganti_ringkasan.md)
- [Ringkasan model](ringkasan_model.md) · [Latensi](latency_mean_ms_id.png) · [FPS](fps_id.png) · [CPU](cpu_percent_16_cores_id.png) · [RSS](rss_mib_id.png)

- [Package audit baca-saja](../../../../ros2_packages/op3_additional_performance_audit/README.md): menghitung ulang metrik dari log tanpa akses robot.
