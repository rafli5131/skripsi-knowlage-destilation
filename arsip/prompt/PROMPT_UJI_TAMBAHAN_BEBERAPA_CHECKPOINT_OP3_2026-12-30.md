# Prompt uji tambahan OP3 dengan beberapa checkpoint

Tanggal: 30 Desember 2026. Status: **belum dijalankan**. Dijalankan oleh agen di **komputer OP3** (`/home/humanoid/bre_skripsi`), karena frame, label, dan bobot teacher utama hanya lengkap di sana.

| Bagian | Isi | Robot bergerak | Status |
|---|---|---|---|
| A | Akurasi sepuluh checkpoint pada Set Kamera 1 dan 2, offline | Tidak | Wajib |
| B | Runtime live KD hibrida dan supervised, tiga seed, diam dan berjalan | Ya, dijalankan operator | Opsional, hanya setelah Bhre menyetujui pada TH3 |

## Latar

Catatan penguji pada sidang: "lakukan pengujian tambahan dengan beberapa checkpoint".

**Keputusan Bhre (30 Desember 2026):** "beberapa checkpoint" berarti `best.pt` dari **seed pelatihan yang berbeda**, yaitu 42, 1337, dan 2025. Data TEST sudah dievaluasi pada ketiga seed, sedangkan pengujian kamera dan runtime di OP3 baru memakai satu checkpoint per model: KD hibrida seed 1337, supervised seed 1337, dan KD murni seed 42. Akibatnya, hasil di OP3 belum menunjukkan apakah selisih antarmodel konsisten antar-seed.

Pengujian antar-epoch **di luar lingkup**. Bobot per epoch (misalnya epoch 25, 50, atau 75) tidak ditemukan di `runs/`, dan pelatihan ulang tidak dapat dilakukan. Jangan mengganti pengujian ini dengan `last.pt`: berkas itu tidak ada di repositori untuk KD hibrida, sehingga perbandingannya tidak lengkap. Kurva VAL per epoch dari `results.csv` tetap tersedia bila perkembangan antar-epoch ditanyakan.

## Pertanyaan yang dijawab

1. Apakah selisih KD hibrida terhadap supervised pada citra kamera OP3 searah di ketiga seed?
2. Seberapa besar sebaran akurasi antar-seed pada citra kamera OP3 dibandingkan dengan selisih antarmodel?
3. (Bagian B) Apakah latensi, FPS efektif, CPU, dan RAM tetap berdekatan ketika checkpoint diganti pada arsitektur yang sama?

## Checkpoint

Semua berkas student adalah `best.pt` dan sudah terlacak di Git. Hash berikut cocok dengan `configs/model_registry.yaml`; hash sembilan student juga dihitung ulang dari berkas di laptop pada 30 Desember 2026.

