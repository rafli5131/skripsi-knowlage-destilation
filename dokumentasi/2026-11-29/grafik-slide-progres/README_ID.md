# Grafik untuk deck progres Canva (29 November 2026)

Folder ini berisi grafik yang dibuat ulang untuk deck Canva "Progres Skripsi: Hasil Pengujian per Rumusan Masalah (Versi Singkat)" (36 slide). Semua gambar hanya membaca tabel yang sudah ada di repo; tidak ada pelatihan, evaluasi ulang, atau run robot baru. Gambar tidak memuat judul maupun baris sumber karena keduanya ditulis pada slide dan catatan pembicara.

Generator: [`scripts/build_grafik_slide_progres_20261129.py`](../../../scripts/build_grafik_slide_progres_20261129.py). Hash masukan dan keluaran ada di [`manifest_sha256.json`](manifest_sha256.json). Generator tidak menimpa berkas yang sudah ada; hapus folder ini terlebih dahulu bila ingin membuat ulang. Konteks pekerjaan hari ini ada di [log 29 November](../LOG_PROGRES_SKRIPSI.md).

## Daftar gambar

| Berkas | Slide | Isi | Sumber data |
|---|---|---|---|
| `kurva_val_per_epoch_map50_id.png` | 10 | mAP50 VAL per epoch, tiga metode student | [CSV per epoch](../../model/gabungan/data_garis_akurasi_val_per_epoch_tiga_metode.csv) |
| `kurva_val_per_epoch_map50_95_id.png` | 11 | mAP50–95 VAL per epoch | CSV yang sama |
| `kurva_val_per_epoch_precision_id.png` | 12 | Precision VAL per epoch | CSV yang sama |
| `kurva_val_per_epoch_recall_id.png` | 13 | Recall VAL per epoch | CSV yang sama |
| `kurva_val_per_epoch_f1_id.png` | 14 | F1 VAL per epoch | CSV yang sama |
| `sapuan_confidence_val_empat_model_id.png` | 17 | Precision, recall, dan F1 VAL terhadap ambang confidence, empat model | [T11](../../../analisis_performa/tabel/T11_sapuan_confidence.csv) |
| `confusion_matrix_set_kamera_1_empat_model_persen_id.png` | 19 | Confusion matrix persen per kelas acuan, empat model dalam satu baris | [CSV persen](../../model/gabungan/confusion_matrix_empat_model_persen.csv) |

Ukuran setiap gambar 2800 × 1040 piksel (200 dpi), sesuai bingkai slide 1600 × 594 piksel.

## Cara membaca

- **Kurva per epoch.** Garis adalah rerata tiga seed (42, 1337, 2025) dan pita adalah rentang min sampai maks. Nilai dicatat validator Ultralytics 8.4.130 pada akhir setiap epoch di VAL (1.213 gambar), bukan TEST. Precision dan recall diambil pada confidence yang memaksimalkan F1 rata-rata, bukan 0,25. Kurva training teacher tidak tersedia di repo. Angka di kanan garis adalah nilai epoch ke-100.
- **Sapuan confidence.** Data T11 pada VAL dengan IoU pencocokan 0,5; garis putus-putus menandai ambang operasi 0,25 (D4). KD Hybrid diwakili seed 42 karena T11 tidak memuat seed 1337 yang dipakai di robot. Penurunan precision KD Hybrid dan supervised pada ambang 0,90 (sekitar 0,66; kedua garis berimpit) terjadi karena satu kelas tidak memiliki prediksi dalam rata-rata kelas, bukan karena prediksi salah bertambah.
- **Confusion matrix.** Data T38 (Set Kamera 1): 260 frame OP3 (200 berobjek dan 60 negatif, 50 frame parsial dikeluarkan), 400 kotak acuan, confidence > 0,25, IoU pencocokan ≥ 0,5. Baris adalah label acuan, kolom adalah prediksi, dan setiap baris dinormalisasi terhadap jumlah kotak acuan kelasnya. Baris latar (FP) tidak ditampilkan karena tidak dinormalisasi pada versi persen; jumlah prediksi tanpa pasangan ada di [CSV jumlah](../../model/gabungan/confusion_matrix_empat_model_jumlah.csv). Aturan pencocokan dijelaskan di [README dokumentasi model](../../model/README.md). Hasil ini eksploratif.

## Perbedaan dengan gambar sebelumnya

- Kurva per epoch dipisah menjadi lima gambar, satu metrik per slide, dari gambar lima panel [`garis_akurasi_val_per_epoch_tiga_metode_id.png`](../../model/gabungan/garis_akurasi_val_per_epoch_tiga_metode_id.png). Nama pada legenda diseragamkan menjadi "KD Hybrid".
- Sapuan confidence menggantikan [`garis_sapuan_confidence_val_empat_model_id.png`](../../model/gabungan/garis_sapuan_confidence_val_empat_model_id.png) untuk slide; label teknis seperti `teacher_fp32` diganti nama model.
- Confusion matrix menyusun ulang [`confusion_matrix_empat_model_persen_id.png`](../../model/gabungan/confusion_matrix_empat_model_persen_id.png) dari kisi 2 × 2 menjadi satu baris agar angka terbaca di proyektor. Nilainya sama.

Gambar asal tetap di tempatnya dan tidak diubah.

## Catatan teknis

PNG di folder ini dirender dengan font Inter dan matplotlib 3.11.2. Bila Inter tidak terpasang, generator memakai DejaVu Sans; datanya sama, hanya bentuk hurufnya berbeda, sehingga hash PNG tidak akan cocok dengan manifest.
