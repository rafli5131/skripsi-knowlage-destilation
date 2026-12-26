# Deteksi Objek ROBOTIS OP3 dengan YOLO11 dan Knowledge Distillation

Repositori penelitian ini membandingkan model deteksi objek untuk kamera robot humanoid **ROBOTIS OP3**. Sistem berbasis **ROS 2** mendeteksi tiga kelas: **bola (`ball`)**, **gawang**, dan **robot**. Penelitian membandingkan teacher YOLO11n dengan student YOLO11 skala **t kustom** yang dilatih secara Supervised, KD Murni, dan KD Hybrid.

Objek target pada lingkup skripsi ditempatkan statis; pengujian runtime dilakukan saat robot **diam** dan **berjalan**. Percobaan tracking yang pernah dilakukan adalah tambahan, bukan tujuan wajib penelitian.


> **Untuk sidang:** letak setiap Kode Program di naskah dan kode per rumusan masalah ada di [`PETA_KODE_PROGRAM.md`](PETA_KODE_PROGRAM.md). Berkas kerja asisten AI (prompt, memory, handoff, panduan agen) dikumpulkan di [`arsip/`](arsip/README.md).

## Status terkini

**Pembaruan dokumentasi 29 November 2026.** Tidak ada eksperimen baru. Tujuh grafik untuk deck progres dibuat ulang dari tabel yang sudah ada: kurva VAL per epoch satu metrik per gambar, sapuan confidence empat model, dan confusion matrix Set Kamera 1 (T38) dalam satu baris. Lihat [grafik deck progres](dokumentasi/2026-11-29/grafik-slide-progres/README_ID.md) dan [log 29 November](dokumentasi/2026-11-29/LOG_PROGRES_SKRIPSI.md).

**Pembaruan naskah 17 Desember 2026 (v85, 145 halaman).** V85: format menyeluruh: titik potong tabel kode program diukur ulang (Kode Program 5.1 dan 5.2, Tabel 5.3 dan 5.4 kini utuh satu halaman), ukuran huruf Daftar Istilah diseragamkan, keterangan Tabel 3.2 sampai 3.9 dan 5.1 rata tengah, baris sumber Tabel 4.6 dan catatan Tabel 6.20 tidak lagi terpisah; 145 halaman. Rincian v84: V84: sembilan diagram naskah (Gambar 2.3, 2.4, 3.1, 5.1, 5.10, 5.11, 5.12, 5.13, 5.14) digambar ulang hitam putih dengan font Carlito (setara Calibri), lebar 14 cm, isi teks dan nomor gambar tidak berubah; Gambar 5.9, 2.5, foto, skema, dan diagram vendor tidak diubah; sumber diagram dan berkas draw.io ada di `laporan/diagram-v84/`; 146 halaman. Rincian v83: V83: kata "Diadaptasi dari" dihapus dari keterangan sumber Gambar 2.2, 2.3, dan 2.4. Rincian v82: V82: semua saran wajib AUDIT_v81 dikerjakan: kalimat penjelas skor one2many/one2one pada Kode Program 5.3 (diverifikasi pada Ultralytics 8.4.130), istilah thread pada Gambar 5.13, definisi varian KD murni berbobot lokasi teacher, rentang latensi dan kenaikan F1 dikoreksi, "KD hibrida penuh" menjadi "KD hibrida" sesudah Subbab 1.5 termasuk grafik Bab 6 (scripts/build_grafik_naskah_v82.py), 20 singkatan baru di Daftar Istilah, penjelasan RSS dan Conv-BN fusion, bias label Set Kamera 1, kalimat Lampiran F.2, ruang kosong tengah bab paling besar 19%, dan 15 tabel atau kode bersambung dipotong tepat di batas halaman; v81: garis tabel bersambung dirapikan. Laporan audit: `AUDIT_v82.md` di folder naskah. v80: Pembuka Subbab 1.1 kini bersitasi ke Rossi, et al. (2024). v79: Audit ulang v78 menurut protokol: setiap klaim diberi bukti atau alasan teknis, informasi berulang diganti rujukan, dan tabel bersambung dipotong ulang. v78: dasar pustaka laju belajar AdamW dan patience, perapian tata letak Bab 3. Tata cara audit naskah (format, Panduan FILKOM, kata per kata, kalimat per kalimat, teori, tiga sudut pandang, dan reviewer jurnal) dibakukan di [`laporan/alat/PROTOKOL_AUDIT_LAPORAN.md`](laporan/alat/PROTOKOL_AUDIT_LAPORAN.md). v77: rancangan pengujian per rumusan masalah, asal hiperparameter, arsitektur model, dan saran YOLO26.

**Pembaruan naskah 15 Desember 2026 (v76, 139 halaman).** Subbab 6.6 kini menjelaskan mengapa teacher lemah pada Set Kamera 2.

**Pembaruan naskah 15 Desember 2026 (v71, 138 halaman).** Perbaikan hasil audit menyeluruh (abstrak, kesimpulan, Daftar Istilah, bahasa).

**Pembaruan naskah 15 Desember 2026 (v70, 137 halaman).** Diagram bersudut siku, SHA di dalam gambar dihapus, Gambar 5.9 berwarna, dan garis kisi grafik lebih tipis.

**Pembaruan naskah 15 Desember 2026 (v69, 138 halaman).** Subbab PyTorch dan Ultralytics, gambar kerangka KD, penjelasan teacher pada Set Kamera 2, dan penyebutan SHA dihapus.

**Pembaruan naskah 15 Desember 2026 (v68).** Format Subbab 1.6 diperbarui dan ABSTRACT kembali tegak.

**Pembaruan naskah 15 Desember 2026 (v67).** Referensi baru ROBOTIS n.d.e (e-Manual OP3 Quick Start) untuk butir (8) Gambar 5.5.

**Pembaruan naskah 15 Desember 2026 (v66, 136 halaman).** Kunci sitasi ROBOTIS n.d.a pada Subbab 5.1.1 dibetulkan.

**Pembaruan naskah 15 Desember 2026 (v65, 136 halaman).** Legenda konektor pada Gambar 5.5 (D49).

**Pembaruan naskah 15 Desember 2026 (v64, 136 halaman).** Keterangan persamaan dirapatkan, garis bawah potongan kode, Gambar 6.3 beresolusi penuh dengan legenda di luar grafik, dan audit menyeluruh (D48).

**Pembaruan naskah 15 Desember 2026 (v63, 136 halaman).** Latar belakang berpola piramida terbalik, Daftar Istilah dirapikan, dan audit format menyeluruh (D47).

**Pembaruan naskah 15 Desember 2026 (v62, 137 halaman).** Isi ABSTRACT dicetak miring.

**Pembaruan naskah 14 Desember 2026 (v61, 137 halaman).** Diagram alir hitam putih, Gambar 5.1 tanpa tumpang tindih, grafik Bab 6 berpetak, keterangan tabel rata tengah, dan Lampiran G masuk Daftar Isi (D46). Angka hasil tidak berubah.

**Pembaruan naskah 14 Desember 2026 (v60, 139 halaman).** Revisi dosen pembimbing atas v44 diterapkan (D45): latar belakang dan abstrak ditulis ulang, persamaan metrik pindah ke Bab 3, pengujian tambahan pindah ke Lampiran G, gambar perangkat keras dan diagram dibuat ulang. Angka hasil tidak berubah.

**Pembaruan naskah 14 Desember 2026 (v58, 140 halaman).** Tanggal Pernyataan Orisinalitas dan Prakata diisi. Angka hasil tidak berubah.

**Pembaruan naskah 14 Desember 2026 (v57, 140 halaman).** Tanda tangan penulis dipasang di versi digital. Teks dan angka hasil tidak berubah.

**Pembaruan naskah 13 Desember 2026 (v56, 140 halaman).** Satu butir Prakata dihapus. Angka hasil tidak berubah.

**Pembaruan naskah 13 Desember 2026 (v55, 140 halaman).** Perbaikan hasil audit menyeluruh dan Prakata diisi (D43). Angka hasil tidak berubah.

**Pembaruan naskah 10 Desember 2026 (v54, 139 halaman).** Subbab 3.3.4 menambahkan pembanding pustaka untuk temperatur 2 (D42). Angka hasil tidak berubah.

**Pembaruan naskah 8 Desember 2026 (v53, 139 halaman).** Dasar penetapan bobot KD dan temperatur ditambahkan di Subbab 3.3.4, dengan bukti kepekaan dari penyaringan T40 di Subbab 6.6.3 (D41). Angka hasil tidak berubah.

**Pembaruan naskah 8 Desember 2026 (v52, 139 halaman).** Format disesuaikan dengan Panduan Skripsi FILKOM v3.0: nomor persamaan di batas kanan, tabel terpotong diberi identitas atau dibuat utuh, Lampiran E dan F dirujuk dari bab utama, keterangan gambar Bab 6 diringkas, singkatan di abstrak dijabarkan, dan nomor halaman diseragamkan (D40). Angka hasil tidak berubah.