| Kunci | Nama registri | Path | SHA-256 | Sudah diuji di OP3 |
|---|---|---|---|---|
| `teacher` | `teacher_fp32` | `/home/humanoid/ros2_jazzy/skripsi-yolo11-op3/artifacts/checkpoints/fp32/best.pt` | `e05b2b21f7faa68f65671f0aaae37ad962aa5e25c6b8b26853fd0b389d420b8c` | Ya |
| `hyb42` | `hybrid_full_seed42` | `runs/kd_hybrid/yolo11_tiny_hybrid_full_seed42/weights/best.pt` | `6cc425a2142fccb1ddc6be3d5fe070f27362c9fd3a71cc4e8dff346839e24c8a` | Belum |
| `hyb1337` | `hybrid_full_seed1337` | `runs/kd_hybrid/yolo11_tiny_hybrid_full_seed1337/weights/best.pt` | `cd6bcb8bd9316930a14f4f1c5f6ee408e8dd64dddb52fb3c1e8773cde310b363` | Ya |
| `hyb2025` | `hybrid_full_seed2025` | `runs/kd_hybrid/yolo11_tiny_hybrid_full_seed2025/weights/best.pt` | `68c4f20db711867e7bb508126638f09cbd482245887d835275d188ebd6e8afca` | Belum |
| `sup42` | `supervised_seed42` | `runs/supervised/yolo11_tiny_supervised_seed42_retry1/weights/best.pt` | `c2d940ec3800dde0e311df310438eaba28b4013d7819ad958a79489c5b36568e` | Belum |
| `sup1337` | `supervised_seed1337` | `runs/supervised/yolo11_tiny_supervised_seed1337/weights/best.pt` | `d41046c384c9795b7724db726a99abbbd26217ffa53c77412d5cfcf34a16e041` | Ya |
| `sup2025` | `supervised_seed2025` | `runs/supervised/yolo11_tiny_supervised_seed2025/weights/best.pt` | `0157546d16279d48b8ca5e0ec147b771202353daeb6195eaab93cb8872098301` | Belum |
| `kd42` | `kd_seed42` | `runs/kd/yolo11_tiny_pure_kd_v4_locked_seed42/weights/best.pt` | `2da0c0e58a5c1884358fe814f8992cda19bb7b58f292edc15f53b9081b6129c3` | Ya |
| `kd1337` | `kd_seed1337` | `runs/kd/yolo11_tiny_pure_kd_v4_seed1337/weights/best.pt` | `bb51513031b8b522303a6c51e7914f72adf523f4af1dad984415c69fe3833fe5` | Belum |
| `kd2025` | `kd_seed2025` | `runs/kd/yolo11_tiny_pure_kd_v4_seed2025/weights/best.pt` | `79997050873a1b9cf2759148d8315546b81845b7c0e02e6bfca656534b280389` | Belum |

"Belum" berarti belum masuk evaluasi 260 frame T38/T43 maupun 24 run T36.

## Larangan

- Tidak ada pelatihan, perekaman frame baru, atau perubahan label.
- Jangan mengubah atau menimpa hasil beku T36, T37, T38, T43, T44, dan T45 beserta folder `runs/` sumbernya. Semua keluaran ditulis ke direktori baru; hentikan bila direktori tujuan sudah ada.
- Jangan mengubah checkpoint, ambang, parameter evaluasi, atau alias `op3_default`. Hasil ini **tidak** dipakai untuk memilih ulang seed atau model utama. KD hibrida seed 1337 tetap model utama karena dipilih dari VAL.
- Semua hasil dilaporkan, termasuk bila urutan model berubah atau KD hibrida kalah pada suatu seed.
- Kode baru dibuat sebagai package baru; package lama hanya dipakai sebagai fungsi bersama.
- Pada Bagian A tidak ada kamera, node live, servo, torque, atau gait. Pada Bagian B, agen tidak mengirim perintah servo atau gait; operator yang menjalankannya.
- Jangan memasang paket, commit, atau push tanpa izin Bhre.
- Bila tidak yakin pada fakta teknis, katakan tidak yakin. Jangan merekonstruksi data yang tidak ada.

## Persiapan

1. Jalankan `git status --short`. Bila bersih, jalankan `git pull --ff-only origin main`. Bila tidak bersih, laporkan dan tunggu; jangan melakukan stash, reset, atau menghapus berkas.
2. Baca `arsip/agent.md`, `docs/DECISIONS.md` (D18, D20 sampai D24, D28, D39), `analisis_performa/tabel/T44_jalur_tunggal_op3_t38_t43.md`, `dokumentasi/2026-11-16/percobaan-41-jalur-tunggal-dan-runtime-op3/README_ID.md`, serta kode `ros2_packages/op3_single_path_eval/`.
3. Hitung SHA-256 kesepuluh checkpoint dan cocokkan dengan tabel di atas.
4. Pastikan input beku tidak berubah:

