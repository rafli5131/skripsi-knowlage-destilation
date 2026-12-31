# Indeks dokumentasi percobaan OP3

> **31 Desember 2026:** [Runtime tambahan enam checkpoint: data, tabel, grafik dan audit](2026-12-31/percobaan-46-pengganti-idle-supervised-seed42/README.md).

> **26 Desember 2026:** Repositori dirapikan untuk sidang. Berkas kerja asisten AI (prompt, memory, handoff, panduan agen) dipindah ke [`arsip/`](../arsip/README.md); letak Kode Program naskah dipetakan di [`PETA_KODE_PROGRAM.md`](../PETA_KODE_PROGRAM.md); paragraf status per versi dari README utama dipindah ke [riwayat status README](RIWAYAT_STATUS_README.md). Kode, data, dan folder percobaan tidak dipindah.
>
> **17 Desember 2026:** Naskah v83 sampai v85: kata "Diadaptasi" dihapus dari keterangan sumber Gambar 2.2 sampai 2.4 (v83); sembilan diagram digambar ulang hitam putih, sumbernya di [`laporan/diagram-v84/`](../laporan/diagram-v84/README.md) (v84); titik potong tabel kode program, ukuran huruf Daftar Istilah, dan keterangan tabel dirapikan (v85, 145 halaman). Salinan Markdown naskah di [`laporan/draf-7-bab/`](../laporan/draf-7-bab/README.md) kini mengikuti v85.
>
> **16 Desember 2026:** Naskah v82: v82: semua saran wajib AUDIT_v81 dikerjakan: kalimat penjelas skor one2many/one2one pada Kode Program 5.3 (diverifikasi pada Ultralytics 8.4.130), istilah thread pada Gambar 5.13, definisi varian KD murni berbobot lokasi teacher, rentang latensi dan kenaikan F1 dikoreksi, "KD hibrida penuh" menjadi "KD hibrida" sesudah Subbab 1.5 termasuk grafik Bab 6 (scripts/build_grafik_naskah_v82.py), 20 singkatan baru di Daftar Istilah, penjelasan RSS dan Conv-BN fusion, bias label Set Kamera 1, kalimat Lampiran F.2, ruang kosong tengah bab paling besar 19%, dan 15 tabel atau kode bersambung dipotong tepat di batas halaman; v81: garis tabel bersambung dirapikan.
>
> **16 Desember 2026:** Naskah v80: pembuka Subbab 1.1 bersitasi ke Rossi, et al. (2024, Autonomous Robots 48, 8).
>
> **16 Desember 2026:** Naskah v79: audit ulang v78 diterapkan; klaim diberi bukti (dasar 8 FPS dari Lau dan Pottier, 2026, p. 12; register dynamixel_power; pengali ukuran batch dari kode loss Ultralytics), 17 informasi berulang diganti rujukan atau elaborasi, rata-rata dua cabang head dihapus (YOLO11 tanpa end2end hanya satu cabang), AP Ultralytics (101 titik, trapesium), isi aturan seleksi di G.2, penyebab gawang supervised terlewat saat diam (confidence, bukan ketiadaan kotak), satu pasangan seed OP3 sebagai ancaman validitas, sembilan istilah dan satu referensi baru (Ultralytics, n.d.i), tabel bersambung dipotong ulang (11 judul lanjutan).
>
> **16 Desember 2026:** Protokol audit naskah dibakukan di [`laporan/alat/PROTOKOL_AUDIT_LAPORAN.md`](../laporan/alat/PROTOKOL_AUDIT_LAPORAN.md): daftar periksa Panduan Skripsi FILKOM v3.0, audit kata per kata, kalimat per kalimat, teori, tiga sudut pandang ditambah reviewer jurnal, dan daftar berkas progres.
>
> **16 Desember 2026:** Naskah v78: dasar pustaka untuk laju belajar AdamW (Kingma dan Ba, 2015; Loshchilov dan Hutter, 2019) dan patience (Prechelt, 1998), satu kalimat Prakata, Tabel 3.9 dipecah dengan lanjutan, ruang kosong di tengah Bab 3 dihilangkan.
>
> **16 Desember 2026:** Naskah v77: rancangan pengujian Bab 3 disusun per rumusan masalah dengan tabel rancangan kosong; peran setiap persamaan, asal hiperparameter dan parameter node, serta pernyataan tanpa grid search; uraian backbone, neck, head beserta gambar dan tabel parameter; saran YOLO26; panah bersiku pada diagram alir node.
>
> **15 Desember 2026:** Naskah v76: Subbab 6.6 menjelaskan mengapa teacher lemah pada Set Kamera 2 (hanya gawang parsial, bergantung pada bentuk masukan; KD murni ikut lemah, KD hibrida tidak), Gambar 6.29 diperbesar; v72 sampai v75 hanya mengubah Prakata.
>
> **15 Desember 2026:** Naskah v71: perbaikan hasil audit (F1 di abstrak tidak lagi disebut setara pada TEST, kesimpulan 3 dan 4 menyebut angka setiap model, tujuh singkatan baru di Daftar Istilah, kalimat dan sitasi dirapikan).
>
> **15 Desember 2026:** Naskah v70: diagram bersudut siku (Gambar 2.4, 5.1, 5.8, 5.10), teks SHA-256 di Gambar 3.1, 5.11, 5.12 dihapus, Gambar 5.9 berwarna, garis kisi grafik ditipiskan (scripts/build_grafik_naskah_v70.py, #a0a0a0 0,6 pt), halaman berisi tiga baris di akhir Bab 2 dihilangkan. Grafik: `dokumentasi/2026-12-15/grafik-naskah-v70/`.
>
> **15 Desember 2026:** Naskah v69: subbab baru 2.2.4 PyTorch dan Ultralytics, Gambar 2.4 kerangka umum KD, penanda distilasi berbasis fitur/respons di 5.1.2.2, paragraf posisi teacher pada Set Kamera 2 di 6.6, penyebutan SHA-256/hash dihapus, referensi baru Ultralytics n.d.f.
>
> **15 Desember 2026:** Naskah v68: Subbab 1.6 memakai format judul bab tebal lalu paragraf "Bab ini ...", dan ABSTRACT beserta baris Keywords kembali bercetak tegak.
>
> **15 Desember 2026:** Naskah v67: butir (8) keterangan Gambar 5.5 (tombol daya PC di bagian perut robot) kini bersitasi ke referensi baru ROBOTIS n.d.e (e-Manual OP3 Quick Start).
>
> **15 Desember 2026:** Naskah v66: kunci sitasi e-Manual OP3 pada keterangan Gambar 5.5 dibetulkan dari (ROBOTIS, n.d.) menjadi (ROBOTIS, n.d.a).
>
> **15 Desember 2026:** Naskah v65: Gambar 5.5 diberi legenda bernomor pada setiap konektor yang ditandai dosen (kabel daya baterai, kabel RS-485 ke servo, U2D2 dan kabel RS-485 ke papan ekstensi port, kabel IDC ke tombol Mode/Start/User/Reset, kabel tombol daya PC) dan IDC masuk Daftar Istilah (D49).
>
> **15 Desember 2026:** Naskah v64: baris sumber Gambar 4.11 dihapus; titik dua dan penjelasan keterangan persamaan didekatkan ke variabelnya; potongan Kode Program 5.3 dan 5.5 yang berhenti di bawah halaman kini tertutup garis bawah; legenda Gambar 6.3 di luar area grafik dan gambar disisipkan 600 dpi tanpa diperkecil; audit menyeluruh dan tiga sudut pandang memperbaiki istilah, rumusan Smooth L1, urutan recall acuan pada keterangan AP, format referensi Bestmann, dan pernyataan pemotongan baris kode (D48). Grafik: [`2026-12-15/grafik-naskah-v64/`](2026-12-15/grafik-naskah-v64/).
>
> **15 Desember 2026:** Naskah v63: latar belakang disusun ulang berpola piramida terbalik (robot humanoid, deteksi objek, keterbatasan komputasi OP3, KD, celah penelitian, penelitian ini); empat istilah yang tidak dipakai di badan naskah dibuang dari Daftar Istilah dan ukuran huruf baris ReID diseragamkan; Tabel 2.2, 2.3, 4.10, dan A.2 yang terpotong halaman diberi keterangan "(lanjutan)"; baris kode yang melebihi lebar kolom dipotong rapi sebagai Python yang sah; kalimat pengantar daftar dan butir keterangan persamaan tidak lagi terpisah halaman (D47).
>
> **15 Desember 2026:** Naskah v62: isi ABSTRACT (bahasa Inggris) dicetak miring seluruhnya.
>
> **14 Desember 2026:** Naskah v61: masukan penulis atas v60. Diagram alir (Gambar 3.1, 5.11, 5.12) hitam putih dengan simbol baku; Gambar 3.1 memakai acuan subbab terbaru dan Lampiran G; Gambar 5.1 digambar ulang tanpa tumpang tindih; Gambar 2.2, 5.8, dan 5.9 dirapikan; box plot, dot plot, dan grafik runtime memakai garis batas antarkategori setegas garis kisi nilai; keterangan tabel rata tengah; Lampiran G kini tercantum di Daftar Isi dan Daftar Lampiran; tata letak tanpa ruang kosong di tengah bab. Grafik: [`2026-12-14/grafik-naskah-v61/`](2026-12-14/grafik-naskah-v61/).
>
> **14 Desember 2026:** Naskah v60: 49 butir revisi dosen pembimbing atas v44 diterapkan pada v58 (D45). Abstrak dibuka lebih umum dan ditutup dengan saran; latar belakang ditulis ulang (alasan YOLO, fokus KD, kebaruan tiga butir, hipotesis); rumusan masalah menyebut tiga model; KRSBI-H diganti RoboCup Humanoid League; persamaan P, R, F1, AP, mAP, FPS pindah ke Subbab 3.3.5; BoT-SORT diberi gambar; pengujian tambahan (6.6) pindah ke Lampiran G; foto perangkat keras, diagram blok, diagram alir, dan tata letak uji dibuat ulang; dimensi robot hasil ukur penulis; grafik Bab 6 dengan garis kisi lebih tebal dan warna berbeda; sel kelas Tabel 6.11 digabung; tabel dan kode panjang memakai "(lanjutan)". Grafik: [`2026-12-14/grafik-naskah-v60/`](2026-12-14/grafik-naskah-v60/).
>
> **14 Desember 2026:** Naskah v58: tanggal Pernyataan Orisinalitas dan Prakata diisi 14 Desember 2026; versi cetak kini dibangun tersendiri (`CETAK=1 python3 bangun.py`, tanpa gambar tanda tangan).
>
> **14 Desember 2026:** Naskah v57: tanda tangan penulis (gambar) dipasang di Pernyataan Orisinalitas versi digital; versi cetak tanpa gambar karena Panduan Subbab 3.3.4 mewajibkan tanda tangan asli di atas materai.
>
> **13 Desember 2026:** Naskah v56: butir 13 Prakata (pasangan penulis kelak) dihapus atas permintaan penulis; hanya halaman v yang berubah.
>
> **13 Desember 2026:** Naskah v55: hasil audit menyeluruh v54 (ingkaran ganda F1 di 6.3.3, susunan "karena itu" dan klaim KD di 6.8, singkatan GFLOPs, CSV, MOTA, IDF1 dijabarkan, kalimat box plot dipecah, RAM diberi keterangan RSS) dan Prakata diisi 13 butir dari penulis; versi cetak kini sama dengan naskah utama karena Prakata sudah lengkap.
>
> **10 Desember 2026:** Naskah v54: pembanding pustaka untuk temperatur 2 di Subbab 3.3.4 (nilai terbaik berbeda antarpenelitian: Chen 2017 = 1, Sharma 2026 = 4, Sabaghian 2025 = 6; temperatur 2 memberi mAP50 tertinggi pada Arik dan Ağgül 2026 dan Saltık 2025), ditulis sebagai pembanding, bukan asal nilai.
>
> **8 Desember 2026:** Naskah v53: dasar penetapan bobot KD dan temperatur. Subbab 3.3.4 menyatakan bobot fitur, kotak, dan kelas 1 serta temperatur 2 ditetapkan sebelum pelatihan dan dipakai sama pada KD murni dan KD hibrida penuh tanpa penyetelan ulang; Subbab 5.1 merujuk ke 3.3.4; Subbab 6.6.3 melaporkan kepekaan temperatur kelas 1 dan 4 serta bobot kotak dan kelas 0,5 dan 2,0 dari T40 (0,0010 sampai 0,0031 lebih rendah, satu seed).
>
> **8 Desember 2026:** Naskah v52: format disesuaikan dengan Panduan Skripsi FILKOM v3.0. Nomor 13 persamaan dipindah ke batas kanan; Tabel 4.10 dan Kode Program 5.5 dibuat utuh satu halaman, potongan Kode Program 5.3 diberi identitas "(lanjutan)"; Lampiran E dirujuk dari Subbab 5.2.2 dan Tabel F.1, Tabel F.2, Gambar F.1 disebut dari Bab 6; keterangan gambar Bab 6 diringkas dengan catatan cara membaca grafik dipindah ke teks; ROS 2 dan FPS dijabarkan di abstrak; nomor halaman Romawi dan Arab disamakan tingginya.
>
> **8 Desember 2026:** Naskah v51: hasil audit sudut pandang penguji. Kamera OP3 dievaluasi lewat dua jalur dan temuan hanya dinyatakan bila arahnya sama di keduanya; KD hibrida tetap lebih tinggi daripada *supervised* pada kedua set kamera dengan label penulis, tetapi belum dapat digeneralisasi (abstrak, 6.2.4, 6.8, Kesimpulan 1 diselaraskan). Penyebab beban CPU dirumuskan sesuai bukti *replay*; baris `dis` Kode Program 5.2 dijelaskan; riwayat *teacher* utama disebut di 3.2.2 dan diperiksa dengan *teacher* T42 yang dilatih ulang (+0,0225 sampai +0,0299 atas *supervised* di VAL); satuan Bab 2, Tabel 2.1, Tabel 6.10, daftar istilah, parafrasa tiga kalimat Pedoman KRI; Gambar 3.1 dan 5.10 dirapikan; Kode Program 5.4 tidak terpotong.
>
> **8 Desember 2026:** Naskah v50: Tabel 5.2 baru (kolom `results.csv` yang dicatat Ultralytics selama pelatihan, beserta aturan `best.pt` = *fitness* mAP50-95 VAL) dan Tabel 6.3 baru (*epoch* terbaik dan metrik VAL sembilan *run*: 3 metode x 3 *seed*), sehingga Tabel 5.2 lama menjadi 5.3 dan Tabel 6.3 sampai 6.21 lama bergeser menjadi 6.4 sampai 6.22; istilah *fitness* dan *patience*; rujukan Ultralytics (n.d.e).
>
> **7 Desember 2026:** Naskah v49: perbaikan hasil pembacaan ulang kata per kata seluruh naskah v48: miring pada Abstract, kalimat Bab 6 tentang keterangan sumber yang tidak lagi benar dihapus, rujukan Subbab 6.7 ke 6.8, keterangan baterai Gambar 5.6, rujukan Persamaan pada Kode Program 5.2, tab baris Keterangan persamaan, dan perapian bahasa.
>
> **7 Desember 2026:** Naskah v48: atas permintaan penulis, baris sumber Gambar 4.1 dan 4.4 yang merujuk skripsi kakak tingkat (Brilliant, 2024) dihapus karena foto dan diagramnya berasal dari penulis dan dokumentasi laboratorium; sitasi Brilliant (2024) di teks tetap (D38).
>
> **7 Desember 2026:** Naskah v47: perbaikan hasil audit menyeluruh v46 (D37): abstrak menyebut "sekitar sepertiga" *frame* tanpa objek, kesimpulan butir 1 dan 2 diperjelas, pembuka paragraf kedua Subbab 6.2.4 tidak lagi berulang, sistematika Bab 5 menyebut rumusan *loss* KD, dan empat istilah ditambahkan ke daftar istilah (C2PSA, *confidence floor*, *confidence sweep*, SPPF). **Titik bimbingan:** naskah yang diserahkan ke dosen pembimbing adalah **v44** (2 Desember 2026, 134 halaman). v45 dan sesudahnya adalah revisi mandiri penulis yang belum ditinjau dosen pembimbing (D37).
>
> **7 Desember 2026:** Naskah v46: saran penguji diterapkan (D36): rincian Bab 1 diringkas dan satu batasan masalah dihapus; rumusan tiga suku distilasi dipindah dari Subbab 2.2.5 ke Subbab 5.1.2.2 sebagai Persamaan 5.1 sampai 5.6 dan Gambar 5.10 dibuat ulang; panduan membaca grafik Bab 6 disatukan; perbandingan jalur evaluasi TEST dan kepekaan label dipindah ke Lampiran F baru; analisis dibuka dengan jawaban langsung; keterbatasan dihimpun di Subbab 6.8; kesimpulan dipadatkan.
>
> **7 Desember 2026:** Naskah v45: Abstract berbahasa Inggris dicetak miring; Lampiran E Kode Program berisi pemanggilan pelatihan KD (29 baris) dan pencatatan data runtime per frame (26 baris), disalin apa adanya dari scripts/train_kd.py dan scripts/op3_pytorch_detector.py (D35).

> **2 Desember 2026:** Naskah v44: Baris "Sumber" untuk karya penulis sendiri (hasil pengujian dan tangkapan layar Humanoid-Atom) dihapus, perujukan sekunder memakai "disitasi dalam", judul halaman PENGESAHAN, kendali widow/orphan, ukuran huruf tabel diseragamkan, dan sistematika Bab 2 serta Bab 6 disesuaikan (D34).

> **2 Desember 2026:** Naskah v43: Gambar 2.2 dan Tabel 2.3 lapangan KRSBI Humanoid (Pedoman KRI 2024), Subbab 2.2.2 KRSBIH; Gambar 4.2 dan Tabel 4.7 panel belakang Intel NUC12WSHi5 (TPS NUC12WS); Subbab 4.5.1.3 U2D2 dengan Gambar 4.3 dan Tabel 4.8; tabel servo XM430-W350-R diperluas; dua referensi baru dan lima istilah baru (D33).

> **2 Desember 2026:** Naskah v42: sumber gambar dokumentasi penulis dan Brilliant (2024) dihapus, gambar Roboflow dan skema pengendali utama serta sub-controller ditambahkan (D32).
>
> **2 Desember 2026:** Naskah v41: Subbab 6.7 perbandingan teacher dan KD hibrida · [grafik dan tabel ringkasan](2026-12-02/grafik-naskah-v41/README_ID.md) (D31).
>
> **2 Desember 2026:** Naskah v40: Lampiran E dan kode T-nn dihapus dari naskah, tanpa "(lanjutan)", saran QAT (D30 di [`DECISIONS.md`](../docs/DECISIONS.md)). Jejak angka tetap di [`jejak-angka-naskah`](2026-12-01/jejak-angka-naskah/RINGKASAN.md).
>
> **2 Desember 2026:** Naskah v39 (siap cetak) · [grafik naskah v39](2026-12-02/grafik-naskah-v39/README_ID.md) (label "KD hibrida penuh", CPU dan RSS dipisah, 30 gambar Bab 6).
>
> **2 Desember 2026:** Naskah v38 · [grafik naskah v38](2026-12-02/grafik-naskah-v38/README_ID.md) (600 dpi, sumbu diperbesar, *box plot* dan *dot plot* satu grafik per gambar, 29 gambar Bab 6) · perluasan D29 di [`DECISIONS.md`](../docs/DECISIONS.md).
>
> **1 Desember 2026:** Naskah v37 · [grafik naskah v37](2026-12-01/grafik-naskah-v37/README_ID.md) (box plot satu metrik per gambar, CPU skala 0 sampai 100% kapasitas 16 CPU logis) · [pemeriksaan ulang angka naskah](2026-12-01/jejak-angka-naskah/RINGKASAN.md) (634 sel, 31 angka turunan, semuanya cocok) · keputusan D29 di [`DECISIONS.md`](../docs/DECISIONS.md) · [grafik deck 30 November](2026-11-30/grafik-slide-progres/README_ID.md).

> **29 November 2026:** [Grafik deck progres Canva](2026-11-29/grafik-slide-progres/README_ID.md) (kurva VAL per epoch satu metrik per gambar, sapuan confidence empat model, confusion matrix Set Kamera 1 satu baris) · generator [`build_grafik_slide_progres_20261129.py`](../scripts/build_grafik_slide_progres_20261129.py). Hanya membaca tabel yang sudah ada. [Log progres](2026-11-29/LOG_PROGRES_SKRIPSI.md).

> **27 November 2026:** keputusan D28 di [`DECISIONS.md`](../docs/DECISIONS.md): *predict path* menjadi acuan utama akurasi citra kamera OP3, *validator path* sebagai pembanding. Naskah v36 selesai pada hari yang sama.

> **26 November 2026:** [Log progres](2026-11-26/LOG_PROGRES_SKRIPSI.md) · video dokumentasi tambahan KD Murni [diam](2026-11-26/video-kd-murni-servo-nyala-diam-DEtVov/README.md) dan [berjalan](2026-11-26/video-kd-murni-berjalan-ulang-UsAdhG/README.md), serta Teacher [diam](2026-11-26/video-teacher-servo-nyala-diam-mVFgzU/README.md) dan [berjalan](2026-11-26/video-teacher-berjalan-rI3JhV/README.md). Sesi video bukan benchmark.

> **25 November 2026:** [Log progres](2026-11-25/LOG_PROGRES_SKRIPSI.md) · [naskah skripsi v78 dalam Markdown](../laporan/draf-7-bab/README.md) (Bab 1-7, halaman awal, daftar referensi, lampiran) · keputusan D25 sampai D27 di [`DECISIONS.md`](../docs/DECISIONS.md). Video dokumentasi tambahan: [KD Hybrid diam](2026-11-25/percobaan-rekam-langsung-hybrid-diam-7XI3a1/README.md), [KD Hybrid gait](2026-11-25/video-hybrid-berjalan-siap-CzQtsf/README.md), [Supervised diam](2026-11-25/video-supervised-diam-5EaLDf/README.md), [Supervised gait](2026-11-25/video-supervised-berjalan-J3VBar/README.md), [percobaan screen record SSH-X](2026-11-25/percobaan-rekam-preview-kd-hybrid-diam-3eJGGJ/README.md), [persiapan terhenti](2026-11-25/persiapan-jalan-hybrid-terhenti-8MJIk8/README.md), dan [gait untuk rekaman manual](2026-11-25/gait-rekam-manual-fnkbDy/README.md). Sesi video bukan benchmark.

> **23 November 2026:** [Log progres](2026-11-23/LOG_PROGRES_SKRIPSI.md) · [log pelengkap OP3](../log_op3_pelengkap/README.md) (log jendela 15 run, metadata capture T38/T43, catatan training teacher) · [laporan sesi](../log_op3_pelengkap/LAPORAN_SESI.md) · [laporan uji laptop Ubuntu](2026-11-23/LAPORAN_UJI_LAPTOP_UBUNTU.md) (40 tes lulus dengan `env -u PYTHONPATH`).

> **21 November 2026:** [Log progres](2026-11-21/LOG_PROGRES_SKRIPSI.md) · [bukti uji KF/KNF](../bukti_kebutuhan/README.md) · [audit hash manifest](../analisis_performa/AUDIT_HASH_MANIFEST_20261121.md) · [jejak waktu](../jejak_waktu/README.md).

> **16 November 2026:** [Log progres](2026-11-16/LOG_PROGRES_SKRIPSI.md) · [percobaan 41: jalur tunggal dan runtime OP3](2026-11-16/percobaan-41-jalur-tunggal-dan-runtime-op3/README_ID.md) · [baris teacher verifikasi jalur TEST](../analisis_performa/lab_server/verifikasi_jalur_test_20261116_teacher/RINGKASAN.md) (D24) · [spesifikasi server lab](../environment/README.md#server-hardware-observed-2026-11-16).

> **13 November 2026:** [Log progres](2026-11-13/LOG_PROGRES_SKRIPSI.md) · [verifikasi jalur inferensi TEST sembilan student](../analisis_performa/lab_server/verifikasi_jalur_test_20261113/RINGKASAN.md) (D23).

> **12 November 2026:** [Log progres](2026-11-12/LOG_PROGRES_SKRIPSI.md) · [audit hash](2026-11-12/AUDIT_GRAFIK_AKURASI.md) · [grafik akurasi reproduksi](2026-11-12/grafik-akurasi-terverifikasi/README.md) · [grafik runtime](model/README.md) · [draf tujuh bab](../laporan/draf-7-bab/README.md).

> **11 November 2026:** [Log progres](2026-11-11/LOG_PROGRES_SKRIPSI.md) · [grafik garis kontinu akurasi per model](model/README.md) · keputusan D17 (tujuh bab), D18 (persetujuan pembimbing), dan D19 (rencana set frame baru) di [`DECISIONS.md`](../docs/DECISIONS.md).

> **9 November 2026:** [Draf Bab IV–V dan arsip](../laporan/draf-bab-iv-v/README.md) · [Log progres skripsi](2026-11-09/LOG_PROGRES_SKRIPSI.md) · [Matriks bukti dan celah](2026-11-09/MATRIKS_BUKTI_DAN_CELAH.md).

> [Dokumentasi per model dan confusion matrix](model/README.md): Teacher, KD Hybrid, Supervised, KD Murni, serta perbandingan gabungan.

> **9 November 2026:** [Grafik tambahan empat model, screenshot, dan cuplikan video](2026-11-09/visualisasi-tambahan-empat-model/README.md) sudah tersedia di repositori.

> [Audit integritas hasil](2026-11-09/AUDIT_INTEGRITAS_HASIL.md) merangkum pemeriksaan dan batas sumber yang tersedia.

> **5 November 2026:** [Percobaan 37 — T38 empat model pada 260 frame OP3](2026-11-05/percobaan-37-evaluasi-t38-empat-model/README_ID.md) selesai secara offline; hasil bersifat eksploratif dan retrospektif.

> Pembaruan terbaru: [audit 24 run, T36/T37 dan batas protokol](2026-11-03/percobaan-36-audit-runtime-24-run/README_ID.md); seluruh cek log/telemetry lulus, pengesahan kesetaraan fisik masih terbuka. Status terdahulu di bawah merupakan snapshot historis.

> Arsip progres: [pengganti KD murni berjalan ulangan 3](2026-11-03/percobaan-35-kd-murni-berjalan-3-ulangan/04-kd-murni/walk-u3-ulang1/README_ID.md) lulus cek otomatis; 24/24 slot aktif lulus cek otomatis. Audit protokol akhir masih terbuka; status di bawah adalah snapshot sebelumnya.

> Arsip progres: [KD murni berjalan tiga ulangan](2026-11-03/percobaan-35-kd-murni-berjalan-3-ulangan/README_ID.md) selesai; 24/24 slot terukur, 23 lulus cek otomatis dan satu perlu audit. Status sebelumnya di bawah merupakan snapshot historis.

> Arsip progres: [KD murni idle tiga ulangan](2026-11-03/percobaan-34-kd-murni-idle-3-ulangan/README_ID.md) selesai; kampanye 21/24 slot. Status sebelumnya di bawah adalah snapshot historis.

> Arsip progres: [Supervised berjalan tiga ulangan](2026-11-03/percobaan-33-supervised-berjalan-3-ulangan/README_ID.md) selesai; kampanye 18/24 slot. Status di bawah merupakan snapshot sebelumnya.

> Arsip progres: [Supervised idle tiga ulangan](2026-11-03/percobaan-32-supervised-idle-3-ulangan/README_ID.md) selesai; kampanye 15/24 slot. Pernyataan 12/24 di bawah adalah snapshot sebelumnya.

Laporan per percobaan ditautkan di bawah. Isi folder berbeda-beda: ringkasan metode dan hasil, grafik, contoh gambar/audit visual, serta tautan ke CSV dan metadata JSON jika artefaknya tersedia. Data mentah berada di `runs/`; tabel evaluasi model dan analisis performa berada di [`../analisis_performa/INDEKS.md`](../analisis_performa/INDEKS.md).

Versi GitHub memuat laporan, tabel, grafik analisis, dan metadata hasil yang dikurasi. Rujukan bertanda **lokal** menunjuk log mentah, snapshot kamera, atau video yang disimpan pada checkout robot; berkas tersebut tidak ikut commit publik. Salinan lengkap perubahan sebelum kurasi dipertahankan pada cabang lokal `archive/op3-progress-full-local-20261023`.

**Catatan interpretasi:** frekuensi kotak dan confidence pada log live adalah keluaran model, bukan akurasi. Akurasi memerlukan anotasi ground truth yang sesuai dengan frame uji. Status kondisi idle/berjalan juga harus dibaca sesuai sumber verifikasi yang dijelaskan pada masing-masing laporan.

## 2026-10-19

- [Hasil inferensi kamera OP3](2026-10-19/percobaan-01-kondisi-tidak-terverifikasi/README.md)
- [Hasil inferensi kamera OP3](2026-10-19/percobaan-02-kamera-unknown/README.md)
- [Hasil inferensi kamera OP3](2026-10-19/percobaan-03-servo-idle/README.md)
- [Percobaan 04 — tracking kamera, servo idle](2026-10-19/percobaan-04-live-tracking-servo-idle/README.md)
- [Percobaan 05 — tracking bola dengan target servo kepala 19/20](2026-10-19/percobaan-05-head-ball-tracking/README.md)

## 2026-10-21

- [Percobaan 01 — monitor deteksi dan rekam kamera, servo idle](2026-10-21/percobaan-01-monitor-rekam-servo-idle/README.md)
- [Percobaan 02 — kandidat 60 frame tanpa objek target](2026-10-21/percobaan-02-frame-negatif/README.md)
- [Percobaan 03 — 40 frame robot dan bola](2026-10-21/percobaan-03-robot-bola-40-frame/README.md)
- [Percobaan 04 — 40 frame robot dan gawang](2026-10-21/percobaan-04-robot-gawang-40-frame/README.md)
- [Percobaan 05 — 40 frame gawang dan bola](2026-10-21/percobaan-05-gawang-bola-40-frame/README.md)
- [Peninjauan manual 120 frame dari tiga kelompok](2026-10-21/percobaan-06-peninjauan-manual-120-frame/README.md)
- [Percobaan 07 — 40 frame robot dan bola berpindah](2026-10-21/percobaan-07-robot-bola-berpindah-40-frame/README.md)
- [Percobaan 08 — 40 frame bola bergerak](2026-10-21/percobaan-08-bola-bergerak-40-frame/README.md)
- [Percobaan 09 — tiga objek pada empat posisi](2026-10-21/percobaan-09-tiga-objek-empat-posisi/README.md)
- [Percobaan 10 — 10 frame posisi tambahan](2026-10-21/percobaan-10-posisi-tambahan-10-frame/README.md)
- [Peninjauan manual 120 + 10 frame](2026-10-21/percobaan-11-peninjauan-manual-130-frame/README.md)
- [Peninjauan manual 60 frame tanpa target](2026-10-21/percobaan-12-peninjauan-60-frame-negatif/README.md)
- [Percobaan 13 — evaluasi deteksi offline multi-sesi OP3](2026-10-21/percobaan-13-evaluasi-deteksi-multi-sesi/README.md)
- [Percobaan 14 — audit kesalahan 80 frame prioritas](2026-10-21/percobaan-14-audit-kesalahan-80-frame/README.md)
- [Percobaan 15 — tracking dan deteksi live kamera OP3](2026-10-21/percobaan-15-tracking-live-runtime/README.md)

## 2026-10-22

- [Percobaan 16 — Benchmark KD Murni, kondisi servo idle](2026-10-22/percobaan-16-benchmark-kd-murni-servo-idle/README_ID.md) · [English](2026-10-22/percobaan-16-benchmark-kd-murni-servo-idle/README_EN.md)
- [Percobaan 17 — Benchmark KD murni saat robot berjalan](2026-10-22/percobaan-17-benchmark-kd-murni-walking/README_ID.md) · [English](2026-10-22/percobaan-17-benchmark-kd-murni-walking/README_EN.md)
- [Percobaan 18 — Perbandingan KD murni setara dengan preview aktif](2026-10-22/percobaan-18-benchmark-kd-murni-setara-preview/README_ID.md) · [English](2026-10-22/percobaan-18-benchmark-kd-murni-setara-preview/README_EN.md)
- [Percobaan 19 — Benchmark KD Hybrid idle dan terbeban](2026-10-22/percobaan-19-benchmark-kd-hybrid-setara-preview/README_ID.md) · [English](2026-10-22/percobaan-19-benchmark-kd-hybrid-setara-preview/README_EN.md)
- [Percobaan 20 — Diagnostik live KD Hybrid dan keluaran gawang](2026-10-22/percobaan-20-diagnostik-kd-hybrid-gawang-opencr/README_ID.md) · [English](2026-10-22/percobaan-20-diagnostik-kd-hybrid-gawang-opencr/README_EN.md)
- [Percobaan 21 — KD Hybrid pada kondisi servo-idle setelah OpenCR pulih](2026-10-22/percobaan-21-kd-hybrid-servo-idle-opencr-pulih/README_ID.md) · [English](2026-10-22/percobaan-21-kd-hybrid-servo-idle-opencr-pulih/README_EN.md)
- [Percobaan 22 — pemeriksaan fungsi live supervised dan tracking](2026-10-22/percobaan-22-supervised-live-function/README_ID.md) · [English](2026-10-22/percobaan-22-supervised-live-function/README_EN.md)
- [Percobaan 23 — supervised servo idle dengan preview SSH-X](2026-10-22/percobaan-23-supervised-servo-idle/README_ID.md) · [English](2026-10-22/percobaan-23-supervised-servo-idle/README_EN.md)
- [Percobaan 24 — uji ulang supervised: idle, tracking statis, dan status uji berjalan](2026-10-22/percobaan-24-supervised-retest/README_ID.md) · [hasil tracking](2026-10-22/percobaan-24-supervised-retest/03-tracking/README_ID.md)
- [Percobaan 25 — uji ulang Supervised idle, berjalan, dan tracking dengan posisi kepala dipertahankan](2026-10-22/percobaan-25-supervised-retest-head-locked/README_ID.md)

## 2026-10-23

- [Percobaan 26 — uji ulang KD murni: Idle, berjalan, dan tracking selesai](2026-10-23/percobaan-26-uji-ulang-kd-murni/README_ID.md)

- [Percobaan 27 — uji ulang KD Hybrid: idle, berjalan, dan tracking](2026-10-23/percobaan-27-uji-ulang-kd-hybrid/README_ID.md) · [English](2026-10-23/percobaan-27-uji-ulang-kd-hybrid/README_EN.md)
- [Percobaan 28 — evaluasi offline berpasangan KD Hybrid vs Supervised pada 260 frame OP3](2026-10-23/percobaan-28-evaluasi-offline-hybrid-supervised-260/README_ID.md) · [English](2026-10-23/percobaan-28-evaluasi-offline-hybrid-supervised-260/README_EN.md)

## 2026-11-02

- [Percobaan 30 — awal uji live setara empat model OP3, kini 12/24 slot lintas hari](2026-11-02/percobaan-30-uji-live-setara-empat-model/README_ID.md) · [English](2026-11-02/percobaan-30-uji-live-setara-empat-model/README_EN.md) · [Log awal](2026-11-02/percobaan-30-uji-live-setara-empat-model/log_progres.md) · [Tabel 24 slot terbaru](2026-11-02/percobaan-30-uji-live-setara-empat-model/05-ringkasan/tabel_24_run.csv)

## 2026-11-03

- [Percobaan 31 — KD Hybrid berjalan tiga ulangan](2026-11-03/percobaan-31-kd-hybrid-berjalan-3-ulangan/README_ID.md) · [English](2026-11-03/percobaan-31-kd-hybrid-berjalan-3-ulangan/README_EN.md) · [Grafik tiga ulangan HD](2026-11-03/percobaan-31-kd-hybrid-berjalan-3-ulangan/02-kd-hybrid/grafik_hybrid1337_walk_ulangan_1_2_3_hd.png) · [Tabel tiga run](2026-11-03/percobaan-31-kd-hybrid-berjalan-3-ulangan/05-ringkasan/tabel_3_run.csv)

## Materi skripsi dan audit

- [Audit kelengkapan dokumentasi skripsi](AUDIT_KELENGKAPAN_SKRIPSI_2026-10-22.md)
- [Indeks seluruh tabel analisis performa](../analisis_performa/INDEKS.md)
- [Draf Proposal Bab I–III](../laporan/DRAF_PROPOSAL_BAB_I-III.md)
- [Draf Bab IV–V hasil dan pembahasan](../laporan/arsip/DRAF_BAB_IV-V_HASIL_DAN_PEMBAHASAN.md)
- [Draf abstrak](../laporan/arsip/DRAF_ABSTRAK_SKRIPSI.md)