**Pembaruan naskah 8 Desember 2026 (v51, 140 halaman).** Hasil audit sudut pandang penguji: jalur evaluasi kamera OP3 dan alasan keterbatasan hasil kamera diselaraskan di abstrak, Bab 3, Bab 6, dan kesimpulan; penyebab beban CPU dirumuskan sesuai bukti *replay*; riwayat *teacher* utama disebut dan diperiksa dengan *teacher* T42 yang dilatih ulang (D39); perbaikan kecil serta Gambar 3.1 dan 5.10. Angka hasil tidak berubah.

**Pembaruan naskah 8 Desember 2026 (v50, 138 halaman).** Tabel 5.2 baru berisi kolom `results.csv` yang dicatat selama pelatihan dan aturan pemilihan `best.pt` (*fitness* = mAP50-95 VAL); Tabel 6.3 baru berisi *epoch* terbaik dan metrik VAL sembilan *run* (3 metode x 3 *seed*), diperiksa `scripts/cek_angka_naskah.py` (688 sel cocok). Nomor Tabel 5.3 dan 6.4 sampai 6.22 bergeser.

**Pembaruan naskah 7 Desember 2026 (v49, 136 halaman).** Perbaikan hasil pembacaan ulang kata per kata seluruh naskah v48: miring pada abstract, kalimat bab 6 tentang keterangan sumber yang tidak lagi benar dihapus, rujukan subbab 6.7 ke 6.8, keterangan baterai gambar 5.6, rujukan persamaan pada kode program 5.2, tab baris keterangan persamaan, dan perapian bahasa.

**Pembaruan naskah 7 Desember 2026 (v48, 136 halaman).** Atas permintaan penulis, baris sumber gambar 4.1 dan 4.4 yang merujuk skripsi kakak tingkat (brilliant, 2024) dihapus karena foto dan diagramnya berasal dari penulis dan dokumentasi laboratorium; sitasi brilliant (2024) di teks tetap (d38).

**Pembaruan naskah 7 Desember 2026 (v47, 136 halaman).** Perbaikan hasil audit menyeluruh v46 (d37): abstrak menyebut "sekitar sepertiga" *frame* tanpa objek, kesimpulan butir 1 dan 2 diperjelas, pembuka paragraf kedua subbab 6.2.4 tidak lagi berulang, sistematika bab 5 menyebut rumusan *loss* kd, dan empat istilah ditambahkan ke daftar istilah (c2psa, *confidence floor*, *confidence sweep*, sppf). **Titik bimbingan:** naskah yang diserahkan ke dosen pembimbing adalah **v44** (2 Desember 2026, 134 halaman). v45 dan sesudahnya adalah revisi mandiri penulis yang belum ditinjau dosen pembimbing (D37).

**Pembaruan naskah 7 Desember 2026 (v46, 136 halaman).** Saran penguji diterapkan (D36): rincian Bab 1 diringkas dan satu batasan masalah dihapus; rumusan tiga suku distilasi dipindah dari Subbab 2.2.5 ke Subbab 5.1.2.2 sebagai Persamaan 5.1 sampai 5.6 dan Gambar 5.10 dibuat ulang; panduan membaca grafik Bab 6 disatukan; perbandingan jalur evaluasi TEST dan kepekaan label dipindah ke Lampiran F baru; analisis dibuka dengan jawaban langsung; keterbatasan dihimpun di Subbab 6.8; kesimpulan dipadatkan.

**Pembaruan naskah 7 Desember 2026 (v45, 136 halaman).** Abstract berbahasa Inggris dicetak miring; Lampiran E Kode Program berisi pemanggilan pelatihan KD (29 baris) dan pencatatan data runtime per frame (26 baris), disalin apa adanya dari scripts/train_kd.py dan scripts/op3_pytorch_detector.py (D35).

**Pembaruan naskah 2 Desember 2026 (v44, 134 halaman).** Baris "Sumber" untuk karya penulis sendiri (hasil pengujian dan tangkapan layar Humanoid-Atom) dihapus, perujukan sekunder memakai "disitasi dalam", judul halaman PENGESAHAN, kendali widow/orphan, ukuran huruf tabel diseragamkan, dan sistematika Bab 2 serta Bab 6 disesuaikan (D34).

**Pembaruan naskah 2 Desember 2026 (v43, 137 halaman).** Gambar 2.2 dan Tabel 2.3 lapangan KRSBI Humanoid (Pedoman KRI 2024), Subbab 2.2.2 KRSBIH; Gambar 4.2 dan Tabel 4.7 panel belakang Intel NUC12WSHi5 (TPS NUC12WS); Subbab 4.5.1.3 U2D2 dengan Gambar 4.3 dan Tabel 4.8; tabel servo XM430-W350-R diperluas; dua referensi baru dan lima istilah baru (D33).

**Pembaruan naskah 2 Desember 2026 (v42, 133 halaman).** Sumber gambar "dokumentasi penulis" dan "Brilliant (2024)" dihapus atas permintaan penulis (sumber ROBOTIS, Intel, Logitech, dan Khanam dan Hussain tetap); Gambar 3.2 sampai 3.4 tangkapan layar himpunan data di Roboflow; Gambar 5.4 diganti diagram koneksi buatan penulis; Gambar 5.6 skema pengendali utama (Intel NUC12WSHi5) dan Gambar 5.7 skema sub-controller dan aktuator (D32).

**Pembaruan naskah 2 Desember 2026 (v41, 130 halaman).** Subbab baru 6.7 "Perbandingan Teacher dan KD Hibrida" (Evaluasi Keseluruhan menjadi 6.8): Tabel 6.23 ringkasan, Gambar 6.31 rasio KD hibrida terhadap teacher (dot plot), dan Gambar 6.32 latensi terhadap mAP50-95 TEST, ditambah satu paragraf di Kesimpulan. Supervised dan KD murni tetap sebagai pembanding (D31). Grafik: [`dokumentasi/2026-12-02/grafik-naskah-v41/`](dokumentasi/2026-12-02/grafik-naskah-v41/README_ID.md).

**Pembaruan naskah 2 Desember 2026 (v40, 127 halaman).** Atas permintaan penulis: Lampiran E (jejak data) dihapus dari naskah, baris sumber hasil pengujian menjadi "Sumber: hasil pengujian" tanpa kode tabel repositori (T-nn), tabel dan kode program yang terpotong halaman tidak lagi diberi judul "(lanjutan)" (baris nama kolom diulang otomatis), dan Saran ditambah penggabungan KD hibrida dengan kuantisasi seperti QAT (D30). Jejak angka tetap tersedia di repositori: [`jejak-angka-naskah`](dokumentasi/2026-12-01/jejak-angka-naskah/RINGKASAN.md).

**Pembaruan naskah 2 Desember 2026 (v39, 132 halaman, siap cetak).** Perbaikan tata letak dan audit cetak: baris sumber tidak lagi menyeret gambar berikutnya ke halaman baru, judul kolom Tabel 6.19 utuh, label grafik "KD hibrida penuh", Gambar CPU dan RSS dipisah (Bab 6 berisi 30 gambar), karakter tak terlihat dihapus dari naskah, dan gambar tidak lagi melewati margin kanan. Grafik: [`dokumentasi/2026-12-02/grafik-naskah-v39/`](dokumentasi/2026-12-02/grafik-naskah-v39/README_ID.md).

**Pembaruan naskah 2 Desember 2026 (v38, 134 halaman).** Seluruh grafik Bab 6 dibuat ulang pada 600 dpi dengan sumbu diperbesar agar selisih kecil terlihat; grafik batang perbandingan model diganti *box plot* (tiga *seed*) atau *dot plot* (satu nilai per model), satu grafik per gambar, sehingga Bab 6 kini memiliki 29 gambar. Perbaikan audit format: Lampiran E masuk Daftar Isi dan Daftar Lampiran, tabel terpotong halaman diberi judul "(lanjutan)", baris sumber tidak lagi terpisah dari gambarnya, Daftar Istilah ditambah *box plot*, *dot plot*, dan CPU logis, serta abstrak memuat lebih sedikit angka. Angka naskah tetap cocok (634 sel, 31 angka turunan). Grafik: [`dokumentasi/2026-12-02/grafik-naskah-v38/`](dokumentasi/2026-12-02/grafik-naskah-v38/README_ID.md).

**Pembaruan naskah 1 Desember 2026 (v37, 127 halaman).** Atas masukan dosen: grafik batang TEST diganti *box plot* satu metrik per gambar (Gambar 6.4, 6.5, 6.11 sampai 6.13, desain sama dengan deck 30 November); CPU disajikan dalam persen kapasitas 16 CPU logis (skala 0 sampai 100%) dengan penjelasan nilai sekitar 1.300% per satu CPU logis (Tabel 6.20, 6.21, C.1, Gambar 6.23, 6.24); setiap tabel dan gambar hasil diberi baris sumber dan Lampiran E memetakan setiap angka ke berkas repo. [Pemeriksaan ulang angka](dokumentasi/2026-12-01/jejak-angka-naskah/RINGKASAN.md): 634 sel pada 23 tabel dan 31 angka turunan cocok dengan data. Grafik: [`dokumentasi/2026-12-01/grafik-naskah-v37/`](dokumentasi/2026-12-01/grafik-naskah-v37/README_ID.md).