| Berkas | SHA-256 |
|---|---|
| `runs/op3_multi_session_eval/20261105_empat_model_primary260_v1/input_manifest.json` | `1ae146962a2bee7cde147e37e8c2b38f0866a2371b7ea3bb9069cdff3442bb88` |
| `runs/op3_multi_session_eval/20261105_empat_model_primary260_v1/results.json` | `2d3bd08ff18253f78c11ce6a37f6840ebd4da75768c0462c9efd7d7947cba112` |
| `runs/op3_t43_evaluation/20261112_reviewed_260/input_manifest.json` | `fa07869778b45ef97f9aab6dcf1947ccc5a7e47ef100255e5fada901e24e11b3` |
| `runs/op3_t43_evaluation/20261112_reviewed_260/results.json` | `dd9bb12431da08bc41ab028c9e5a1dde47a06532a13976893f80f217736175d9` |

   `make_frames` pada `op3_single_path_eval/identity.py` memeriksa hash setiap gambar dan label.

5. Aktifkan `.venv-op3-pytorch` dan catat versinya. Sesi 16 November memakai Python 3.12.3, PyTorch 2.4.1+cpu, dan Ultralytics 8.4.130. Bila berbeda, hentikan dan laporkan.
6. `runs/op3_multi_checkpoint_eval/` belum tercakup `.gitignore`. Sebelum evaluasi, tambahkan aturan untuk `**/dataset/images/`, `**/dataset/labels/`, dan `**/predictions*.jsonl` di bawah folder itu, lalu buktikan dengan `git check-ignore`. Frame, label, dan prediksi per frame tetap lokal.

**TH1.** Laporkan hash, versi, dan status Git. Lanjut ke Bagian A bila semuanya cocok; berhenti hanya bila ada yang berbeda.

## Bagian A. Akurasi sepuluh checkpoint pada kamera OP3

Buat package `ros2_packages/op3_multi_checkpoint_eval/` dengan keluaran `runs/op3_multi_checkpoint_eval/<YYYYMMDD>_sepuluh_checkpoint_01/`. Pakai ulang `make_frames` (`identity.py`), `ref_module`, `eval_predictions`, dan `predict` (`compare_paths.py`), serta `build_dataset` dan `ap_metrics` (`op3_multi_session_eval`). Jangan memanggil `main()` package lama karena daftar model dan folder keluarannya tetap. Tulis rencana beku `frozen_plan.json` (checkpoint, hash, pengaturan, dan aturan tafsir di bawah) sebelum inferensi pertama.

### A1. Set dan pengaturan

| Nama di naskah | Kelompok evaluasi | Frame |
|---|---|---:|
| Set Kamera 1 | `t38_primary` (200 berobjek, 60 negatif) | 260 |
| Set Kamera 1, gawang parsial | `t38_partial`, dilaporkan terpisah | 50 |
| Set Kamera 2 | `t43_combined`, dirinci `t43_idle` dan `t43_walking` | 260 (130 + 130) |

Kedua set tidak digabung. Semua inferensi memakai CPU FP32, `imgsz` 640, `max_det` 300, tanpa augmentasi, dan thread PyTorch 4/2.

| Jalur | Pengaturan | Keluaran |
|---|---|---|
| Predict path, protokol (**utama**, D28) | `model.predict`, confidence floor 0,001, NMS IoU 0,7 | mAP50, mAP50-95; precision, recall, F1 pada confidence > 0,25 |
| Validator path (pembanding) | `model.val`, confidence floor 0,001, NMS IoU 0,7 | mAP50, mAP50-95 |
| Predict path, runtime | confidence 0,25, NMS IoU 0,45 | precision, recall, F1 |

Pencocokan TP memakai kelas sama dan IoU ≥ 0,5. F1 utama adalah rerata harmonik precision dan recall makro (D11). Laporkan juga nilai per kelas, TP/FP/FN, dan jumlah frame negatif yang memuat prediksi di atas ambang.

### A2. Uji identitas

