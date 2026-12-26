# Log progres - 29 November 2026

Tidak ada eksperimen, pelatihan, evaluasi ulang, atau sesi robot baru. Pekerjaan hari ini adalah menyiapkan grafik untuk deck progres Canva dan merapikan dokumentasi repositori. Angka di naskah v36 dan tabel T01 sampai T45 tidak berubah.

## Grafik deck progres

Deck Canva "Progres Skripsi: Hasil Pengujian per Rumusan Masalah (Versi Singkat)" kini berisi 36 slide. Tautan deck tidak dicantumkan karena bersifat privat. Tujuh grafik dibuat ulang dari tabel yang sudah ada di repositori dan disimpan di [`grafik-slide-progres/`](grafik-slide-progres/README_ID.md) bersama README dan manifest hash. Generator: [`scripts/build_grafik_slide_progres_20261129.py`](../../scripts/build_grafik_slide_progres_20261129.py).

| Slide | Isi | Sumber data |
|---|---|---|
| 10 sampai 14 | Kurva VAL per epoch tiga metode student, satu metrik per slide (mAP50, mAP50-95, precision, recall, F1) | [CSV per epoch](../model/gabungan/data_garis_akurasi_val_per_epoch_tiga_metode.csv) |
| 17 | Precision, recall, dan F1 VAL terhadap ambang confidence, empat model | [T11](../../analisis_performa/tabel/T11_sapuan_confidence.csv) |
| 19 | Confusion matrix persen Set Kamera 1 (T38), empat model dalam satu baris | [CSV persen](../model/gabungan/confusion_matrix_empat_model_persen.csv) |

Nilai epoch ke-100 (KD Hybrid / supervised / KD murni): mAP50 0,973 / 0,970 / 0,957; mAP50-95 0,750 / 0,720 / 0,676; precision 0,926 / 0,930 / 0,878; recall 0,949 / 0,940 / 0,907; F1 0,938 / 0,935 / 0,892. Nilai ini dicatat validator Ultralytics di VAL pada akhir setiap epoch, bukan TEST, dan precision serta recall diambil pada confidence yang memaksimalkan F1 rata-rata, bukan 0,25.

Perbedaan dengan grafik sebelumnya:

- Kurva per epoch dipisah dari gambar lima panel menjadi lima gambar, dan legenda diseragamkan menjadi "KD Hybrid".
- Sapuan confidence tidak lagi memuat judul dan label teknis seperti `teacher_fp32`. KD Hybrid tetap diwakili seed 42 karena T11 tidak memuat seed 1337.
- Confusion matrix disusun ulang dari kisi 2 x 2 menjadi satu baris agar angka terbaca di proyektor. Nilainya sama dengan versi di `dokumentasi/model/gabungan/`.

Gambar asal tidak diubah.

## Temuan saat menyusun grafik

Catatan pembicara deck untuk slide confusion matrix sebelumnya menyebut data "T38 dan T43". Menurut [README dokumentasi model](../model/README.md) dan manifest confusion matrix, matriks gabungan hanya memakai T38 (Set Kamera 1): 260 frame, 200 berobjek dan 60 negatif, 400 kotak acuan, dengan 50 frame parsial dikeluarkan. Catatan deck sudah dikoreksi. Dokumentasi repositori sudah benar sejak awal dan tidak diubah.

## Catatan teknis

- PNG dirender dengan font Inter dan matplotlib 3.11.2 di lingkungan cloud. Laptop kerja tidak memiliki Inter, sehingga generator memakai DejaVu Sans bila dijalankan ulang di sana. Datanya sama, tetapi hash PNG tidak akan cocok dengan manifest.
- Hash sumber, generator, dan tujuh PNG pada [manifest](grafik-slide-progres/manifest_sha256.json) sudah dicocokkan dengan berkas di laptop.
- Generator tidak menimpa berkas yang sudah ada. Hapus folder `grafik-slide-progres/` terlebih dahulu bila ingin membuat ulang.

## Perapian repositori

- `README.md`: status 29 November ditambahkan, butir pekerjaan tersisa nomor 3 disesuaikan dengan D28 (jalur kamera OP3 sudah disetujui), rujukan catatan keputusan menjadi D1 sampai D28, dan tautan log 26 serta 29 November ditambahkan.
- [`dokumentasi/INDEKS.md`](../INDEKS.md): entri 26, 27, dan 29 November ditambahkan.
- `.gitignore`: folder lokal `Claude outputs/` diabaikan. Isinya dua PNG kurva mAP50-95 versi 11 November yang hash-nya berbeda dari versi di `dokumentasi/model/gabungan/`, serta salinan lama `docs/TUTORIAL_T42_MANDIRI_SERVER.md` yang berbeda dari versi repositori. Folder tidak dihapus.
- Memory: [`arsip/memory/2026-11-29-grafik-deck-progres.md`](../../arsip/memory/2026-11-29-grafik-deck-progres.md).