**Pembaruan dokumentasi 26 November 2026.** Video tambahan tersedia untuk KD Murni [diam](dokumentasi/2026-11-26/video-kd-murni-servo-nyala-diam-DEtVov/README.md) dan [berjalan](dokumentasi/2026-11-26/video-kd-murni-berjalan-ulang-UsAdhG/README.md), serta Teacher [diam](dokumentasi/2026-11-26/video-teacher-servo-nyala-diam-mVFgzU/README.md) dan [berjalan](dokumentasi/2026-11-26/video-teacher-berjalan-rI3JhV/README.md). Video Teacher berjalan memakai deteksi asli tanpa estimasi gawang; cuplikan awal tidak menampilkan kotak gawang. Rincian dan keterbatasan: [log 26 November](dokumentasi/2026-11-26/LOG_PROGRES_SKRIPSI.md). Ini dokumentasi tambahan, bukan benchmark.

**Status 17 Desember 2026.** Eksperimen utama skripsi sudah selesai. Naskah skripsi tujuh bab sudah sampai versi **v85** (17 Desember 2026, 145 halaman; titik bimbingan dosen v44) dengan empat rumusan masalah yang membandingkan KD hibrida, *supervised*, dan *teacher*, semua gambar terisi, dan Daftar Referensi berformat seragam Panduan Skripsi FILKOM v3.0. Pekerjaan naskah yang tersisa berupa isian penulis dan konfirmasi pembimbing; lihat tabel di bawah dan [log 25 November](dokumentasi/2026-11-25/LOG_PROGRES_SKRIPSI.md). Video dokumentasi tambahan tersedia untuk KD Hybrid pada kondisi [diam](dokumentasi/2026-11-25/percobaan-rekam-langsung-hybrid-diam-7XI3a1/README.md) dan [gait](dokumentasi/2026-11-25/video-hybrid-berjalan-siap-CzQtsf/README.md), serta Supervised pada kondisi [diam](dokumentasi/2026-11-25/video-supervised-diam-5EaLDf/README.md) dan [gait](dokumentasi/2026-11-25/video-supervised-berjalan-J3VBar/README.md). Video-video ini bukan benchmark tambahan.

| No | Pelaku | Pekerjaan yang tersisa | Rujukan |
|---|---|---|---|
| 1 | Penulis | Isi tanggal ujian (satu-satunya isian yang tersisa; Prakata dan tanggal tanda tangan sudah terisi) dan tempel e-meterai pada PDF final | [Halaman awal](laporan/draf-7-bab/HALAMAN_AWAL.md) |
| 2 | Selesai | Foto rangkaian elektronika (Brilliant, 2024) sudah dipastikan berasal dari unit penelitian; penanda `[PERLU DICEK]` dihapus 27 November | [Bab 5](laporan/draf-7-bab/BAB_5_PERANCANGAN_IMPLEMENTASI.md) |
| 3 | Penulis dan pembimbing | Penyajian CPU di Bab 6 diubah pada v37 menjadi persen kapasitas 16 CPU logis (skala 0 sampai 100%) atas masukan dosen (D29); nilai per satu CPU logis tetap ditampilkan dan dijelaskan. Jalur angka utama kamera OP3 sudah disetujui pada 27 November (D28: *predict path*); empat rumusan masalah dan KF-03 sudah disetujui lisan pada 25 November (D25) | [D25 dan D28](docs/DECISIONS.md) · [Bab 6](laporan/draf-7-bab/BAB_6_PENGUJIAN_DAN_PEMBAHASAN.md) |
| 4 | Selesai | Cek KBBI VI Daring sudah diterapkan pada v25 | `E:\Kuliah\Thesis\Laporan\Skripsi\CEK_KBBI.md` |
| 5 | Penulis | Simpan salinan kedua bobot teacher utama dan enam bobot T42 di drive pribadi (salinan laptop sudah ada sejak 16 November, hash cocok) | [`model_registry.yaml`](configs/model_registry.yaml) |

T43 dipisahkan dari T38 karena konvensi kotak berbeda, dan pra-labelnya memakai gabungan keempat model yang dievaluasi. Frame, label, dan log robot tetap lokal kecuali ada instruksi publikasi. Bobot teacher tidak masuk repo.

## Naskah skripsi

Naskah berjudul **Implementasi *Knowledge Distillation* untuk Deteksi Objek pada Robot Humanoid ROBOTIS OP3** dan memakai struktur tujuh bab (D17). Berkas yang diserahkan adalah DOCX dan PDF; folder `laporan/draf-7-bab/` menyimpan salinan teksnya untuk dibaca dan dicocokkan dengan bukti di repositori.