Evaluasi dahulu empat checkpoint lama (`teacher`, `hyb1337`, `sup1337`, `kd42`) dengan package baru. Hasilnya harus sama dengan `T44_jalur_tunggal_op3_t38_t43.csv` pada kelima kelompok, dengan toleransi absolut 1e-6:

- baris `predict_protocol` dan `predict_runtime` untuk jalur predict;
- kolom `AP50` dan `AP50_95` pada baris `historical_valAP_predictPR` untuk validator path.

**TH2.** Bila ada yang tidak identik, berhenti dan laporkan selisihnya. Jangan mengevaluasi enam checkpoint baru sebelum uji ini lulus.

### A3. Evaluasi enam checkpoint baru

Jalankan `hyb42`, `hyb2025`, `sup42`, `sup2025`, `kd1337`, dan `kd2025` dengan kode dan pengaturan yang sama persis. Simpan prediksi per frame dan `results.json` secara bertahap agar sesi yang terputus dapat diperiksa.

### A4. Analisis

1. Nilai setiap checkpoint, tanpa simpangan baku.
2. Rata-rata ± simpangan baku sampel (n = 3 seed) untuk KD hibrida, supervised, dan KD murni. Teacher hanya satu checkpoint, sehingga ditulis tanpa ±.
3. Selisih berpasangan pada seed yang sama: KD hibrida dikurangi supervised, dan KD murni dikurangi supervised, untuk setiap metrik, set, dan jalur. Tampilkan ketiga selisih, rata-ratanya, dan tandanya.
4. Selisih setiap seed KD hibrida terhadap teacher.
5. Posisi checkpoint yang dipakai di naskah (`hyb1337`, `sup1337`, `kd42`) dalam rentang tiga seed: terendah, tengah, atau tertinggi.

Aturan tafsir yang ditetapkan sebelum hasil dilihat:

| Keadaan | Rumusan |
|---|---|
| Tanda selisih sama pada ketiga seed dan pada kedua jalur | "Searah pada ketiga seed" untuk set tersebut |
| Tanda sama pada ketiga seed di predict path, tetapi tidak di validator path | "Searah pada predict path, bergantung pada jalur evaluasi" |
| Tanda berbeda pada sedikitnya satu seed di predict path | "Tidak konsisten antar-seed"; klaim keunggulan di naskah untuk set itu harus dilemahkan |

Tiga seed hanya mendukung analisis deskriptif. Jangan menulis klaim signifikansi. Jangan memperlakukan 260 frame sebagai 260 sampel independen karena frame berurutan berasal dari adegan yang sama.

### A5. Batas yang wajib ditulis

- **Label dapat menguntungkan checkpoint lama.** Pra-label Set Kamera 1 dibantu KD murni seed 42. Pra-label Set Kamera 2 berasal dari gabungan `teacher`, `hyb1337`, `sup1337`, dan `kd42`. Seluruh frame sudah ditinjau manusia, tetapi keenam checkpoint baru tidak ikut membentuk pra-label. Penurunan pada seed baru dapat berasal dari bias ini, bukan hanya dari variasi seed, dan data yang ada tidak dapat memisahkan keduanya.
- Pada 52 frame sampel, urutan mAP50-95 berubah ketika label peninjau kedua dipakai (D22).
- Kedua set berasal dari adegan terbatas, sehingga hasilnya tidak digeneralisasi ke lapangan atau pencahayaan lain.

**TH3.** Laporkan hasil Bagian A. Tunggu keputusan Bhre tentang pelaksanaan Bagian B.

## Bagian B. Runtime live tiga seed (opsional)

Lingkupnya enam checkpoint: `hyb42`, `hyb1337`, `hyb2025`, `sup42`, `sup1337`, dan `sup2025`. Semuanya berarsitektur sama (810.649 parameter; 2,43 GFLOPs), sehingga perbedaan besar **tidak diharapkan** dari ukuran model. Perbedaan dapat muncul dari jumlah deteksi yang diproses NMS dan pelacakan, suhu, atau urutan run. Ini dugaan yang diuji, bukan hasil.

