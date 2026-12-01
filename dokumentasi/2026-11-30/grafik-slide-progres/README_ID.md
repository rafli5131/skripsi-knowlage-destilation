# Grafik revisi deck progres Canva (30 November 2026)

Folder ini berisi grafik untuk revisi deck Canva "Progres Skripsi: Hasil Pengujian per Rumusan Masalah (Versi Singkat)" (50 slide setelah revisi). Revisi mengikuti masukan dosen pembimbing: grafik batang dengan selisih tipis diganti bentuk yang memperlihatkan perbedaan, dan RM3 serta RM4 dibandingkan langsung antara KD Hybrid dan teacher per kondisi robot. Semua gambar hanya membaca tabel yang sudah ada di repo; tidak ada pelatihan, evaluasi ulang, atau run robot baru. Gambar tidak memuat judul maupun baris sumber karena keduanya ditulis pada slide dan catatan pembicara. Pada lima box plot satu metrik, keterangan cara membaca juga ditulis sebagai teks Canva di bawah grafik agar dapat disunting; gambar hanya memuat komponen grafik (sumbu, nama model, kotak, titik, angka rerata).

Generator: [`scripts/build_grafik_slide_progres_20261130.py`](../../../scripts/build_grafik_slide_progres_20261130.py). Hash masukan dan keluaran ada di [`manifest_sha256.json`](manifest_sha256.json). Box plot RM2 dibuat oleh [`scripts/build_boxplot_rm2_20261130.py`](../../../scripts/build_boxplot_rm2_20261130.py) dengan manifest terpisah [`manifest_boxplot_rm2_sha256.json`](manifest_boxplot_rm2_sha256.json). Lima box plot satu metrik per slide dibuat oleh [`scripts/build_boxplot_per_metrik_20261130.py`](../../../scripts/build_boxplot_per_metrik_20261130.py) dengan manifest [`manifest_boxplot_per_metrik_sha256.json`](manifest_boxplot_per_metrik_sha256.json). Generator tidak menimpa berkas yang sudah ada; hapus folder ini terlebih dahulu bila ingin membuat ulang.

## Daftar gambar

| Berkas | Slide | Isi | Sumber data |
|---|---|---|---|
| `dotplot_map_test_empat_model_id.png` | 9 versi 47 slide (diganti box plot) | mAP50 dan mAP50–95 empat model pada TEST | [T05](../../../analisis_performa/tabel/T05_akurasi_test_keseluruhan.csv), [ringkasan KD Hybrid](../../../analisis_performa/lab_server/verifikasi_jalur_test_20261113/ringkasan_per_kelompok.csv) |
| `dotplot_precision_recall_f1_test_empat_model_id.png` | 18 versi 47 slide (versi pertama, diganti box plot) | Precision, recall, dan F1 empat model pada TEST | sama |
| `boxplot_precision_recall_f1_test_empat_model_id.png` | 18 versi 47 slide (diganti box plot satu metrik) | Box plot precision, recall, dan F1 empat model pada TEST, sebaran tiga seed | [ringkasan per model](../../../analisis_performa/lab_server/verifikasi_jalur_test_20261113/ringkasan_per_model.csv), [T05](../../../analisis_performa/tabel/T05_akurasi_test_keseluruhan.csv) |
| `boxplot_test_map50_empat_model_id.png` | 9 | Box plot mAP50 empat model pada TEST, sebaran tiga seed | [ringkasan per model](../../../analisis_performa/lab_server/verifikasi_jalur_test_20261113/ringkasan_per_model.csv), [T05](../../../analisis_performa/tabel/T05_akurasi_test_keseluruhan.csv) |
| `boxplot_test_map50_95_empat_model_id.png` | 10 | Box plot mAP50–95 | sama |
| `boxplot_test_precision_empat_model_id.png` | 19 | Box plot precision | sama |
| `boxplot_test_recall_empat_model_id.png` | 20 | Box plot recall | sama |
| `boxplot_test_f1_empat_model_id.png` | 21 | Box plot F1 | sama |
| `garis_latensi_diam_kd_hybrid_teacher_id.png` | 24 | Latensi per frame, robot diam | [bin runtime](../../model/gabungan/data_garis_runtime_op3_empat_model.csv), [T37](../../../analisis_performa/tabel/T37_runtime_live_setara_ringkasan.csv) |
| `garis_latensi_berjalan_kd_hybrid_teacher_id.png` | 25 | Latensi per frame, robot berjalan | sama |
| `garis_fps_diam_kd_hybrid_teacher_id.png` | 26 | FPS, robot diam | sama |
| `garis_fps_berjalan_kd_hybrid_teacher_id.png` | 27 | FPS, robot berjalan | sama |
| `garis_cpu_diam_kd_hybrid_teacher_id.png` | 30 | CPU proses, robot diam | sama |
| `garis_cpu_berjalan_kd_hybrid_teacher_id.png` | 31 | CPU proses, robot berjalan | sama |
| `garis_ram_diam_kd_hybrid_teacher_id.png` | 32 | Memori proses (RSS), robot diam | sama |
| `garis_ram_berjalan_kd_hybrid_teacher_id.png` | 33 | Memori proses (RSS), robot berjalan | sama |