| Yang dicari | Lokasi |
|---|---|
| Naskah DOCX dan PDF v1 sampai v85 (v44 = versi yang diserahkan ke dosen pembimbing) | `E:\Kuliah\Thesis\Laporan\Skripsi\Skripsi_KD_OP3_vNN.docx` dan `.pdf` |
| Catatan perubahan setiap versi | `E:\Kuliah\Thesis\Laporan\Skripsi\CATATAN_SUNTING_vNN.md` · [ringkasan v1 sampai v85](dokumentasi/2026-11-25/LOG_PROGRES_SKRIPSI.md#riwayat-naskah-13-sampai-25-november) |
| Salinan Markdown Bab 1-7, halaman awal, daftar referensi, dan lampiran | [`laporan/draf-7-bab/`](laporan/draf-7-bab/README.md) |
| Padanan istilah naskah dan kode repositori (Set Kamera 1 = T38, Set Kamera 2 = T43, dan seterusnya) | [README draf](laporan/draf-7-bab/README.md#padanan-istilah-naskah-dan-kode-repositori) |
| Sumber pembangun naskah (skrip, gambar, grafik) | `E:\Kuliah\Thesis\Laporan\Skripsi\kerja\sumber_naskah_v58.zip` dan `sumber_naskah_v58_grafik.zip`, lalu tambahan `sumber_naskah_v82.zip` dan `sumber_naskah_v61_grafik.zip` (ekstrak keempatnya berurutan ke satu folder; grafik Bab 6 v82 diambil dari `dokumentasi/2026-12-16/grafik-naskah-v82/`) |

| No | Rumusan masalah | Pengujian | Hasil singkat |
|---|---|---|---|
| 1 | Akurasi berdasarkan mAP *student* KD hibrida dibandingkan *supervised* dan *teacher* | Subbab 6.2 | mAP50-95 TEST KD hibrida 0,7469, lebih tinggi 0,0244 daripada *supervised* pada ketiga pasangan *seed*; keunggulan ini tidak konsisten pada kamera OP3 |
| 2 | *Precision*, *recall*, dan F1 ketiga model | Subbab 6.3 | Pada ambang *runtime*, F1 TEST KD hibrida dan *supervised* setara (0,9334 dan 0,9337) |
| 3 | Latensi dan FPS ketiga model saat diam dan berjalan | Subbab 6.4 | KD hibrida 64,70 ms / 13,60 FPS (diam) dan 71,47 ms / 12,54 FPS (berjalan); *supervised* 73,12 ms / 12,14 FPS dan 70,80 ms / 12,64 FPS; *teacher* sekitar 96 ms / 9,9 FPS. Kecepatan berasal dari ukuran *student*, bukan dari KD |
| 4 | Penggunaan CPU dan RAM ketiga model | Subbab 6.5 | CPU proses sekitar 1.300% pada semua model; RSS KD hibrida dan *supervised* 356 sampai 359 MiB dibanding 371 sampai 372 MiB pada *teacher* |

<details>
<summary>Riwayat progres 12 sampai 25 November 2026</summary>

Per 24 sampai 27 November 2026, naskah disunting dari v9 sampai v36 (v21: rumusan masalah disempurnakan dan skala t didefinisikan sebagai skala khusus; v22: pemeriksaan menyeluruh format, struktur, dan kebahasaan; v23: pengertian dan perbedaan *seed*; v24: alasan *supervised* *seed* 1337; v25: cek KBBI VI Daring dan ROBOTIIK; v26 dan v27: Gambar 5.7 digambar ulang; v28: istilah Inggris miring menggantikan padanan yang janggal; v29: Daftar Istilah menjadi Lampiran E; v30: judul kolom Tabel C.1 dirapikan; v31: dua rujukan diperbarui ke versi terbit atau terbaru, Gambar 5.1, 5.6, 5.10, 5.11 diperjelas, alasan median, P95, dan tanpa selang kepercayaan ditambahkan, butir kesimpulan dibuka dengan jawaban langsung; v32: *predict path* ditetapkan sebagai jalur utama kamera OP3 (D28); v33: sisa kata "penerbitan" disamakan menjadi *publish*; v34: kata janggal seperti "resep pelatihan", "sidik jari", "lewat", dan "dibanding" diganti, dan variasi "memakai"/"menggunakan" diseimbangkan; v35: "titik mengambang" menjadi *floating point*; v36: Daftar Istilah kembali ke halaman awal, abstrak dirapikan, Gambar 2.1 diganti foto tampak depan) dan dokumentasi repositori disesuaikan dengan naskah tersebut: [salinan Markdown naskah](laporan/draf-7-bab/README.md), [log 25 November](dokumentasi/2026-11-25/LOG_PROGRES_SKRIPSI.md), [memory 25 November](arsip/memory/2026-11-25-naskah-skripsi-v20.md), serta D25 sampai D27 di [catatan keputusan](docs/DECISIONS.md). Draf ringkas tujuh bab sebelumnya disimpan di [`laporan/arsip/draf-7-bab-2026-11-23/`](laporan/arsip/draf-7-bab-2026-11-23/README.md).

Per 23 November 2026 (status saat itu): Semua eksperimen untuk RM1 sampai RM5 sudah selesai, dan tidak ada pekerjaan yang tersisa di robot atau server. Bukti yang dipakai naskah terkumpul di tiga folder: [`bukti_kebutuhan/`](bukti_kebutuhan/README.md) untuk uji KF/KNF, [`jejak_waktu/`](jejak_waktu/README.md) untuk waktu training, evaluasi, dan run live, serta [`log_op3_pelengkap/`](log_op3_pelengkap/README.md) dan [`log_lab_server_pelengkap/`](log_lab_server_pelengkap/README.md) untuk log mentah pendukung. Sisa pekerjaan ada di laptop: keputusan jalur angka utama T38/T43 dan penyajian CPU (RM5) bersama pembimbing, konfirmasi status KF-03, dan penulisan naskah tujuh bab.

Per 23 November 2026, laptop kerja dipindah ke Ubuntu 24.04. Dengan `env -u PYTHONPATH`, seluruh tes selain `test_kd_hybrid.py` lulus (40/40), termasuk empat tes yang gagal di Windows; lihat [laporan uji laptop Ubuntu](dokumentasi/2026-11-23/LAPORAN_UJI_LAPTOP_UBUNTU.md).

Per 23 November 2026, [log pelengkap OP3](log_op3_pelengkap/README.md) sudah diambil dari robot lewat SSH, dengan robot hanya dibaca. Log jendela 15 run live diekstrak dengan hash cocok terhadap T36; ekstraksi ulang 9 run lama identik dengan berkas di repositori. Metadata capture T38/T43 dan catatan training teacher juga disalin. [Jejak waktu](jejak_waktu/README.md) dan [bukti kebutuhan](bukti_kebutuhan/README.md) dibangkitkan ulang dengan log tersebut; `timestamp` teacher ditempatkan sebagai waktu mulai training. Lihat [log 23 November](dokumentasi/2026-11-23/LOG_PROGRES_SKRIPSI.md).

Per 21 November 2026, bukti uji kebutuhan dikumpulkan di [`bukti_kebutuhan/`](bukti_kebutuhan/README.md): KF-01, KF-02, KF-04, dan KNF-01 lulus pada 24 run, KF-03 lulus dengan catatan pada sesi bola bergerak percobaan 27, dan KF-05 lulus untuk contoh preview yang tersedia. Bab 3, 4, 6, dan 7 draf tujuh bab diperbarui dengan hasil tersebut serta T44/T45, dan [audit hash manifest](analisis_performa/AUDIT_HASH_MANIFEST_20261121.md) mencatat manifest yang tertinggal dari berkasnya. [Jejak waktu](jejak_waktu/README.md) merangkum waktu mulai dan selesai sembilan training utama, sesi TEST, verifikasi jalur, dan 24 run live; log per frame 15 run live, manifest capture T38/T43, dan catatan training teacher akan dilengkapi dari robot dengan [prompt pelengkap log OP3](arsip/prompt/PROMPT_PELENGKAP_LOG_OP3_2026-11-23.md). Tidak ada eksperimen yang tersisa di robot atau server; sisa pekerjaan adalah keputusan jalur angka utama T38/T43, penyajian CPU RM5, konfirmasi status KF-03, dan penulisan naskah. Lihat [log 21 November](dokumentasi/2026-11-21/LOG_PROGRES_SKRIPSI.md).

Per 16 November 2026, [T44 jalur tunggal OP3](analisis_performa/tabel/T44_jalur_tunggal_op3_t38_t43.md) dan [T45 rincian latensi dan CPU](analisis_performa/tabel/T45_rincian_latensi_dan_cpu_op3.md) selesai secara offline. Uji identitas lulus; enam endpoint faktor student pada T38 tidak cocok dan tidak ditafsirkan. Kontrol OpenBLAS menunjukkan pengaruh besar pada CPU replay, dengan keterbatasan yang dijelaskan pada T45. Pada hari yang sama, bobot teacher utama disalin dari OP3 ke server dan laptop dengan hash cocok, lalu [baris teacher verifikasi jalur TEST](analisis_performa/lab_server/verifikasi_jalur_test_20261116_teacher/RINGKASAN.md) selesai (D24): mAP50–95 resmi 0,7800 dan predict 0,7791; F1 resmi 0,9290, predict 0,9120, dan runtime 0,9354. Selisih F1 predict teacher (-0,0170) lebih besar daripada student dan berasal dari presisi; pada rerata kelompok teacher tetap teratas di ketiga jalur. [Spesifikasi server lab](environment/README.md#server-hardware-observed-2026-11-16) juga dicatat: VM KVM Debian 12, AMD EPYC 7413 80 vCPU, RAM 283 GiB, dan 3 × NVIDIA L40 (driver 535.261.03, CUDA 12.2).

Per 13 November 2026, [verifikasi jalur inferensi TEST](analisis_performa/lab_server/verifikasi_jalur_test_20261113/RINGKASAN.md) selesai untuk sembilan student (D23). Pada ambang yang sama, angka `model.predict` dan angka TEST resmi (`model.val`) berselisih paling besar 0,0035 untuk rerata mAP50–95 kelompok dan 0,0024 untuk F1, dan urutan mAP50–95 tidak berubah. Pada ambang runtime 0,25/0,45, F1 semua model naik 0,02 sampai 0,07, dan F1 Hybrid serta Supervised setara (0,9334 dan 0,9337). T05/T30 tidak diubah. Lihat [log 13 November](dokumentasi/2026-11-13/LOG_PROGRES_SKRIPSI.md) dan [catatan keputusan](docs/DECISIONS.md) (D18 sampai D23).

Per 12 November 2026, grafik garis runtime dari 24 run, evaluasi set frame baru [T43](dokumentasi/2026-11-12/percobaan-39-evaluasi-t43/README_ID.md) beserta [uji sensitivitasnya](dokumentasi/2026-11-12/percobaan-40-sensitivitas-t43/README_ID.md), dan [draf tujuh bab](laporan/draf-7-bab/README.md) sudah selesai. Audit menemukan 18 hash PNG akurasi historis tidak cocok dengan manifest awal; [grafik reproduksi](dokumentasi/2026-11-12/grafik-akurasi-terverifikasi/README.md) memiliki manifest terpisah. Lihat [log 12 November](dokumentasi/2026-11-12/LOG_PROGRES_SKRIPSI.md).


Tabel langkah berikutnya per 23 November 2026:

| No | Tempat | Pekerjaan | Prompt atau rujukan |
|---|---|---|---|
| 1 | Laptop dengan SSH ke OP3 | Prompt pelengkap log selesai 23 November: 15/15 log jendela run live, metadata capture T38/T43, dan catatan training teacher tersimpan di `log_op3_pelengkap/` (robot hanya dibaca). Tidak ada pekerjaan robot yang tersisa. | [Log pelengkap OP3](log_op3_pelengkap/README.md) · [Laporan sesi](log_op3_pelengkap/LAPORAN_SESI.md) · [Jejak waktu](jejak_waktu/README.md) |
| 2 | Server lab | Baris teacher verifikasi jalur TEST selesai 16 November (D24). Spesifikasi perangkat server dicatat 16 November. Penyajian kolom jalur predict atau runtime di Bab 6 menunggu keputusan Bhre. | [Hasil teacher](analisis_performa/lab_server/verifikasi_jalur_test_20261116_teacher/RINGKASAN.md) · [Hasil student](analisis_performa/lab_server/verifikasi_jalur_test_20261113/RINGKASAN.md) · [D23–D24](docs/DECISIONS.md) · [Spesifikasi server](environment/README.md#server-hardware-observed-2026-11-16) |
| 3 | Laptop | Mengembangkan naskah tujuh bab (D17) dari proposal Bab 1–3 dan pola skripsi FILKOM. Uji KF/KNF sudah terkumpul (21 November); pilihan jalur angka utama T38/T43 sudah disetujui pembimbing pada 27 November (D28: *predict path*); cara penyajian CPU (kini RM4) sudah memakai dua bentuk di naskah v36. | [Draf tujuh bab](laporan/draf-7-bab/README.md) · [Bukti KF/KNF](bukti_kebutuhan/README.md) · [Log 21 November](dokumentasi/2026-11-21/LOG_PROGRES_SKRIPSI.md) |
| 4 | Laptop | Cadangan bobot teacher utama dan enam bobot T42 tersimpan di laptop sejak 16 November dengan hash cocok; salinan kedua di drive pribadi masih disarankan. | [`model_registry.yaml`](configs/model_registry.yaml) · [T42](analisis_performa/tabel/T42_ablasi_teacher_yolo11s_val.md) |

</details>

## Mulai dari sini

| Ingin melihat | Buka |
|---|---|
| Naskah skripsi dan pekerjaan yang tersisa | [Naskah skripsi](#naskah-skripsi) · [Status terkini](#status-terkini) |
| Hasil, grafik dan dokumentasi setiap model | [Indeks empat model](dokumentasi/model/README.md) |
| Confusion matrix empat model dalam satu gambar | [Jumlah kotak](dokumentasi/model/gabungan/confusion_matrix_empat_model_jumlah_id.png) · [Persentase](dokumentasi/model/gabungan/confusion_matrix_empat_model_persen_id.png) · [Cara membaca](dokumentasi/model/gabungan/README.md) |
| Grafik akurasi, runtime dan training | [Indeks 30 grafik HD: Indonesia dan Inggris](dokumentasi/2026-11-09/visualisasi-tambahan-empat-model/README.md) |
| Contoh gambar dan video deteksi | [Empat screenshot dan video Supervised 10 detik](dokumentasi/2026-11-09/visualisasi-tambahan-empat-model/README.md#contoh-hasil-deteksi) · [Ringkasan di halaman ini](#contoh-hasil-kamera-dan-rekaman) |
| Grafik deck progres: kurva VAL per epoch per metrik, sapuan confidence, confusion matrix satu baris | [Grafik dan manifest](dokumentasi/2026-11-29/grafik-slide-progres/README_ID.md) · [Skrip](scripts/build_grafik_slide_progres_20261129.py) |
| Grafik garis akurasi per epoch dan sapuan confidence | [Per model dan gabungan](dokumentasi/model/README.md) · [Kurva mAP50–95 VAL tiga metode](dokumentasi/model/gabungan/kurva_map50_95_val_per_epoch_id.png) · [Versi dengan hash terverifikasi](dokumentasi/2026-11-12/grafik-akurasi-terverifikasi/README.md) |
| Keputusan dan progres terbaru | [Log 29 November 2026](dokumentasi/2026-11-29/LOG_PROGRES_SKRIPSI.md) · [Log 26 November 2026](dokumentasi/2026-11-26/LOG_PROGRES_SKRIPSI.md) · [Log 25 November 2026](dokumentasi/2026-11-25/LOG_PROGRES_SKRIPSI.md) · [Log 23 November 2026](dokumentasi/2026-11-23/LOG_PROGRES_SKRIPSI.md) · [Log 21 November 2026](dokumentasi/2026-11-21/LOG_PROGRES_SKRIPSI.md) · [Log 16 November 2026](dokumentasi/2026-11-16/LOG_PROGRES_SKRIPSI.md) · [Log 13 November 2026](dokumentasi/2026-11-13/LOG_PROGRES_SKRIPSI.md) · [Catatan keputusan D1–D28](docs/DECISIONS.md) |
| Verifikasi jalur `model.val` vs `model.predict` pada TEST | [Ringkasan student](analisis_performa/lab_server/verifikasi_jalur_test_20261113/RINGKASAN.md) · [Ringkasan teacher](analisis_performa/lab_server/verifikasi_jalur_test_20261116_teacher/RINGKASAN.md) · [Skrip](scripts/verify_test_inference_path.py) · D23–D24 |
| Bukti uji kebutuhan KF-01 sampai KF-05 dan KNF-01 | [Ringkasan kasus uji](bukti_kebutuhan/README.md) · [Skrip](scripts/build_bukti_kebutuhan.py) |
| Audit hash manifest | [Ringkasan](analisis_performa/AUDIT_HASH_MANIFEST_20261121.md) · [Skrip](scripts/audit_manifest_hashes.py) |
| Jejak waktu training, evaluasi, dan run live | [Kronologi dan garis waktu](jejak_waktu/README.md) · [Skrip](scripts/build_jejak_waktu.py) |
| Log pelengkap dari OP3: log jendela 15 run, metadata capture T38/T43, catatan training teacher | [Ringkasan dan tabel](log_op3_pelengkap/README.md) · [Laporan sesi](log_op3_pelengkap/LAPORAN_SESI.md) · [Package](ros2_packages/op3_log_pelengkap/README.md) |
| Spesifikasi server lab dan environment | [Provenance environment dan perangkat](environment/README.md) · [Keluaran perintah 16 November](environment/spesifikasi_server_20261116.txt) |
| Naskah skripsi v85 (salinan Markdown) | [Indeks Bab 1–7, halaman awal, referensi, dan lampiran](laporan/draf-7-bab/README.md) · [Draf ringkas 23 November (arsip)](laporan/arsip/draf-7-bab-2026-11-23/README.md) |
| Evaluasi tambahan kamera T43 | [Tabel dan batas interpretasi](analisis_performa/tabel/T43_akurasi_op3_empat_model_260.md) · [Grafik dan confusion matrix](dokumentasi/2026-11-12/percobaan-39-evaluasi-t43/README_ID.md) |
| Grafik akurasi hasil reproduksi | [Grafik ID/EN dan manifest baru](dokumentasi/2026-11-12/grafik-akurasi-terverifikasi/README.md) · [Audit gambar historis](dokumentasi/2026-11-12/AUDIT_GRAFIK_AKURASI.md) |
| Grafik runtime per waktu | [Per model dan gabungan](dokumentasi/model/README.md) |
| Draf laporan Bab IV–V | [Folder draf dan arsip](laporan/draf-bab-iv-v/README.md) · [Draf terpadu terkini](laporan/draf-bab-iv-v/DRAF_TERPADU_T38_T42.md) |
| Tabel lengkap untuk penelitian | [Indeks tabel](analisis_performa/INDEKS.md) · [Indeks dokumentasi](dokumentasi/INDEKS.md) |
| Prompt untuk robot | [Grafik garis runtime](arsip/prompt/PROMPT_GRAFIK_RUNTIME_OP3_GARIS_KONTINU_2026-11-11.md) · [Evaluasi set frame baru](arsip/prompt/PROMPT_EVALUASI_SET_FRAME_BARU_OP3_2026-11-11.md) |
| Prompt audit dan penyusunan skripsi | [Audit celah](arsip/prompt/PROMPT_AUDIT_CELAH_SKRIPSI_KD_OP3_2026-11-09.md) · [Perbaikan Bab I–III dan draf lengkap](arsip/prompt/PROMPT_PERBAIKAN_BAB_1-3_DAN_LANJUTAN_SKRIPSI_KD_OP3_2026-11-09.md) · [Semua prompt](arsip/prompt/inventaris_tabel_dan_prompt.md) |

## Model yang dibandingkan

| Model | Peran | Checkpoint OP3 / sumber |
|---|---|---|
| **Teacher YOLO11n** | Model acuan dan sumber pengetahuan untuk distilasi | [Dokumentasi teacher](dokumentasi/model/teacher_yolo11n/README.md) |
| **KD Hybrid full** | Student dengan loss deteksi berlabel dan distilasi fitur, kotak, serta kelas | [Seed 1337](dokumentasi/model/kd_hybrid/README.md) |
| **Supervised** | Student berarsitektur sama yang dilatih menggunakan label tanpa distilasi | [Seed 1337](dokumentasi/model/supervised/README.md) |
| **KD Murni** | Student dengan objective *teacher-only* | [Seed 42](dokumentasi/model/kd_murni/README.md) |

Student YOLO11 skala t yang dipakai adalah **arsitektur kustom berisi 810.649 parameter**, bukan YOLO11n standar. Alias `op3_default` dalam [registry model](configs/model_registry.yaml) masih menunjuk KD Murni seed 42; kandidat Hybrid untuk OP3 ditentukan secara terpisah. Jangan mengubah alias tanpa keputusan baru.

## Alur sistem

```text
Kamera OP3 → topik gambar ROS 2 → model deteksi → kotak dan kelas objek
                                            ├── preview kamera
                                            └── catatan hasil dan runtime
```

Model berjalan pada komputer onboard robot. Deteksi menghasilkan keluaran visual dan data performa; gerakan robot diatur melalui prosedur robot yang terpisah. Petunjuk runtime dan konfigurasi tersedia di [OP3 PyTorch Runtime](docs/OP3_PYTORCH_RUNTIME.md).

## Ringkasan hasil

### 1. Akurasi pada dataset TEST

Dataset TEST berisi **592 gambar**. Angka student merupakan rata-rata tiga seed; teacher menggunakan satu checkpoint. Hasil ini berasal dari dataset TEST, **bukan** dari kamera OP3.

| Model | mAP50 | mAP50–95 | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|
| Teacher YOLO11n | 0,9642 | 0,7800 | 0,8915 | 0,9697 | 0,9290 |
| KD Hybrid full | 0,9583 | 0,7469 | 0,8519 | 0,9698 | 0,9071 |
| Supervised | 0,9601 | 0,7225 | 0,8609 | 0,9699 | 0,9121 |
| KD Murni | 0,9446 | 0,6630 | 0,7547 | 0,9631 | 0,8462 |

F1 pada tabel TEST dihitung dari precision dan recall makro. Sumber, standar deviasi, ambang dan hasil per seed tersedia pada [T05](analisis_performa/tabel/T05_akurasi_test_keseluruhan.md) dan [T30](analisis_performa/tabel/T30_kd_hybrid_test_berpasangan.md). TEST pernah digunakan pada tahap eksperimen sebelumnya.

### 2. Evaluasi frame kamera OP3 dan confusion matrix

[T38](analisis_performa/tabel/T38_akurasi_op3_empat_model_260.md) mengevaluasi empat checkpoint pada **260 frame yang sama**: 200 frame berobjek dan 60 frame tanpa target. Sebanyak 50 frame gawang parsial dianalisis terpisah. F1 T38 adalah **rata-rata F1 per kelas**, sehingga definisinya berbeda dari tabel TEST.

| Model OP3 | mAP50–95 | F1 makro per kelas | Frame tanpa target dengan deteksi salah |
|---|---:|---:|---:|
| Teacher | 0,5004 | 0,6829 | 2/60 |
| KD Hybrid seed 1337 | 0,4885 | 0,5121 | 21/60 |
| Supervised seed 1337 | 0,4414 | 0,6054 | 0/60 |
| KD Murni seed 42 | 0,4218 | 0,5008 | 0/60 |

[Confusion matrix per model dan gabungan](dokumentasi/model/README.md) memakai 400 kotak acuan, confidence > 0,25, NMS IoU 0,7 dan IoU pencocokan ≥ 0,5. Baris adalah label acuan dan kolom adalah prediksi; perhitungan mengutamakan pasangan sekelas sesuai T38, lalu mencatat pasangan salah kelas yang tersisa. Hasil dapat berbeda dari confusion matrix bawaan Ultralytics yang memakai aturan asosiasi lain.

Frame T38 berasal dari satu rangkaian pengambilan; label awal dibantu KD Murni sebelum ditinjau manusia. Evaluasi ini bersifat retrospektif dan mencakup frame dari sesi sebelumnya, termasuk sesi objek bergerak; jangan menganggap seluruh set T38 sebagai data khusus objek statis atau sebagai bukti generalisasi lintas adegan.

### 3. Runtime robot diam dan berjalan

Terdapat **24 run aktif**: empat model × dua kondisi × tiga ulangan. Angka berikut adalah rata-rata tiga run. Lihat [T36 per run](analisis_performa/tabel/T36_runtime_live_setara_per_run.md), [T37 ringkasan](analisis_performa/tabel/T37_runtime_live_setara_ringkasan.md), dan [audit runtime](dokumentasi/2026-11-03/percobaan-36-audit-runtime-24-run/README_ID.md).

| Model | Latensi diam (ms) | FPS diam | Latensi berjalan (ms) | FPS berjalan |
|---|---:|---:|---:|---:|
| Teacher | 96,24 | 9,88 | 95,85 | 9,87 |
| KD Hybrid | 64,70 | 13,60 | 71,47 | 12,54 |
| Supervised | 73,12 | 12,14 | 70,80 | 12,64 |
| KD Murni | 74,09 | 12,07 | 72,65 | 12,21 |

CPU dan RAM yang disajikan pada T36/T37 adalah penggunaan **proses detektor**; RSS bukan total RAM robot. Proses detektor memakai sekitar 1300% satu CPU logis pada keempat model, sehingga persentase CPU tidak membedakan efisiensi antarmodel. Tiga student berarsitektur identik; hari dan urutan run (blok 2–3 November) dapat memengaruhi selisih latensi, sehingga penyebabnya tidak dapat dipastikan. Grafik garis runtime per waktu sudah tersedia. FPS efektif tidak dihitung dengan membalik nilai latensi. Pengukuran digunakan sebagai analisis deskriptif dengan batas yang dijelaskan dalam audit.

### 4. Ablasi tambahan dan waktu training

[T42](analisis_performa/tabel/T42_ablasi_teacher_yolo11s_val.md) membandingkan dua teacher yang dilatih ulang dan enam student pada **VAL**. Teacher YOLO11n dan YOLO11s mencapai mAP50–95 0,7760 dan 0,7843, sedangkan student masing-masing 0,7482 ± 0,0003 dan 0,7473 ± 0,0003; teacher yang lebih besar tidak menaikkan student. Hasilnya tidak mengganti teacher utama atau checkpoint OP3. [Audit teacher di server](analisis_performa/lab_server/audit_teacher_t42_LTOW7Xw5.json) mencatat pemeriksaan yang dilakukan.

[T35](analisis_performa/tabel/T35_waktu_training_dan_pengujian.md) memisahkan durasi training, durasi satu sesi TEST multi-model, dan benchmark inferensi. Durasi sesi TEST bukan waktu per checkpoint; benchmark server L40 bukan FPS robot OP3.

## Contoh hasil kamera dan rekaman

![Contoh deteksi KD Hybrid: bola, gawang, dan robot](dokumentasi/2026-11-09/visualisasi-tambahan-empat-model/media/hybrid_berjalan_u3_sesudah.png)

*Contoh keluaran KD Hybrid pada frame setelah jendela pengukuran berjalan. Angka pada kotak adalah confidence model, bukan akurasi keseluruhan.*

| Media | Lokasi | Keterangan |
|---|---|---|
| Screenshot Teacher | [Buka](dokumentasi/2026-11-09/visualisasi-tambahan-empat-model/media/teacher_berjalan_u1_sesudah.png) | Frame setelah jendela run berjalan. |
| Screenshot KD Hybrid | [Buka](dokumentasi/2026-11-09/visualisasi-tambahan-empat-model/media/hybrid_berjalan_u3_sesudah.png) | Frame setelah jendela run berjalan. |
| Screenshot Supervised | [Buka](dokumentasi/2026-11-09/visualisasi-tambahan-empat-model/media/supervised_berjalan_u1_sesudah.png) | Frame setelah jendela run berjalan. |
| Screenshot KD Murni | [Buka](dokumentasi/2026-11-09/visualisasi-tambahan-empat-model/media/kd_murni_berjalan_u3_sesudah.png) | Frame setelah jendela run berjalan. |
| **Video deteksi Supervised, 10 detik** | [Putar atau unduh](dokumentasi/2026-11-09/visualisasi-tambahan-empat-model/media/supervised_deteksi_tracking_10detik.mp4) | Cuplikan keluaran gambar beranotasi dari sesi 22 Oktober; kondisi fisik robot `unknown`. |

Video tersebut sudah ditautkan dari [halaman model Supervised](dokumentasi/model/supervised/README.md). File video berada di folder `dokumentasi/2026-11-09/visualisasi-tambahan-empat-model/media/`, bukan disalin ke masing-masing folder model. Rekaman adalah keluaran topik gambar beranotasi, bukan rekaman layar desktop; objek dalam cuplikan relatif statis. Screenshot bukan bukti gerakan kontinu atau akurasi seluruh sesi. Sumber dan hash media ada di [manifest media](dokumentasi/2026-11-09/visualisasi-tambahan-empat-model/media/manifest_media.json).

## Arti istilah

- **mAP50 / mAP50–95:** ukuran kualitas deteksi yang mempertimbangkan ketepatan kelas dan lokasi kotak; lebih tinggi lebih baik.
- **Precision:** proporsi deteksi yang cocok dengan acuan. **Recall:** proporsi objek acuan yang berhasil ditemukan. **F1:** ringkasan precision dan recall; periksa cara agregasinya pada tiap tabel.
- **Latensi:** waktu pemrosesan dalam milidetik. **FPS:** jumlah frame per detik. CPU dan RSS pada laporan ini merujuk proses detektor.
- **Confusion matrix:** tabel label acuan dibanding prediksi. Diagonal adalah pasangan benar; baris latar memuat prediksi tanpa pasangan dan kolom terlewat memuat objek tanpa pasangan. Kesalahan kelas dihitung sebagai FP dan FN; sel latar–latar bukan *true negative*.

## Struktur folder dan file

```text
skripsi-knowlage-destilation/
├── README.md, PETA_KODE_PROGRAM.md  Gambaran repositori dan peta kode untuk sidang
├── laporan/
│   ├── draf-7-bab/            Salinan Markdown naskah terbaru (v85): Bab 1-7, halaman awal, referensi, lampiran
│   ├── alat/                  Skrip konversi naskah DOCX ke Markdown dan protokol audit naskah
│   ├── DRAF_PROPOSAL_BAB_I-III.md  Draf proposal
│   ├── draf-bab-iv-v/         Draf hasil terdahulu
│   └── arsip/                 Draf ringkas tujuh bab 23 November, kerangka, abstrak, draf tahap Pure KD
├── bukti_kebutuhan/           Bukti uji KF-01 sampai KF-05 dan KNF-01
├── jejak_waktu/               Kronologi training, evaluasi, dan run live
├── log_op3_pelengkap/         Log jendela 24 run, metadata capture, catatan training teacher
├── log_lab_server_pelengkap/  Log mentah server lab (T42, verifikasi teacher)
├── analisis_performa/
│   ├── tabel/                 Tabel hasil bernomor (T01 sampai T45) dan CSV
│   ├── grafik/                Grafik analisis tambahan
│   └── lab_server/            Analisis dan verifikasi di server lab
├── dokumentasi/
│   ├── model/                 Hasil dan grafik per model serta gabungan
│   ├── 2026-10-19 ... 11-29/  Dokumentasi percobaan dan log menurut tanggal
│   └── INDEKS.md              Daftar percobaan dan laporan
├── docs/                      Keputusan (DECISIONS.md), protokol, audit dataset, runtime OP3, tutorial
│   └── arsip/                 Catatan teknis yang sudah tidak dipakai
├── arsip/                     Berkas kerja asisten AI: prompt, memory, handoff, panduan agen
├── scripts/, ros2_packages/   Kode training, evaluasi, analisis, dan package robot
├── configs/, models/          Konfigurasi dan arsitektur student
├── artifacts/, runs/, data/   Manifest dan keluaran eksperimen; sebagian hanya lokal
├── environment/, requirements/, datasheet/  Lingkungan, dependency, dan metadata dataset
└── tests/                     Tes otomatis
```

Folder percobaan lama tetap pada lokasi semula supaya sumber dan tautannya tidak rusak. Pada 23 November 2026, dokumen lepas di akar repositori dipindah ke `docs/` dan `laporan/` dengan tautan yang diperbarui; daftar pemindahannya ada di [log 23 November](dokumentasi/2026-11-23/LOG_PROGRES_SKRIPSI.md#perapian-folder). GitHub berisi tabel dan media yang dikurasi; **sebagian** data mentah kamera, label, telemetry, log, checkpoint privat dan environment hanya tersedia pada mesin tempat eksperimen dilakukan. Periksa ketersediaannya sebelum mereproduksi hasil.

## Menjalankan analisis ulang

Confusion matrix dapat dibuat ulang secara offline **jika** manifest, gambar, label tinjauan, prediksi T38, dan environment OP3 tersedia pada mesin yang digunakan. Package baru menggunakan fungsi evaluasi bersama tanpa mengubah package lama dan tidak mengaktifkan kamera atau aktuator:

```bash
PYTHONPATH=ros2_packages/op3_camera_eval:ros2_packages/op3_multi_session_eval:ros2_packages/op3_confusion_matrix \
  .venv-op3-pytorch/bin/python -m op3_confusion_matrix --output /tmp/confusion_matrix_op3_baru
```

Folder tujuan harus belum ada. Penjelasan input dan metode ada di [README package confusion matrix](ros2_packages/op3_confusion_matrix/README.md). Pengaturan runtime robot dan environment training yang sebenarnya dapat berbeda antar-mesin; lihat [runtime OP3](docs/OP3_PYTORCH_RUNTIME.md) dan [provenance environment](environment/README.md).

## Batas interpretasi

- Hasil TEST, frame kamera OP3, runtime robot, dan ablasi T42 berasal dari konteks berbeda dan tidak boleh diperlakukan sebagai satu pengujian yang sama.
- Hasil OP3 bersifat deskriptif; beberapa kondisi fisik dan artefak sesi tidak terekam lengkap. T38 berasal dari satu rangkaian frame dan bukan pengujian independen lintas adegan.
- Asal checkpoint teacher utama terikat hash, tetapi kesamaan byte seluruh dataset training lama belum dapat dipastikan. Teacher baru pada T42 bukan teacher utama tersebut.
- Preview dan confidence memperlihatkan keluaran model; keduanya tidak menggantikan metrik dengan ground truth.

<details>
<summary>Arsip teknis Pure KD: catatan dan perintah historis</summary>

> Bagian ini dipertahankan untuk riwayat. Keterangan dan perintah di dalamnya menggambarkan tahap awal dan dapat berbeda dari status terbaru di atas. Periksa protokol terkini sebelum menjalankan perintah eksperimen.

## Catatan historis tahap Pure KD

Bagian berikut mempertahankan rincian eksperimen awal Pure KD, deployment alias lama, dan contoh perintah training. Status model utama serta instruksi sesi robot terbaru mengikuti bagian di atas. Contoh training adalah rujukan reproduksibilitas, bukan antrean yang perlu dijalankan ulang.

## Pure Teacher-Only Knowledge Distillation

This workspace evaluates a narrower YOLO11 student trained from the frozen
FP32 teacher using the Advance Vision research data and teacher checkpoint. The KD objective
uses teacher-only feature and detection-output distillation: there is no NNCF,
fake quantization, or supervised detection loss in the student update. TEST was
excluded from all student training and checkpoint selection; it was opened only
after the six student checkpoints had been locked by VAL. Training uses FP32.

## Observasi OP3 pada tahap awal Pure KD

The completed experiments below use Advance Vision data and establish the
current pure-KD checkpoints. The selected student `.pt` has been run on
ROBOTIS OP3 using PyTorch/Ultralytics on CPU. OpenVINO and QAT/INT8 are not
part of the current deployment plan. In the operator-verified servo-idle
session with a C920 camera and a reliable ROS 2 subscriber, the trial package
processed 1,501 frames and logged 4,454 detections across the three classes.
This is one runtime observation, not camera accuracy or evidence of walking
performance. Motion state is not inferred by the detector. The proposal and
planning drafts in this repo describe the completed Advance Vision study and
need revision before serving as the final OP3 thesis proposal.

The native PyTorch/Ultralytics ROS 2 camera node for the KD student is
[`scripts/op3_pytorch_detector.py`](scripts/op3_pytorch_detector.py). It reads
an operator-selected image topic and publishes detections without controlling
the robot. Runtime setup, parameters, and logging are documented in
[`OP3_PYTORCH_RUNTIME.md`](docs/OP3_PYTORCH_RUNTIME.md). A CPU camera-inference
session and its performance charts are documented in
[`dokumentasi/README.md`](dokumentasi/README.md), including one annotated
camera frame and its detection metadata.
The node supports BoT-SORT IDs within a run and per-detection CSV logging.
Three earlier camera logs predate this tracking change and contain no track IDs.
A later trial through `ros2_packages/op3_idle_trial/` recorded all three classes
and stable IDs for relatively stationary objects in one servo-idle session.
Tracking moving objects and walking performance remain unmeasured, and the
existing frame counts are not camera accuracy evidence.
An offline smoke run on one VAL image for each class detected `ball`,
`gawang`, and `robot`; repeated frames kept a BoT-SORT ID after confirmation.
This checks the model/tracker software path only. It does not verify camera
capture or tracking while the OP3 is moving. The runtime pins `lap==0.5.12`
and exits at startup if that tracker dependency is missing.
Recorded offline smoke details are in
[`artifacts/op3_tracking_offline_smoke_20261019.json`](artifacts/op3_tracking_offline_smoke_20261019.json).
Per-run reports grouped by date and trial are indexed in
[`dokumentasi/INDEKS.md`](dokumentasi/INDEKS.md).

## Hasil tahap awal Pure KD

The six paired student runs, locked TEST evaluation, NVIDIA L40 inference
benchmark, and analysis are complete. The working hypothesis that pure KD
would beat the supervised student on TEST mAP50–95 was not supported: the means
are 0.6630 ± 0.0108 for pure KD and 0.7225 ± 0.0035 for supervised, across
three seeds. Pure KD reduced checkpoint parameters by 68.71%, checkpoint size
by 65.20%, and GFLOPs by 62.64% versus the teacher. Mean median latency was
25.01 ms for KD versus 25.72 ms for the teacher on the historical NVIDIA L40 benchmark.

Use [`DRAF_BAB_IV-V_HASIL_DAN_PEMBAHASAN.md`](laporan/arsip/DRAF_BAB_IV-V_HASIL_DAN_PEMBAHASAN.md)
for the current Indonesian results/discussion draft and
[`artifacts/thesis_analysis_final_corrected/`](artifacts/thesis_analysis_final_corrected/)
for the hash-registered tables. The corrected tables use checkpoint parameter
counts before Conv-BN fusion. The earlier analysis directory is retained as an
audit trail and should not be used for final parameter counts.
For thesis tables, start at the
[`analisis_performa` index](analisis_performa/INDEKS.md). The
[`lab/server T01–T14 index`](analisis_performa/lab_server/README.md) records
the current table status, source files, and remaining measurements; the
[`prompt inventory`](arsip/prompt/inventaris_tabel_dan_prompt.md) links the lab and
robot workflows. The [20 October repository audit](docs/AUDIT_REPO_DAN_LANGKAH_LAB_SERVER_2026-10-20.md)
summarizes current evidence and the next lab/server steps.
The [seven-checkpoint VAL diagnosis](analisis_performa/lab_server/DIAGNOSIS_VAL_2026-10-20.md)
records error categories, confidence sweeps, and the current KD improvement recommendation.
[The 20 October model and server-table status](docs/STATUS_MODEL_DAN_TABEL_SERVER_2026-10-20.md)
records the pre-pilot checkpoint count and open table work. The completed
[`pure_weighted` pilot](docs/PILOT_PURE_WEIGHTED_2026-10-20.md) and
[`T04` ablation](analisis_performa/tabel/T04_ablasi_kd_val.md) contain the newer
VAL result and decision.

## Teacher, student, and data

- Teacher: `rafli/advance_vision/artifacts/checkpoints/fp32/best.pt`.
- Student: `models/yolo11_tiny_kd.yaml`, with the YOLO11n layer topology and
  half the nano model's channel width. It starts from random initialization.
- Distillation: score-weighted feature L2 over P3/P4/P5 plus Smooth L1 box-logit
  and soft-target class-logit losses from the teacher. The teacher is frozen;
  the trainer's ground-truth detection loss is omitted, so labels do not update
  the student. This also trains the student's Detect head.
- Dataset: the existing `advance_vision_human` TRAIN and VAL image folders.
  The KD data YAML deliberately has no TEST entry.

The final student has 810,649 parameters versus 2,590,425 for the teacher.
Checkpoint size, GFLOPs, and host latency are recorded in the corrected analysis
tables and benchmark manifest. The student starts from random initialization;
the final TEST result is lower than the separate supervised control. Any future
changes must be selected on VAL and evaluated on a new locked test protocol.

## Checkpoint deployment historis dan alias default

`models/weights/kd_student_best.pt` is the selected seed-42 pure-KD checkpoint,
copied from `runs/kd/yolo11_tiny_pure_kd_v4_locked_seed42/weights/best.pt`.
Seed 42 had the highest VAL mAP50–95 among the three final KD seeds. This
checkpoint has run through a C920 ROS image topic on the OP3 host. An
[exploratory OP3 camera evaluation](analisis_performa/tabel/T27_akurasi_frame_kamera_op3.md)
now reports detection metrics on 260 human-reviewed frames, with 50 partial-goal
frames kept separate. The frames come from one day and environment, so the
final camera evaluation is still open. Live logs show observed track IDs but
do not measure tracking accuracy against temporal ground truth. For another
camera session, use the [OP3 frame and labeling prompt](arsip/prompt/PROMPT_KUMPUL_FRAME_DAN_LABEL_OP3.md).
The [OP3 camera dataset folder](data/op3_camera_eval/README.md) documents raw frames, automatic draft labels, and human-reviewed labels.
To monitor detections while capturing frames, follow the [combined OP3 camera prompt](arsip/prompt/PROMPT_MONITOR_DAN_REKAM_KAMERA_OP3_BERSAMAAN.md).

## Run

Use the Python 3.11 environment already installed in `rafli/advance_vision`:

```bash
env -u PYTHONPATH /mnt/nas-hpg9/rafli5131/rafli/advance_vision/.venv/bin/python scripts/train_kd.py
```

Edit `configs/kd.yaml` to change epochs, batch size, GPU device, or the
distillation weight. Training refuses to overwrite an existing run directory.
The initial checkpoint at `runs/kd/yolo11_tiny_pure_kd_v4/` is an exploratory
pilot: it finished before the current dataset fingerprint was captured, so the
locked TEST evaluator will reject it. The final seed-42 run uses a fresh output
directory and binds the fingerprint from the start:

```bash
env -u PYTHONPATH /mnt/nas-hpg9/rafli5131/rafli/advance_vision/.venv/bin/python scripts/train_kd.py \
  --seed 42 --run-name yolo11_tiny_pure_kd_v4_locked_seed42
```

Checkpoints, `results.csv`, and the provenance manifest are written under
`runs/kd/yolo11_tiny_pure_kd_v4_locked_seed42/` for that final seed.

## Thesis control model

For a separate supervised control using the same student architecture and
training schedule, use `configs/supervised_baseline.yaml` with
`scripts/train_supervised_baseline.py`. This run trains from the labels in
TRAIN; its loss is not combined with the pure-KD objective. VAL selects its
checkpoint, and the TEST split is not included in the training YAML. Pass
`--seed 1337` or another seed to create a distinct run directory for repeated
experiments.

## Reproduce the paired final experiment

The final run is complete. For a fresh reproduction, train supervised seed 42 first with the run name
expected by the queue. Then launch the serial queue once; it runs KD seed 42,
the remaining supervised/KD pairs for seeds 1337 and 2025, and validates each
manifest without opening TEST. Launch the final pipeline once after the queue;
it waits for queue completion, checks all six student checkpoints, evaluates
the locked TEST set once, benchmarks inference, and builds the analysis tables.
Do not launch individual jobs alongside the queue. The queue/pipeline `--resume`
flags are only for states explicitly marked failed or interrupted, after
inspecting existing artifacts.

```bash
env -u PYTHONPATH /mnt/nas-hpg9/rafli5131/rafli/advance_vision/.venv/bin/python scripts/train_supervised_baseline.py \
  --seed 42 --run-name yolo11_tiny_supervised_seed42_retry1
env -u PYTHONPATH /mnt/nas-hpg9/rafli5131/rafli/advance_vision/.venv/bin/python scripts/run_student_training_queue.py
env -u PYTHONPATH /mnt/nas-hpg9/rafli5131/rafli/advance_vision/.venv/bin/python scripts/run_locked_final_pipeline.py
```

The source split inventory, label counts, provenance gaps, and possible
cross-split scene overlap are summarized in
[`AUDIT_DATASET_SKRIPSI.md`](docs/AUDIT_DATASET_SKRIPSI.md). Exact image/label SHA-256
records are in
[`artifacts/advance_vision_dataset_fingerprint.json`](artifacts/advance_vision_dataset_fingerprint.json).
The thesis scope and work stages are in
[`PLANNING_SKRIPSI.md`](laporan/arsip/PLANNING_SKRIPSI.md); the frozen seed, loss, metric,
checkpoint-selection, and TEST gates are in
[`PROTOKOL_EKSPERIMEN_SKRIPSI.md`](docs/PROTOKOL_EKSPERIMEN_SKRIPSI.md).
The Indonesian and English abstract drafts using the locked final results are
in [`DRAF_ABSTRAK_SKRIPSI.md`](laporan/arsip/DRAF_ABSTRAK_SKRIPSI.md).
The initial proposal draft for Chapters I–III is in
[`DRAF_PROPOSAL_BAB_I-III.md`](laporan/DRAF_PROPOSAL_BAB_I-III.md), and the chapter map
is in [`KERANGKA_BAB_SKRIPSI.md`](laporan/arsip/KERANGKA_BAB_SKRIPSI.md).
Dataset metadata copies and their source hashes are in [`datasheet/`](datasheet/README.md), and the initial academic bibliography is in [`REFERENSI_SKRIPSI.bib`](REFERENSI_SKRIPSI.bib).
The bounded literature audit distinguishing direct teacher-only objectives from
hybrid and pseudo-label objectives is in
[`TINJAUAN_PUSTAKA_KD_DETEKSI.md`](docs/TINJAUAN_PUSTAKA_KD_DETEKSI.md); it is not a
systematic review and does not support a “first pure KD” novelty claim.
To compare checkpoint inference speed using the same in-memory VAL image, use
`scripts/benchmark_inference.py`; its report labels the result as a server
diagnostic, not as a robot deployment benchmark.

For a fresh experiment, after every student checkpoint is complete and selected using VAL, run
`scripts/evaluate_locked_test.py` with all six best student checkpoints. It
also evaluates the teacher after verifying its source training artifact,
validation-best checkpoint hash, and historical final-TEST evidence. This
records that the teacher was evaluated on TEST previously; the student
checkpoints remain selected using VAL only. The evaluator verifies the TEST
file hashes against the dataset fingerprint, writes its label cache inside a
new output directory, and refuses to reuse an existing evaluation directory.
Do not use its TEST metrics to make further model or hyperparameter changes.
After the locked TEST manifest and speed benchmark exist, create per-model and
mean/standard-deviation tables, per-class deltas against the teacher, and
paired KD-versus-supervised differences with `scripts/build_thesis_analysis.py`;
it checks their fingerprints, records SHA-256 for every generated table/report,
and requires the teacher plus every paired seed.

The supervised seed-42 baseline is complete and its dataset provenance was
linked after training by re-hashing the full snapshot and checking the training
YAML and pre-run timestamp. Its manifest still lacks run-time hashes for the
YAML/config and structured runtime metadata; this legacy limitation is recorded
in the run manifest and results draft.

Environment provenance (the source lock snapshot and clean runtime package
freeze) is documented in [`environment/README.md`](environment/README.md).

</details>