Seed 1337 diukur ulang karena run lama diambil pada 2 dan 3 November 2026. Membandingkan seed baru dengan angka lama akan mencampur pengaruh seed dengan pengaruh hari. Angka baru tidak digabung dengan T36/T37 dan tidak menggantikannya.

### B1. Kondisi dan prosedur

Ikuti `PROMPT_UJI_ULANG_LIVE_SETARA_OP3_DENGAN_TEACHER.md` untuk keselamatan (Fase 0), kondisi setara (Fase 1), persiapan servo, kepala, dan adegan (Fase 2.3 sampai 2.5), prosedur run (Fase 4), dan kriteria run sah (Fase 5). Yang tetap berlaku: confidence 0,25; NMS IoU 0,45; `botsort.yaml`; thread 4/2; warm-up 30 frame; jendela ukur 60 detik; preview aktif; jeda minimal 120 detik. Perbedaannya hanya:

- daftar model, jadwal, dan `run_id` memakai prompt ini;
- `op3_equal_live_walk` mengirim perintah gait, sehingga **operator** yang menjalankannya sambil mendampingi robot (lihat D20);
- catat jumlah thread aktual setelah inisialisasi backend dan jumlah thread OpenBLAS bila dapat dibaca tanpa mengubah detektor, karena keduanya tidak terekam pada 24 run lama. Bila tidak dapat dibaca, tulis demikian.

Argumen model, dijalankan dari akar repositori:

- KD hibrida: `-p model_variant:=hybrid -p model_path:=<path hyb*>`;
- supervised: `-p model_variant:=supervised -p model_path:=<path sup*>`.

`model_path` **wajib** diisi pada semua run. Tanpa itu, varian `hybrid` memuat seed 1337 dan varian `supervised` memuat seed 42. Setelah setiap run, cocokkan `checkpoint_sha256` pada JSON dengan tabel checkpoint.

### B2. Jadwal

Tiga putaran × dua kondisi × enam checkpoint = **36 run**. Setiap checkpoint menempati setiap posisi urutan tepat satu kali pada keenam blok, dan tidak ada pasangan berurutan yang berulang.

| Putaran | Kondisi | Urutan |
|---|---|---|
| u1 | diam | `hyb42`, `sup42`, `sup2025`, `hyb1337`, `hyb2025`, `sup1337` |
| u1 | berjalan | `sup42`, `hyb1337`, `hyb42`, `sup1337`, `sup2025`, `hyb2025` |
| u2 | diam | `hyb1337`, `sup1337`, `sup42`, `hyb2025`, `hyb42`, `sup2025` |
| u2 | berjalan | `sup1337`, `hyb2025`, `hyb1337`, `sup2025`, `sup42`, `hyb42` |
| u3 | diam | `hyb2025`, `sup2025`, `sup1337`, `hyb42`, `hyb1337`, `sup42` |
| u3 | berjalan | `sup2025`, `hyb42`, `hyb2025`, `sup42`, `sup1337`, `hyb1337` |

Format `run_id`: `YYYYMMDD_ms_<kunci>_<idle|walk>_u<n>`. Run tidak sah tetap disimpan dan diulang pada akhir blok yang sama dengan akhiran `_ulang1`. Bila sesi harus dibagi, bagi pada batas putaran. Durasi detektor dan jeda minimum saja sekitar dua jam (36 × 195 detik), belum termasuk persiapan, telemetry, dan pengulangan.

**TH4.** Sebelum setiap blok berjalan, operator menyatakan area aman, robot didampingi, dan posisi robot berada di tanda lantai.

### B3. Analisis