Ukuran gambar 2728 × 1243 piksel (200 dpi), sesuai bingkai slide 1240 × 565 piksel, kecuali lima box plot satu metrik yang berukuran 2728 × 1100 piksel untuk bingkai 1240 × 500 piksel.

## Cara membaca

- **Dot plot (slide 9 dan 18 versi 47 slide, sudah diganti).** Satu titik per model; makin ke kanan makin baik. Sumbu mendatar sengaja tidak dimulai dari nol agar selisih 0,01 sampai 0,03 terlihat. Supaya tidak menyesatkan, semua panel dalam satu gambar memakai rentang sumbu yang sama (0,16 untuk mAP, 0,20 untuk precision, recall, F1), sehingga jarak antartitik dapat dibandingkan antarpanel. Garis bertopi adalah simpangan baku tiga seed (42, 1337, 2025); teacher hanya satu model sehingga tanpa garis. Nilai student diambil dari validator path ("resmi") dan sama dengan tabel slide 8. Sumbu logaritmik tidak dipakai karena pada nilai 0,94 sampai 0,97 hampir tidak memperlebar jarak.
- **Box plot (slide 18 versi 47 slide; slide 9, 10, 19, 20, 21 versi 50 slide).** Tiap kotak berisi tiga nilai seed (42, 1337, 2025) dari validator path. Dengan tiga nilai, kumis adalah nilai terendah sampai tertinggi, garis tebal adalah median, dan tepi kotak adalah kuartil 1 dan 3 hasil interpolasi linear, bukan nilai pengamatan. Titik kecil di bawah kotak adalah nilai tiap seed. Teacher hanya satu model sehingga digambar sebagai belah ketupat. Angka di kanan adalah rerata tiga seed agar sama dengan tabel slide 8; median dapat sedikit berbeda (misalnya precision KD murni: median 0,7451, rerata 0,7547). Kotak KD Hybrid dan supervised sangat tipis karena ketiga seed hampir sama. Pada box plot satu metrik, lebar sumbu sama dalam satu rumusan masalah (0,16 untuk mAP50 dan mAP50–95, 0,20 untuk precision, recall, dan F1) sehingga jarak antarslide dapat dibandingkan. Sebaran antarcitra TEST tidak dapat digambar karena prediksi per citra TEST tidak tersimpan; hanya batas interval bootstrap per model yang ada ([interval_bootstrap_per_model.csv](../../../analisis_performa/lab_server/interval_bootstrap_per_model.csv)).
- **Garis waktu (slide 24 sampai 27 dan 30 sampai 33).** Garis adalah rerata tiga ulangan per bin 2 detik selama jendela ukur 60 detik, dan pita adalah rentang min sampai maks tiga ulangan. Garis putus-putus dan angka di kanan adalah rerata per run dari T37, sama dengan tabel slide 23 dan 29; rerata bin bisa sedikit berbeda karena tiap bin berbobot sama. KD Hybrid yang diuji di robot adalah seed 1337. Sumbu tegak CPU dan RSS tidak dimulai dari nol.
- **Tanggal run.** Semua run teacher dan run diam KD Hybrid direkam pada 2 November 2026; run berjalan KD Hybrid pada 3 November 2026 ([T36](../../../analisis_performa/tabel/T36_runtime_live_setara_per_run.csv)). Perbandingan kondisi berjalan karenanya melibatkan dua hari rekam yang berbeda.
- **CPU di atas 100 persen.** Persentase dihitung terhadap satu CPU logis; komputer onboard OP3 memiliki 16 CPU logis dan PyTorch memakai banyak thread.

## Perbedaan dengan gambar sebelumnya

- Dot plot menggantikan grafik batang slide 9 dan 18 (berkas lama di `dokumentasi/model/gabungan/`, tidak diubah). Pada versi 50 slide, dot plot dan box plot tiga panel diganti lima box plot satu metrik per slide; berkas lama tetap disimpan.
- Garis waktu dua model per kondisi menggantikan grafik satu model berisi dua kondisi pada slide 21, 22, 25, dan 26 versi 43 slide (bersumber dari `dokumentasi/model/gabungan/data_garis_runtime_op3_empat_model.csv` yang sama). Grafik FPS dan RAM per waktu baru ditambahkan.

## Catatan teknis

PNG di folder ini dirender dengan font Inter dan matplotlib 3.11.2 di lingkungan cloud. Bila Inter tidak terpasang, generator memakai DejaVu Sans; datanya sama, hanya bentuk hurufnya berbeda, sehingga hash PNG tidak akan cocok dengan manifest.
