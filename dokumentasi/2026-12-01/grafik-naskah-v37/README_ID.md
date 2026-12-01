# Grafik naskah skripsi v37 (1 Desember 2026)

Folder ini berisi grafik baru untuk naskah `Skripsi_KD_OP3_v37` beserta data konversi CPU. Semua berkas dibuat oleh [`scripts/build_grafik_naskah_v37.py`](../../../scripts/build_grafik_naskah_v37.py) dan hanya membaca tabel serta log yang sudah ada di repo. Tidak ada pelatihan, evaluasi ulang, atau run robot baru. Hash masukan dan keluaran ada di [`manifest_sha256.json`](manifest_sha256.json).

## Daftar berkas

| Berkas | Gambar naskah v37 | Isi | Sumber data |
|---|---|---|---|
| `boxplot_test_map50_naskah.png` | 6.4 | Box plot mAP50 TEST | [ringkasan per model](../../../analisis_performa/lab_server/verifikasi_jalur_test_20261113/ringkasan_per_model.csv), [T05](../../../analisis_performa/tabel/T05_akurasi_test_keseluruhan.csv) |
| `boxplot_test_map50_95_naskah.png` | 6.5 | Box plot mAP50-95 TEST | sama |
| `boxplot_test_precision_naskah.png` | 6.11 | Box plot precision TEST | sama |
| `boxplot_test_recall_naskah.png` | 6.12 | Box plot recall TEST | sama |
| `boxplot_test_f1_naskah.png` | 6.13 | Box plot F1 TEST | sama |
| `g620_cpu_rss_skala_100.png` | 6.23 | CPU proses (persen kapasitas 16 CPU logis) dan RSS per model dan kondisi | [T36](../../../analisis_performa/tabel/T36_runtime_live_setara_per_run.csv), log per frame [`run_live_24`](../../../bukti_kebutuhan/log/run_live_24/) |
| `g621_replay_cpu_skala_100.png` | 6.24 | CPU dan laju replay offline per varian | [T45](../../../analisis_performa/tabel/T45_rincian_latensi_dan_cpu_op3.csv), baris `offline_replay` |
| `cpu_ternormalisasi_16_cpu_logis.csv` | Tabel C.1 | CPU per run dalam dua satuan | log per frame, dicocokkan dengan T36 |
| `cpu_ringkasan_16_cpu_logis.csv` | Tabel 6.20 | Rata-rata dan SD CPU per model dan kondisi dalam dua satuan | sama, dicocokkan dengan T37 |

Kelima box plot memakai fungsi gambar deck progres 30 November ([`build_boxplot_per_metrik_20261130.py`](../../../scripts/build_boxplot_per_metrik_20261130.py)) apa adanya, dengan satu metrik per gambar. Perbedaannya hanya nama "KD Hybrid" ditulis "KD hibrida" seperti di naskah dan latar putih untuk cetak.

## Cara membaca box plot

Setiap kotak berisi tiga nilai seed (42, 1337, 2025) dari validator path. Dengan tiga nilai, kumis adalah nilai terendah sampai tertinggi, garis tebal adalah median, dan tepi kotak adalah kuartil 1 dan 3 hasil interpolasi linear, bukan nilai pengamatan. Titik kecil di bawah kotak adalah nilai tiap seed, belah ketupat adalah teacher (satu checkpoint), dan angka di kanan adalah rata-rata tiga seed yang sama dengan tabel naskah. Lebar sumbu sama dalam satu rumusan masalah: 0,16 untuk mAP50 dan mAP50-95, 0,20 untuk precision, recall, dan F1.

## Konversi CPU ke skala 0 sampai 100%

Node deteksi mencatat `process_cpu_percent` dari psutil `Process.cpu_percent()`. Nilai ini menjumlahkan pemakaian semua thread proses, sehingga 100% setara satu CPU logis yang bekerja penuh dan nilainya dapat melebihi 100%. Dokumentasi psutil menyebut bahwa nilai dapat melebihi 100 bila proses menjalankan banyak thread pada CPU berbeda, dan menyarankan pembagian dengan `psutil.cpu_count()` untuk meniru tampilan Task Manager ([API reference psutil](https://psutil.io/api/)).

Komputer onboard OP3 (Intel Core i5-1240P) memiliki 12 inti fisik dan 16 CPU logis ([T15](../../../analisis_performa/tabel/T15_lingkungan_uji_op3.csv), `psutil.cpu_count(logical=True)`). Batas atas per proses karena itu 16 × 100% = 1.600%. Nilai sekitar 1.300% berarti beban setara 13 CPU logis penuh, dan dalam skala kapasitas menjadi 1.300 ÷ 16 = 81,25%. Contoh: CPU teacher saat diam 1.338,90% ÷ 16 = 83,68% kapasitas.

Konversi tidak mengubah data. Kolom `cpu_percent_16_cores` di T36 dan T45 sudah memuat nilai yang sama sejak sebelumnya; skrip ini menghitungnya ulang dari log per frame dan menghentikan proses bila hasilnya berbeda dari T36 atau T37.

## Catatan teknis

PNG dirender dengan matplotlib 3.11.2 dan font DejaVu Sans di lingkungan cloud. Bila dibuat ulang di mesin lain dengan font atau versi berbeda, hash PNG dapat berbeda walaupun datanya sama. Generator tidak menimpa berkas yang sudah ada; hapus folder ini terlebih dahulu bila ingin membuat ulang.