1. Hitung latensi rata-rata, median, dan P95; FPS efektif dari cap waktu kamera; CPU proses (persen satu CPU logis dan persen 16 CPU logis); serta RSS per run.
2. Rata-ratakan tiga ulangan untuk setiap checkpoint dan kondisi. Setelah itu, hitung rata-rata ± simpangan baku antar-seed dari **tiga nilai checkpoint**. Jangan menganggap sembilan run sebagai sembilan sampel independen.
3. Laporkan sebaran antarulangan dan sebaran antar-seed secara terpisah, serta selisih berpasangan KD hibrida dikurangi supervised per seed dan kondisi.
4. Bandingkan `hyb1337` dan `sup1337` dengan T37 hanya secara deskriptif sebagai pemeriksaan perbedaan sesi.

KD murni dan teacher tidak diukur ulang, sehingga keduanya tidak dibandingkan langsung dengan angka baru.

## Keluaran

Nomor tabel dan percobaan berikut belum terpakai di repositori per 30 Desember 2026. Periksa ulang sebelum membuat berkas, lalu pakai nomor berikutnya bila sudah terisi.

| Keluaran | Isi |
|---|---|
| `analisis_performa/tabel/T46_akurasi_op3_sepuluh_checkpoint.{csv,md}` | Satu baris per checkpoint, set, dan jalur |
| `analisis_performa/tabel/T47_akurasi_op3_antar_seed.{csv,md}` | Rata-rata ± simpangan baku dan selisih berpasangan |
| `analisis_performa/tabel/T48_runtime_op3_tiga_seed_per_run.{csv,md}` | Bagian B, termasuk run tidak sah beserta alasannya |
| `analisis_performa/tabel/T49_runtime_op3_tiga_seed_ringkasan.{csv,md}` | Bagian B, ringkasan per checkpoint dan antar-seed |
| `dokumentasi/<tanggal>/percobaan-42-uji-beberapa-checkpoint-op3/` | `README_ID.md`, `README_EN.md`, grafik, manifest hash, log penyimpangan |

Grafik Bagian A: satu metrik per gambar, titik setiap seed terlihat, garis penghubung antar-seed berpasangan, dan teacher sebagai garis acuan. Garis bantu tipis tetapi terbaca. Jangan memakai grafik batang.

Tambahkan tautan pada `analisis_performa/INDEKS.md`, `dokumentasi/INDEKS.md`, `PETA_DATA_DAN_HASIL.md`, dan `arsip/prompt/inventaris_tabel_dan_prompt.md`. Catat pelaksanaan dan keputusan Bhre di `docs/DECISIONS.md` dengan nomor berikutnya, lalu tulis memory bertanggal di `arsip/memory/`. Jangan menulis nama penguji atau data pribadi di repositori.

## Laporan kepada Bhre

1. Hasil uji identitas.
2. Tabel per checkpoint dan rata-rata ± simpangan baku untuk Set Kamera 1 dan 2.
3. Jawaban atas pertanyaan 1 dan 2 menurut aturan tafsir A4, termasuk hasil yang tidak mendukung KD hibrida.
4. Kalimat naskah yang perlu diubah: periksa abstrak, Subbab 3.3.5, 6.2.4, 6.3 bagian kamera OP3, 6.7, 6.8, dan Kesimpulan. Sajikan sebagai usulan; naskah tidak diubah dari sesi ini. Usulan kalimat naskah tidak memuat kode tabel, kode keputusan, SHA-256, atau penyebutan agen.
5. Penyimpangan dari prompt, hal yang belum pasti, dan `git status --short`. Setelah itu tanyakan berkas yang boleh di-commit dan di-push.

## Titik henti

| Kode | Kapan | Tindakan |
|---|---|---|
| TH1 | Setelah audit hash dan versi | Lanjut bila cocok; berhenti bila berbeda |
| TH2 | Setelah uji identitas empat checkpoint | Lanjut bila identik; berhenti bila berbeda |
| TH3 | Setelah Bagian A | Tunggu keputusan Bhre tentang Bagian B |
| TH4 | Sebelum setiap blok berjalan | Tunggu konfirmasi operator |
