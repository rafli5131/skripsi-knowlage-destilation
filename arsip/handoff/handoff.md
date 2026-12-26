# Handoff naskah skripsi KD OP3

Diperbarui 17 Desember 2026 (naskah v85). Dokumen ini untuk melanjutkan pekerjaan naskah tanpa membaca ulang seluruh riwayat. Repositori ini publik: jangan menulis data pribadi (nama lengkap, NIM, NIK, email) di sini.

## 1. Goal

Menyelesaikan naskah skripsi FILKOM UB "Implementasi *Knowledge Distillation* untuk Deteksi Objek pada Robot Humanoid ROBOTIS OP3" sampai siap dikumpulkan dan disidangkan:

- Empat rumusan masalah: mAP (RM1); *precision*, *recall*, F1 (RM2); latensi dan FPS saat diam dan berjalan (RM3); CPU dan RAM (RM4). Model yang dibandingkan: KD hibrida penuh *seed* 1337, *supervised seed* 1337, *teacher* YOLO11n, dengan KD murni *seed* 42 sebagai pembanding tambahan.
- Format mengikuti Panduan Skripsi FILKOM v3.0 dan templat FILKOM.
- Aturan penulisan yang diminta penulis:
  - Bahasa Indonesia baku akademis, tanpa tanda pisah panjang (em dash), tanpa pola kalimat khas AI.
  - "algoritme", "analisis", tidak memakai "rancang bangun". Istilah asing dicetak miring kecuali nama produk.
  - Padanan Indonesia yang janggal diganti istilah Inggris bercetak miring (misalnya *confusion matrix*, *publish*, *hash*, *floating point*).
  - Setiap klaim faktual bersitasi; bila belum ada sumber, tulis `[BUTUH SITASI: ...]`. Jangan mengarang sumber.
  - Naskah tidak menyebut penggunaan AI, persetujuan pembimbing, atau "atas permintaan penulis". Persetujuan hanya dicatat di repositori (`docs/DECISIONS.md`).
  - Tidak membandingkan hasil dengan penelitian lain.
- Jangan menghapus berkas apa pun di laptop tanpa izin eksplisit.

## 2. Current state

- **Titik bimbingan:** naskah yang diserahkan ke dosen pembimbing adalah **v44** (2 Desember 2026, 134 halaman). v45 dan sesudahnya adalah revisi mandiri penulis yang belum ditinjau dosen pembimbing (D37).
- **Naskah terbaru: `Skripsi_KD_OP3_v85`** (17 Desember 2026), 145 halaman. v85: format menyeluruh: titik potong tabel kode program diukur ulang (Kode Program 5.1 dan 5.2, Tabel 5.3 dan 5.4 kini utuh satu halaman), ukuran huruf Daftar Istilah diseragamkan, keterangan Tabel 3.2 sampai 3.9 dan 5.1 rata tengah, baris sumber Tabel 4.6 dan catatan Tabel 6.20 tidak lagi terpisah; 145 halaman. v84: sembilan diagram naskah (Gambar 2.3, 2.4, 3.1, 5.1, 5.10, 5.11, 5.12, 5.13, 5.14) digambar ulang hitam putih dengan font Carlito (setara Calibri), lebar 14 cm, isi teks dan nomor gambar tidak berubah; Gambar 5.9, 2.5, foto, skema, dan diagram vendor tidak diubah; sumber diagram dan berkas draw.io ada di `laporan/diagram-v84/`; 146 halaman. v83: kata "Diadaptasi dari" dihapus dari keterangan sumber Gambar 2.2, 2.3, dan 2.4; isi lain tidak berubah, 146 halaman. v82: semua saran wajib AUDIT_v81 dikerjakan: kalimat penjelas skor one2many/one2one pada Kode Program 5.3 (diverifikasi pada Ultralytics 8.4.130), istilah thread pada Gambar 5.13, definisi varian KD murni berbobot lokasi teacher, rentang latensi dan kenaikan F1 dikoreksi, "KD hibrida penuh" menjadi "KD hibrida" sesudah Subbab 1.5 termasuk grafik Bab 6 (scripts/build_grafik_naskah_v82.py), 20 singkatan baru di Daftar Istilah, penjelasan RSS dan Conv-BN fusion, bias label Set Kamera 1, kalimat Lampiran F.2, ruang kosong tengah bab paling besar 19%, dan 15 tabel atau kode bersambung dipotong tepat di batas halaman; v81: garis tabel bersambung dirapikan. Versi cetak: `Skripsi_KD_OP3_v82_cetak.docx` dan `.pdf`. Versi cek plagiasi (Cover Acc dan Bab 1 sampai 7): `E:\Kuliah\Thesis\Laporan\Plagiasi\Skripsi_KD_OP3_v82_plagiasi.pdf`. Laporan audit: `AUDIT_v82.md`. v80: pembuka Subbab 1.1 bersitasi ke Rossi, et al. (2024, Autonomous Robots 48, 8), menutup saran terakhir AUDIT_v79. Versi cetak: `Skripsi_KD_OP3_v80_cetak.docx` dan `.pdf`. v79: audit ulang v78 diterapkan; klaim diberi bukti (dasar 8 FPS dari Lau dan Pottier, 2026, p. 12; register dynamixel_power; pengali ukuran batch dari kode loss Ultralytics), 17 informasi berulang diganti rujukan atau elaborasi, rata-rata dua cabang head dihapus (YOLO11 tanpa end2end hanya satu cabang), AP Ultralytics (101 titik, trapesium), isi aturan seleksi di G.2, penyebab gawang supervised terlewat saat diam (confidence, bukan ketiadaan kotak), satu pasangan seed OP3 sebagai ancaman validitas, sembilan istilah dan satu referensi baru (Ultralytics, n.d.i), tabel bersambung dipotong ulang (11 judul lanjutan). Versi cetak: `Skripsi_KD_OP3_v79_cetak.docx` dan `.pdf`. Laporan audit: `AUDIT_v79.md` di folder naskah. v78: dasar pustaka untuk laju belajar AdamW (Kingma dan Ba, 2015; Loshchilov dan Hutter, 2019) dan patience (Prechelt, 1998), satu kalimat Prakata, Tabel 3.9 dipecah dengan lanjutan, ruang kosong di tengah Bab 3 dihilangkan. Versi cetak: `Untuk di print\Skripsi_KD_OP3_v78_cetak.docx` dan `.pdf`.
- v77: 145 halaman. v77: rancangan pengujian Bab 3 disusun per rumusan masalah dengan tabel rancangan kosong; peran setiap persamaan, asal hiperparameter dan parameter node, serta pernyataan tanpa grid search; uraian backbone, neck, head beserta gambar dan tabel parameter; saran YOLO26; panah bersiku pada diagram alir node. Versi cetak: `Untuk di print\Skripsi_KD_OP3_v77_cetak.docx` dan `.pdf`.
- v76: 139 halaman. v76: Subbab 6.6 menjelaskan mengapa teacher lemah pada Set Kamera 2 (hanya gawang parsial, bergantung pada bentuk masukan; KD murni ikut lemah, KD hibrida tidak), Gambar 6.29 diperbesar; v72 sampai v75 hanya mengubah Prakata. Versi cetak: `Untuk di print\Skripsi_KD_OP3_v76_cetak.docx` dan `.pdf`.
- v71: 138 halaman. v71: perbaikan hasil audit (F1 di abstrak tidak lagi disebut setara pada TEST, kesimpulan 3 dan 4 menyebut angka setiap model, tujuh singkatan baru di Daftar Istilah, kalimat dan sitasi dirapikan). Versi cetak: `Untuk di print\Skripsi_KD_OP3_v71_cetak.docx` dan `.pdf`.
- v70: 137 halaman. v70: diagram bersudut siku (Gambar 2.4, 5.1, 5.8, 5.10), teks SHA-256 di Gambar 3.1, 5.11, 5.12 dihapus, Gambar 5.9 berwarna, garis kisi grafik ditipiskan (scripts/build_grafik_naskah_v70.py, #a0a0a0 0,6 pt), halaman berisi tiga baris di akhir Bab 2 dihilangkan. Versi cetak: `Untuk di print\Skripsi_KD_OP3_v70_cetak.docx` dan `.pdf`.
- v69: 138 halaman. v69: subbab baru 2.2.4 PyTorch dan Ultralytics, Gambar 2.4 kerangka umum KD, penanda distilasi berbasis fitur/respons di 5.1.2.2, paragraf posisi teacher pada Set Kamera 2 di 6.6, penyebutan SHA-256/hash dihapus, referensi baru Ultralytics n.d.f. Versi cetak: `Untuk di print\Skripsi_KD_OP3_v69_cetak.docx` dan `.pdf`.
- v68: v68: Subbab 1.6 memakai format judul bab tebal lalu paragraf "Bab ini ...", dan ABSTRACT beserta baris Keywords kembali bercetak tegak. Versi cetak: `Untuk di print\Skripsi_KD_OP3_v68_cetak.docx` dan `.pdf`.
- v67: v67: butir (8) keterangan Gambar 5.5 (tombol daya PC di bagian perut robot) kini bersitasi ke referensi baru ROBOTIS n.d.e (e-Manual OP3 Quick Start). Versi cetak: `Untuk di print\Skripsi_KD_OP3_v67_cetak.docx` dan `.pdf`.
- v66: 136 halaman (i sampai xix, 1 sampai 117). v66: kunci sitasi e-Manual OP3 pada keterangan Gambar 5.5 dibetulkan dari (ROBOTIS, n.d.) menjadi (ROBOTIS, n.d.a). Versi cetak: `Untuk di print\Skripsi_KD_OP3_v66_cetak.docx` dan `.pdf`.
- v65: v65: Gambar 5.5 diberi legenda bernomor pada setiap konektor yang ditandai dosen (kabel daya baterai, kabel RS-485 ke servo, U2D2 dan kabel RS-485 ke papan ekstensi port, kabel IDC ke tombol Mode/Start/User/Reset, kabel tombol daya PC) dan IDC masuk Daftar Istilah. Gambar dibangun `v64_gambar.py` dari gambar sumber kating; identitas nomor 5 sampai 7 dari penulis, nomor 8 dari e-Manual OP3 dan perlu dicek pada unit. Versi cetak: `Untuk di print\Skripsi_KD_OP3_v65_cetak.docx` dan `.pdf`.
- v64: v64: baris sumber Gambar 4.11 dihapus; titik dua dan penjelasan keterangan persamaan didekatkan ke variabelnya; potongan Kode Program 5.3 dan 5.5 yang berhenti di bawah halaman kini tertutup garis bawah; legenda Gambar 6.3 di luar area grafik dan gambar disisipkan 600 dpi tanpa diperkecil; audit menyeluruh dan tiga sudut pandang memperbaiki istilah, rumusan Smooth L1, urutan recall acuan pada keterangan AP, format referensi Bestmann, dan pernyataan pemotongan baris kode. Angka hasil tidak berubah. Versi cetak: `Untuk di print\Skripsi_KD_OP3_v64_cetak.docx` dan `.pdf`. Lebar variabel keterangan diukur dari PDF v63 dan disimpan di `aset/lebar_variabel_keterangan.json`; grafik Gambar 6.3 dibangun `scripts/build_grafik_naskah_v64.py`.
- v63: v63: latar belakang disusun ulang berpola piramida terbalik (robot humanoid, deteksi objek, keterbatasan komputasi OP3, KD, celah penelitian, penelitian ini); empat istilah yang tidak dipakai di badan naskah dibuang dari Daftar Istilah dan ukuran huruf baris ReID diseragamkan; Tabel 2.2, 2.3, 4.10, dan A.2 yang terpotong halaman diberi keterangan "(lanjutan)"; baris kode yang melebihi lebar kolom dipotong rapi sebagai Python yang sah; kalimat pengantar daftar dan butir keterangan persamaan tidak lagi terpisah halaman. Angka hasil tidak berubah. Versi cetak: `Untuk di print\Skripsi_KD_OP3_v63_cetak.docx` dan `.pdf`. Potongan "(lanjutan)" diatur `LANJUTAN` di `v60f_tata.py` dan harus diperiksa ulang bila teks sebelum tabel berubah.
- v62: isi ABSTRACT (bahasa Inggris) dicetak miring seluruhnya; hanya halaman ABSTRACT yang berubah dari v61. Versi cetak: `Untuk di print\Skripsi_KD_OP3_v62_cetak.docx` dan `.pdf`.
- v61: v61: masukan penulis atas v60. Diagram alir (Gambar 3.1, 5.11, 5.12) hitam putih dengan simbol baku; Gambar 3.1 memakai acuan subbab terbaru dan Lampiran G; Gambar 5.1 digambar ulang tanpa tumpang tindih; Gambar 2.2, 5.8, dan 5.9 dirapikan; box plot, dot plot, dan grafik runtime memakai garis batas antarkategori setegas garis kisi nilai; keterangan tabel rata tengah; Lampiran G kini tercantum di Daftar Isi dan Daftar Lampiran; tata letak tanpa ruang kosong di tengah bab. Versi cetak: `Untuk di print\Skripsi_KD_OP3_v61_cetak.docx` dan `.pdf`. Sumber tambahan: `v61_tambal.py` (dipanggil di dalam `tambal60` sebelum `tambal60f`), `v61_gambar.py`, `aset/v61/`, dan grafik `dokumentasi/2026-12-14/grafik-naskah-v61/`.
- v60: v60: 49 butir revisi dosen pembimbing atas v44 diterapkan pada v58 (D45). Abstrak dibuka lebih umum dan ditutup dengan saran; latar belakang ditulis ulang (alasan YOLO, fokus KD, kebaruan tiga butir, hipotesis); rumusan masalah menyebut tiga model; KRSBI-H diganti RoboCup Humanoid League; persamaan P, R, F1, AP, mAP, FPS pindah ke Subbab 3.3.5; BoT-SORT diberi gambar; pengujian tambahan (6.6) pindah ke Lampiran G; foto perangkat keras, diagram blok, diagram alir, dan tata letak uji dibuat ulang; dimensi robot hasil ukur penulis; grafik Bab 6 dengan garis kisi lebih tebal dan warna berbeda; sel kelas Tabel 6.11 digabung; tabel dan kode panjang memakai "(lanjutan)". Versi cetak: `Untuk di print\Skripsi_KD_OP3_v60_cetak.docx` dan `.pdf`. Yang masih perlu dilengkapi penulis: sumber foto server (satu penanda [BUTUH SITASI] di Gambar 4.11), foto Gambar 5.16 dan 5.17 dengan port tersambung, dan meterai elektronik resmi pada PDF v60 (meterai v58 tidak berlaku untuk isi v60). `Skripsi_KD_OP3_v59` adalah berkas buatan penulis sendiri (v58 dengan tempelan gambar meterai) dan bukan dasar v60.
- v58: v58: tanggal Pernyataan Orisinalitas dan Prakata diisi 14 Desember 2026; versi cetak kini dibangun tersendiri (`CETAK=1 python3 bangun.py`, tanpa gambar tanda tangan). Versi cetak: `Untuk di print\Skripsi_KD_OP3_v58_cetak.docx` dan `.pdf`. Isian yang tersisa hanya `[tanggal ujian]` di Pengesahan.
- v57: v57: tanda tangan penulis (gambar) dipasang di Pernyataan Orisinalitas versi digital; versi cetak tanpa gambar karena Panduan Subbab 3.3.4 mewajibkan tanda tangan asli di atas materai. Versi cetak `Untuk di print\Skripsi_KD_OP3_v57_cetak.docx` dan `.pdf` sama dengan v56 (tanpa gambar tanda tangan). Gambar tanda tangan hanya ada di sumber lokal (`aset/ttd.png` dalam `sumber_naskah_v57.zip`), tidak di repositori.
- v56: v56: butir 13 Prakata (pasangan penulis kelak) dihapus atas permintaan penulis; hanya halaman v yang berubah. Rincian di `CATATAN_SUNTING_v56.md`. Versi cetak: `Laporan\Skripsi\Untuk di print\Skripsi_KD_OP3_v56_cetak.docx` dan `.pdf`.
- v55: v55: hasil audit menyeluruh v54 (ingkaran ganda F1 di 6.3.3, susunan "karena itu" dan klaim KD di 6.8, singkatan GFLOPs, CSV, MOTA, IDF1 dijabarkan, kalimat box plot dipecah, RAM diberi keterangan RSS) dan Prakata diisi 13 butir dari penulis; versi cetak kini sama dengan naskah utama karena Prakata sudah lengkap. Keputusan D43. Rincian di `CATATAN_SUNTING_v55.md`. Versi cetak: `Laporan\Skripsi\Untuk di print\Skripsi_KD_OP3_v55_cetak.docx` dan `.pdf`.
- v54: v54: pembanding pustaka untuk temperatur 2 di Subbab 3.3.4 (nilai terbaik berbeda antarpenelitian: Chen 2017 = 1, Sharma 2026 = 4, Sabaghian 2025 = 6; temperatur 2 memberi mAP50 tertinggi pada Arik dan Ağgül 2026 dan Saltık 2025), ditulis sebagai pembanding, bukan asal nilai. Keputusan D42. Rincian di `CATATAN_SUNTING_v54.md`. Versi cetak: `Laporan\Skripsi\Untuk di print\Skripsi_KD_OP3_v54_cetak.docx` dan `.pdf`.
- v53: v53: dasar penetapan bobot KD dan temperatur. Subbab 3.3.4 menyatakan bobot fitur, kotak, dan kelas 1 serta temperatur 2 ditetapkan sebelum pelatihan dan dipakai sama pada KD murni dan KD hibrida penuh tanpa penyetelan ulang; Subbab 5.1 merujuk ke 3.3.4; Subbab 6.6.3 melaporkan kepekaan temperatur kelas 1 dan 4 serta bobot kotak dan kelas 0,5 dan 2,0 dari T40 (0,0010 sampai 0,0031 lebih rendah, satu seed). Keputusan D41. Rincian di `CATATAN_SUNTING_v53.md`. Versi cetak: `Laporan\Skripsi\Untuk di print\Skripsi_KD_OP3_v53_cetak.docx` dan `.pdf`.
- v52: v52: format disesuaikan dengan Panduan Skripsi FILKOM v3.0. Nomor 13 persamaan dipindah ke batas kanan; Tabel 4.10 dan Kode Program 5.5 dibuat utuh satu halaman, potongan Kode Program 5.3 diberi identitas "(lanjutan)"; Lampiran E dirujuk dari Subbab 5.2.2 dan Tabel F.1, Tabel F.2, Gambar F.1 disebut dari Bab 6; keterangan gambar Bab 6 diringkas dengan catatan cara membaca grafik dipindah ke teks; ROS 2 dan FPS dijabarkan di abstrak; nomor halaman Romawi dan Arab disamakan tingginya. Keputusan D40. Rincian di `CATATAN_SUNTING_v52.md`. Versi cetak: `Laporan\Skripsi\Untuk di print\Skripsi_KD_OP3_v52_cetak.docx` dan `.pdf`.
- v51: v51: hasil audit sudut pandang penguji. Kamera OP3 dievaluasi lewat dua jalur dan temuan hanya dinyatakan bila arahnya sama di keduanya; KD hibrida tetap lebih tinggi daripada *supervised* pada kedua set kamera dengan label penulis, tetapi belum dapat digeneralisasi (abstrak, 6.2.4, 6.8, Kesimpulan 1 diselaraskan). Penyebab beban CPU dirumuskan sesuai bukti *replay*; baris `dis` Kode Program 5.2 dijelaskan; riwayat *teacher* utama disebut di 3.2.2 dan diperiksa dengan *teacher* T42 yang dilatih ulang (+0,0225 sampai +0,0299 atas *supervised* di VAL); satuan Bab 2, Tabel 2.1, Tabel 6.10, daftar istilah, parafrasa tiga kalimat Pedoman KRI; Gambar 3.1 dan 5.10 dirapikan; Kode Program 5.4 tidak terpotong. Keputusan D39. Rincian di `CATATAN_SUNTING_v51.md`. Versi cetak: `Laporan\Skripsi\Untuk di print\Skripsi_KD_OP3_v51_cetak.docx` dan `.pdf`.
- v50: Tabel 5.2 baru (kolom `results.csv` yang dicatat Ultralytics selama pelatihan, beserta aturan `best.pt` = *fitness* mAP50-95 VAL) dan Tabel 6.3 baru (*epoch* terbaik dan metrik VAL sembilan *run*: 3 metode x 3 *seed*), sehingga Tabel 5.2 lama menjadi 5.3 dan Tabel 6.3 sampai 6.21 lama bergeser menjadi 6.4 sampai 6.22; istilah *fitness* dan *patience*; rujukan Ultralytics (n.d.e). Angka Tabel 6.3 diambil dari `runs/*/*/results.csv` dan diperiksa `scripts/cek_angka_naskah.py`. Rincian di `CATATAN_SUNTING_v50.md`. Versi cetak: `Laporan\Skripsi\Untuk di print\Skripsi_KD_OP3_v50_cetak.docx` dan `.pdf`.
- v49: perbaikan hasil pembacaan ulang kata per kata seluruh naskah v48: miring pada Abstract, kalimat Bab 6 tentang keterangan sumber yang tidak lagi benar dihapus, rujukan Subbab 6.7 ke 6.8, keterangan baterai Gambar 5.6, rujukan Persamaan pada Kode Program 5.2, tab baris Keterangan persamaan, dan perapian bahasa. Rincian di `CATATAN_SUNTING_v49.md`. Versi cetak: `Laporan\Skripsi\Untuk di print\Skripsi_KD_OP3_v49_cetak.docx` dan `.pdf`.
- v48: atas permintaan penulis, baris sumber Gambar 4.1 dan 4.4 yang merujuk skripsi kakak tingkat (Brilliant, 2024) dihapus karena foto dan diagramnya berasal dari penulis dan dokumentasi laboratorium; sitasi Brilliant (2024) di teks tetap (D38). Rincian di `CATATAN_SUNTING_v48.md`. Gambar 5.3 tanpa baris sumber; kolom judul gambar tekniknya memuat nama pembuat dan penulis menyatakan hal itu tidak apa-apa.
- v47: perbaikan hasil audit menyeluruh v46 (D37): abstrak menyebut "sekitar sepertiga" *frame* tanpa objek, kesimpulan butir 1 dan 2 diperjelas, pembuka paragraf kedua Subbab 6.2.4 tidak lagi berulang, sistematika Bab 5 menyebut rumusan *loss* KD, dan empat istilah ditambahkan ke daftar istilah (C2PSA, *confidence floor*, *confidence sweep*, SPPF). Rincian di `CATATAN_SUNTING_v47.md`. 
- v46: saran penguji diterapkan (D36): rincian Bab 1 diringkas dan satu batasan masalah dihapus; rumusan tiga suku distilasi dipindah dari Subbab 2.2.5 ke Subbab 5.1.2.2 sebagai Persamaan 5.1 sampai 5.6 dan Gambar 5.10 dibuat ulang; panduan membaca grafik Bab 6 disatukan; perbandingan jalur evaluasi TEST dan kepekaan label dipindah ke Lampiran F baru; analisis dibuka dengan jawaban langsung; keterbatasan dihimpun di Subbab 6.8; kesimpulan dipadatkan. Rincian di `CATATAN_SUNTING_v46.md`. Versi cetak tanpa isi prakata: `Laporan\Skripsi\Untuk di print\Skripsi_KD_OP3_v46_cetak.docx` dan `.pdf`. Subbab 3.2.2 menyebut alasan memilih YOLO11n sebagai *teacher*: model tersebut adalah detektor yang digunakan pada robot OP3 (keterangan penulis).
- v45 (D35): Abstract berbahasa Inggris dicetak miring; Lampiran E Kode Program berisi pemanggilan pelatihan KD (29 baris) dan pencatatan data runtime per frame (26 baris), disalin apa adanya dari scripts/train_kd.py dan scripts/op3_pytorch_detector.py (D35). Rincian di `CATATAN_SUNTING_v45.md`. Versi cetak v45 tidak dibuat.
- v44 (D34): Baris "Sumber" untuk karya penulis sendiri (hasil pengujian dan tangkapan layar Humanoid-Atom) dihapus, perujukan sekunder memakai "disitasi dalam", judul halaman PENGESAHAN, kendali widow/orphan, ukuran huruf tabel diseragamkan, dan sistematika Bab 2 serta Bab 6 disesuaikan (D34). Isian yang masih harus diisi penulis: tujuh `[DIISI PENULIS: ...]` di Prakata, dua `[tanggal]` (Pernyataan Orisinalitas dan Prakata), dan `[tanggal ujian]` di halaman Pengesahan. Rincian di `CATATAN_SUNTING_v44.md`.
- v43 (D33): Gambar 2.2 dan Tabel 2.3 lapangan KRSBI Humanoid (Pedoman KRI 2024), Subbab 2.2.2 KRSBIH; Gambar 4.2 dan Tabel 4.7 panel belakang Intel NUC12WSHi5 (TPS NUC12WS); Subbab 4.5.1.3 U2D2 dengan Gambar 4.3 dan Tabel 4.8; tabel servo XM430-W350-R diperluas; dua referensi baru dan lima istilah baru (D33). Sumber PDF baru disimpan di folder Paper. Rincian di `CATATAN_SUNTING_v43.md`.
- v42 (D32): sumber gambar dokumentasi penulis dan Brilliant (2024) dihapus atas permintaan penulis, Gambar 3.2 sampai 3.4 Roboflow, Gambar 5.4 baru, Gambar 5.6 dan 5.7 skema pengendali utama dan sub-controller (berkas gambar hasil sunting di `E:\Kuliah\Thesis\Dokumentasi\Dokumentasi\Dokumentasi\`). DOCX kini sekitar 32 MB, sehingga pengiriman ke laptop memakai SendUserFile lalu file_uuid. Rincian di `CATATAN_SUNTING_v42.md`.
- v41 (D31) menambah Subbab 6.7 perbandingan teacher dan KD hibrida (Tabel 6.23, Gambar 6.31, Gambar 6.32); Evaluasi Keseluruhan menjadi 6.8. Rincian di `CATATAN_SUNTING_v41.md`.
- v40 (D30): Lampiran E dihapus, naskah tidak menyebut kode tabel T-nn (baris sumber "Sumber: hasil pengujian"), tidak ada judul "(lanjutan)" (tabel dan kode terpotong alami dengan baris nama kolom diulang), dan Saran butir 6 tentang KD hibrida dengan QAT. Rincian di `CATATAN_SUNTING_v40.md`.
- v39: 132 halaman, siap cetak (audit tata letak, margin, huruf tertanam, dan nomor halaman lolos). v39 merapikan hasil v38: baris sumber tidak menyeret gambar, Tabel 6.19, label "KD hibrida penuh", Gambar CPU dan RSS dipisah (30 gambar Bab 6), karakter tak terlihat dihapus, gambar maksimal 14 cm. Rinciannya di `CATATAN_SUNTING_v39.md`.
- v38 membuat ulang seluruh grafik Bab 6 pada 600 dpi dengan sumbu diperbesar, *box plot* (tiga *seed*) atau *dot plot* (satu nilai per model) satu grafik per gambar sehingga Bab 6 punya 29 gambar, dan memperbaiki temuan audit format (Lampiran E di Daftar Isi, judul "(lanjutan)", baris sumber terikat, Daftar Istilah, penutup prakata, huruf Kode Program, angka di abstrak). Rinciannya di `CATATAN_SUNTING_v38.md`.
- v37 mengikuti masukan dosen: *box plot* satu metrik per gambar untuk TEST, CPU berskala 0 sampai 100% kapasitas 16 CPU logis (nilai sekitar 1.300% per satu CPU logis tetap dijelaskan), baris sumber pada setiap tabel dan gambar hasil, dan Lampiran E jejak data (D29).
- Angka tabel naskah diperiksa ulang terhadap data repo dengan `scripts/cek_angka_naskah.py`: 688 sel pada 24 tabel dan 31 angka turunan cocok ([ringkasan](../../dokumentasi/2026-12-01/jejak-angka-naskah/RINGKASAN.md)). Jalankan ulang skrip ini setiap kali tabel naskah berubah.
- Audit menyeluruh terakhir dilakukan pada v82 (16 Desember, `AUDIT_v82.md`): pemeriksaan mekanis ditambah kode terhadap teks, isi setiap gambar Bab 5 dan 6, dan klaim terhadap tabel; 688 sel dan 31 angka turunan cocok; semua saran wajib AUDIT_v81 selesai, saran opsional 12, 14, 18, 23, 25 belum. Titik potong tabel bersambung diukur dari PDF hasil render (baris pertama di setiap halaman baru). Audit sebelumnya pada v79 (16 Desember, `AUDIT_v79.md`): 83 referensi semuanya dirujuk (v80), 11 judul lanjutan di awal halaman dan tidak ada tabel patah tanpa lanjutan, font sesuai Panduan, tanpa tanda pisah, pemeriksaan angka 0 tidak cocok. Saran [S] sitasi pembuka 1.1 sudah dikerjakan di v80. Tata cara audit dibakukan di `laporan/alat/PROTOKOL_AUDIT_LAPORAN.md`.
- Keputusan yang sudah final:
  - D25: empat rumusan masalah dan KF-03 (disetujui lisan 25 November).
  - D28: untuk citra kamera OP3, jalur evaluasi utama adalah *predict path*; *validator path* sebagai pembanding (disetujui 27 November). TEST tetap *validator path*.
- Yang masih terbuka:
  - Isian penulis: hanya `[tanggal ujian]` yang tersisa. Prakata dan tanggal tanda tangan sudah terisi. E-meterai ditempel penulis pada PDF final.
  - Naskah tidak menyebut kode T-nn (D30). Judul "(lanjutan)" dipakai lagi sejak D40 sesuai Panduan FILKOM Subbab 3.6.3.2; setiap versi baru periksa letak potongan tabel dan kode dari PDF Word.
  - Berkas uji `Skripsi_KD_OP3_v38_uji1` sampai `uji7` `v39_uji1` sampai `uji7`, dan `v40_uji1` di folder `kerja` hanya percobaan tata letak dan belum dihapus.
  - Enam foto atau diagram Bab 4 dan 5 (dari skripsi Brilliant, 2024) beresolusi 132 sampai 179 ppi; tidak ada sumber yang lebih besar, hanya bisa diganti dengan foto ulang.
  - Rujukan baru v37: Tukey (1977) untuk *box plot* dan dokumentasi API psutil (Rodola, n.d.) untuk satuan CPU. Penulis belum diberi tahu tautan unduhnya bila ingin menyimpan salinan di folder Paper.
- Repositori: `main` sinkron dengan `origin/main` setelah commit v82 (16 Desember). Commit `2389609` menambah handoff ini dan grafik deck 30 November.
- Deck Canva progres versi singkat: 36 slide (per log 29 November). Tautannya privat dan tidak dicantumkan di sini.
- Video dokumentasi keempat model (diam dan berjalan) ada di `dokumentasi/2026-11-25/` dan `dokumentasi/2026-11-26/`. Ini dokumentasi, bukan benchmark.

## 3. Active files dan folder

Naskah dan pembangunnya (laptop):

| Lokasi | Isi |
|---|---|
| `E:\Kuliah\Thesis\Laporan\Skripsi\Skripsi_KD_OP3_v85.docx` dan `.pdf` | Naskah terbaru (revisi mandiri) |
| `E:\Kuliah\Thesis\Laporan\Skripsi\Skripsi_KD_OP3_v44.docx` dan `.pdf` | Titik bimbingan: versi yang diserahkan ke dosen pembimbing |
| `E:\Kuliah\Thesis\Laporan\Skripsi\CATATAN_SUNTING_vNN.md` | Catatan perubahan setiap versi (v1 sampai v85) |
| `E:\Kuliah\Thesis\Laporan\Skripsi\AUDIT_KATA_v34.md` | Daftar kalimat untuk audit kata (bagian "titik mengambang" tidak berlaku sejak v35) |
| `E:\Kuliah\Thesis\Laporan\Skripsi\CEK_KBBI.md` | Hasil pengecekan KBBI VI Daring |
| `E:\Kuliah\Thesis\Laporan\Skripsi\kerja\sumber_naskah_v82.zip` dan `sumber_naskah_v61_grafik.zip` | **Sumber pembangun naskah v82** (berisi tambahan v60 sampai v82 saja; `v82_tambal.py` dan `v81_tambal.py` dipanggil di akhir `tambal60`; grafik Bab 6 dibaca dari `dokumentasi/2026-12-16/grafik-naskah-v82/` di repo; ekstrak `sumber_naskah_v58.zip` dan `sumber_naskah_v58_grafik.zip` lebih dahulu, lalu `sumber_naskah_v77.zip` dan `sumber_naskah_v61_grafik.zip` ke folder yang sama; `v61_tambal.py` dan `v63_tambal.py` dipanggil di dalam `tambal60`, `v64_tambal.py` sesudah tata letak; `v60_tambal.py` dipanggil sesudah `v58_tambal.py` dan memanggil `v60a` sampai `v60e` serta `v60f_tata.py`; gambar baru di `aset/v60/`; `CETAK=1` membangun versi cetak) |
| `E:\Kuliah\Thesis\Laporan\Skripsi\kerja\sumber_naskah_v41.zip` dan `sumber_naskah_v41_grafik.zip` | **Sumber pembangun naskah v41** (ekstrak keduanya ke satu folder; `v41_tambal.py` dipanggil sesudah `v40_tambal.py`) |
| `E:\Kuliah\Thesis\Laporan\Skripsi\kerja\sumber_naskah_v40.zip` dan `sumber_naskah_v40_grafik.zip` | **Sumber pembangun naskah v40** (ekstrak keduanya ke satu folder; `v40_tambal.py` dipanggil sesudah `v39_tambal.py`) |
| `E:\Kuliah\Thesis\Laporan\Skripsi\kerja\sumber_naskah_v39.zip` dan `sumber_naskah_v39_grafik.zip` | **Sumber pembangun naskah v39** (ekstrak keduanya ke satu folder; `v39_tambal.py` dipanggil sesudah `v38_tambal.py`) |
| `E:\Kuliah\Thesis\Laporan\Skripsi\kerja\sumber_naskah_v38.zip` dan `sumber_naskah_v38_grafik.zip` | **Sumber pembangun naskah v38** (ekstrak keduanya ke satu folder; `v38_tambal.py` dipanggil sesudah `v37_tambal.py`) |
| `E:\Kuliah\Thesis\Laporan\Skripsi\kerja\sumber_naskah_v37.zip` | **Sumber pembangun naskah** (zip ini lengkap, termasuk `proposal.docx`, `template.docx`, dan semua gambar `fig/`): `bangun.py`, `v37_tambal.py`, `bangun_util37.py`, `cek37.json`, `lib_docx.py`, `konten_bab4_5.py`, `konten_bab6_7.py`, `abstrak_v2.py`, `refs_v15.py`, `lampiran_data.py`, `fig/`, `grafik/`, `proposal.docx`, `template.docx`, beserta cadangan versi lama |
| `E:\Kuliah\Thesis\Laporan\Skripsi\kerja\Skripsi_KD_OP3_vNN_mentah.docx` | Keluaran mentah sebelum field diperbarui |
| `E:\Kuliah\Thesis\Laporan\Proposal\kerja_proposal_kd\skrip\perbarui_field.ps1` dan `ekspor_pdf.ps1` | Memperbarui field Word (daftar isi, nomor) dan mengekspor PDF |
| `E:\Kuliah\Thesis\Paper\` | PDF rujukan, termasuk Hoefler dan Belli (2015), Reddi et al. (2020), Saltık et al. (ICCVW 2025), Sabaghian et al. (arXiv v3) |
| `E:\Kuliah\Thesis\Dokumentasi\` | Foto dokumentasi sumber Gambar 2.1, 4.3, 5.12, 5.16 |
| `E:\Kuliah\Thesis\PanduanSkripsiFilkom-v3.0.pdf` | Panduan format |

Repositori (`E:\Kuliah\Thesis\Kode program\skripsi-knowlage-destilation\`):

| Lokasi | Isi |
|---|---|
| `laporan/diagram-v84/` | Generator diagram hitam putih (Python), PNG/SVG/.drawio sembilan gambar, tautan draw.io |
| `laporan/draf-7-bab/` | Salinan Markdown naskah v85 (data pribadi disamarkan) |
| `scripts/cek_angka_naskah.py`, `dokumentasi/2026-12-01/jejak-angka-naskah/` | Pemeriksa angka tabel naskah terhadap data repo dan hasilnya |
| `scripts/build_grafik_naskah_v41.py`, `dokumentasi/2026-12-02/grafik-naskah-v41/` | Tabel 6.23 dan Gambar 6.31 sampai 6.32 (perbandingan teacher dan KD hibrida) |
| `scripts/build_grafik_naskah_v39.py`, `dokumentasi/2026-12-02/grafik-naskah-v39/` | Grafik Bab 6 naskah v39 (yang dipakai naskah terbaru) |
| `scripts/build_grafik_naskah_v38.py`, `dokumentasi/2026-12-02/grafik-naskah-v38/` | Seluruh grafik Bab 6 naskah v38 (600 dpi, sumbu diperbesar) |
| `scripts/build_grafik_naskah_v37.py`, `dokumentasi/2026-12-01/grafik-naskah-v37/` | *Box plot* naskah dan grafik CPU skala 0 sampai 100%, beserta CSV konversi CPU |
| `laporan/alat/konversi_naskah_ke_markdown.py` | Pengubah naskah ke Markdown |
| `laporan/alat/PROTOKOL_AUDIT_LAPORAN.md` | Protokol audit naskah dan daftar berkas yang diperbarui setiap progres |
| `docs/DECISIONS.md` | Catatan keputusan D1 sampai D49 |
| `dokumentasi/2026-11-25/LOG_PROGRES_SKRIPSI.md` | Riwayat naskah v1 sampai v85 dan pekerjaan tersisa |
| `dokumentasi/2026-11-26/`, `dokumentasi/2026-11-29/` | Log video dokumentasi dan grafik deck |
| `arsip/memory/2026-12-16-naskah-v79-audit-ulang.md` | Ringkasan status naskah terbaru |
| `bukti_kebutuhan/log/run_live_24/` | Log per *frame* 24 *run runtime* (sumber Tabel C.1, 6.17, 6.18, 6.20) |
| `analisis_performa/tabel/` | Tabel T01 sampai T45 (T36/T37 *runtime*, T38 Set Kamera 1, T43 Set Kamera 2, T44 jalur evaluasi) |
| `README.md`, `arsip/agent.md`, `dokumentasi/INDEKS.md` | Status dan indeks |

Alur membangun versi baru:

1. Ekstrak `sumber_naskah_vNN.zip` ke `/home/claude/skripsi` (zip v38 lengkap bila diekstrak bersama `sumber_naskah_v38_grafik.zip`; zip v37 lengkap; zip v22 sampai v36 hanya berisi perubahan, sehingga v21 sampai v36 harus diekstrak berurutan), salin berkas repo yang dibaca `bangun.py` (kode program, T36, T45) dan keluaran `grafik-naskah-v37` ke jalur yang dipakai `v37_tambal.py`, ubah sumber, naikkan nama keluaran di akhir `bangun.py` (`Skripsi_KD_OP3_vNN.docx`), lalu jalankan `python3 bangun.py`.
2. Validasi DOCX, salin ke `Laporan\Skripsi\kerja\Skripsi_KD_OP3_vNN_mentah.docx`.
3. Di laptop: salin ke `Laporan\Skripsi\Skripsi_KD_OP3_vNN.docx`, jalankan `perbarui_field.ps1 -Berkas ...`, lalu `ekspor_pdf.ps1 -Masukan ... -Keluaran ...pdf`, lalu hapus berkas `*.pid`.
4. Periksa PDF (jumlah halaman, judul subbab tertinggal, tampilan halaman yang diubah), tulis `CATATAN_SUNTING_vNN.md`, buat `sumber_naskah_vNN.zip`.
4a. Sesudah Markdown diregenerasi (langkah 5), jalankan `python scripts/cek_angka_naskah.py`; kode keluar 1 berarti ada sel yang tidak cocok. Simpan jumlah sel ke `cek37.json` agar kalimat di Lampiran E ikut benar.
5. Sinkronkan repositori: regenerasi Markdown dengan `konversi_naskah_ke_markdown.py`, naikkan versi di README, arsip/agent.md, INDEKS, log 25 November, README draf, memory; periksa tidak ada data pribadi; commit dan push langsung ke `main` dengan baris atribusi.

## 4. Changes made

Ringkasan v23 sampai v36 (rincian di `CATATAN_SUNTING_vNN.md` dan log 25 November):

| Versi | Perubahan |
|---|---|
| v23 sampai v25 | Pengertian *seed* dan alasan *seed* 1337 untuk *supervised*; penyeragaman ROBOTIIK; skala khusus; CEK_KBBI dengan KBBI VI Daring |
| v26 sampai v27 | Gambar 5.7 digambar ulang (gawang besar, tiang kiri di tengah pandangan kamera, bola dan robot di sisi berlawanan); label grafik bercetak miring |
| v28 | Padanan janggal diganti istilah Inggris miring (*confusion matrix*, *error*, *port*, *publish*/*subscribe*, *ground truth*, *measurement window*, *repetition*, dan lainnya) |
| v29 sampai v30 | Daftar Istilah sempat dipindah ke Lampiran E; judul kolom Tabel C.1 dirapikan |
| v31 | Rujukan Saltık ke versi ICCVW 2025 dan Sabaghian ke arXiv v3; Tabel 6.1 KF-05 "Lulus dengan catatan"; Gambar 5.1, 5.6, 5.10, 5.11 diperjelas; alasan median, P95, dan tanpa selang kepercayaan di Subbab 2.2.8 dan 3.2.5; butir kesimpulan dibuka dengan jawaban langsung |
| v32 | *Predict path* ditegaskan sebagai jalur utama kamera OP3 di Subbab 3.3.5 dan 6.2.4 (D28) |
| v33 | Sisa kata "penerbitan" disamakan menjadi "melakukan *publish*" |
| v34 | Kata janggal diganti (pengaturan pelatihan, *trade-off*, *hash* SHA-256, bobot *anchor point*, fungsi objektif, *soft target*, *field of view*, melalui, dibandingkan dengan, digunakan pada OP3); sepertiga "memakai/dipakai" menjadi "menggunakan/digunakan" |
| v35 | "Titik mengambang" menjadi *floating point* |
| v85 | Format menyeluruh: titik potong tabel kode diukur ulang, Daftar Istilah diseragamkan, keterangan tabel rata tengah; 145 halaman |
| v84 | Sembilan diagram digambar ulang hitam putih (Carlito, 14 cm); sumber di `laporan/diagram-v84/`; 146 halaman |
| v83 | Kata "Diadaptasi dari" dihapus dari keterangan sumber Gambar 2.2, 2.3, dan 2.4; 146 halaman |
| v82 | Semua saran wajib AUDIT_v81: kode Kode Program 5.3 dijelaskan, penamaan KD hibrida (teks dan grafik), 20 singkatan, ruang kosong dan tabel bersambung; 146 halaman |
| v81 | Garis bawah tabel bersambung dirapikan; 145 halaman |
| v80 | Pembuka Subbab 1.1 bersitasi ke Rossi, et al. (2024); 145 halaman |
| v79 | Audit ulang v78: klaim berbukti, informasi berulang diganti rujukan, rata-rata dua cabang head dihapus, aturan seleksi di G.2, tabel bersambung dipotong ulang; 145 halaman |
| v78 | Dasar pustaka laju belajar AdamW dan patience, Prakata, Tabel 3.9 berlanjutan, ruang kosong Bab 3 dihilangkan; 145 halaman |
| v77 | Rancangan pengujian per rumusan masalah, peran persamaan, asal hiperparameter, arsitektur model, saran YOLO26; 145 halaman |
| v76 | Penjelasan teacher pada Set Kamera 2 di Subbab 6.6; Gambar 6.29 diperbesar; 139 halaman |
| v72-v75 | Prakata (butir ucapan terima kasih baru) |
| v71 | Perbaikan hasil audit: abstrak F1, kesimpulan per model, Daftar Istilah; 138 halaman |
| v70 | Diagram siku, SHA di gambar dihapus, Gambar 5.9 berwarna, garis kisi grafik lebih tipis; 137 halaman |
| v69 | Subbab 2.2.4 PyTorch dan Ultralytics, Gambar 2.4 kerangka KD, paragraf Set Kamera 2 di 6.6, SHA dihapus; 138 halaman |
| v68 | Format Subbab 1.6 (judul bab tebal + paragraf); ABSTRACT tegak |
| v67 | Referensi baru ROBOTIS n.d.e (OP3 Quick Start) untuk butir (8) Gambar 5.5 |
| v66 | Kunci sitasi ROBOTIS n.d.a pada Subbab 5.1.1; 136 halaman |
| v65 | Legenda konektor Gambar 5.5; IDC di Daftar Istilah; 136 halaman |
| v64 | Keterangan persamaan dirapatkan; garis bawah potongan kode; Gambar 6.3 HD; audit menyeluruh; 136 halaman |
| v63 | Latar belakang piramida terbalik; Daftar Istilah dirapikan; audit format menyeluruh; 136 halaman |
| v62 | Isi ABSTRACT dicetak miring; 137 halaman |
| v61 | Diagram alir hitam putih, Gambar 5.1 tanpa tumpang tindih, grafik berpetak, keterangan tabel rata tengah, Lampiran G di Daftar Isi (D46); 137 halaman |
| v60 | 49 butir revisi dosen atas v44 (D45); 6.6 pindah ke Lampiran G; 139 halaman |
| v59 | Berkas buatan penulis (v58 dengan tempelan gambar meterai); bukan dasar v60 |
| v58 | Tanggal Pernyataan Orisinalitas dan Prakata diisi; 140 halaman |
| v57 | Tanda tangan gambar di Pernyataan Orisinalitas (versi digital); 140 halaman |
| v56 | Butir 13 Prakata dihapus; 140 halaman |
| v55 | Hasil audit menyeluruh dan isian Prakata (D43); 140 halaman |
| v54 | Pembanding pustaka untuk temperatur 2 di Subbab 3.3.4 (D42); 139 halaman |
| v53 | Dasar penetapan bobot KD dan temperatur (3.3.4, 5.1, 6.6.3; D41); 139 halaman |
| v52 | Format sesuai Panduan FILKOM: nomor persamaan, tabel terpotong dan "(lanjutan)", rujukan Lampiran E dan F, keterangan gambar Bab 6, abstrak, nomor halaman (D40); 139 halaman |
| v51 | Audit penguji: jalur evaluasi kamera OP3 diselaraskan, alasan keterbatasan kamera disatukan, penyebab CPU, `dis`, riwayat *teacher* (D39), perbaikan kecil, Gambar 3.1 dan 5.10; 140 halaman |
| v50 | Tabel 5.2 kolom `results.csv` dan Tabel 6.3 *epoch* terbaik 3 metode x 3 *seed*; nomor tabel 5.3 dan 6.4 sampai 6.22 bergeser; 138 halaman |
| v49 | Perbaikan hasil baca ulang kata per kata v48; 136 halaman |
| v48 | Baris sumber Gambar 4.1 dan 4.4 (via Brilliant, 2024) dihapus; sitasi teks tetap (D38); 136 halaman |
| v47 | Perbaikan audit v46: abstrak, kesimpulan, 6.2.4, sistematika, empat istilah (D37); 136 halaman |
| v46 | Saran penguji: Bab 1 diringkas, rumusan suku distilasi ke Subbab 5.1.2.2 (Persamaan 5.1 sampai 5.6), Lampiran F jalur evaluasi dan kepekaan label, keterbatasan di 6.8, kesimpulan dipadatkan (D36); 136 halaman |
| v45 | Abstract miring, Lampiran E Kode Program (D35); 136 halaman |
| v44 | Sumber karya sendiri dihapus, perujukan sekunder, PENGESAHAN, widow/orphan, ukuran huruf tabel, sistematika (D34); 134 halaman |
| v43 | KRSBIH dan lapangan, panel belakang NUC12WSHi5, subbab U2D2, tabel servo diperluas (D33); 137 halaman |
| v42 | Sumber gambar dokumentasi penulis dan Brilliant (2024) dihapus, gambar Roboflow dan skema pengendali utama serta sub-controller ditambahkan (D32); 133 halaman |
| v41 | Subbab 6.7 perbandingan teacher dan KD hibrida (Tabel 6.23, Gambar 6.31 dan 6.32), D31; 130 halaman |
| v40 | Lampiran E dan kode T-nn dihapus dari naskah, tanpa "(lanjutan)", saran KD hibrida dengan QAT (D30); 127 halaman |
| v39 | Audit cetak: tata letak gambar dan baris sumber, Tabel 6.19, label "KD hibrida penuh", CPU dan RSS dipisah (30 gambar Bab 6), karakter tak terlihat dihapus, gambar maksimal 14 cm; 132 halaman |
| v38 | Grafik Bab 6 600 dpi dengan sumbu diperbesar, *box plot* atau *dot plot* satu grafik per gambar (29 gambar Bab 6); perbaikan audit format dan kebahasaan; 134 halaman |
| v37 | Atas masukan dosen: lima *box plot* satu metrik per gambar (Gambar 6.4, 6.5, 6.11 sampai 6.13) menggantikan dua grafik batang TEST, sehingga nomor gambar Bab 6 sesudahnya bergeser; CPU skala 0 sampai 100% kapasitas 16 CPU logis pada Subbab 3.3.5, 6.5, 7.1, Tabel 6.20, 6.21, C.1, Gambar 6.23, 6.24; baris sumber pada 48 tabel dan gambar; Lampiran E jejak data; rujukan Tukey (1977) dan psutil (69 entri) |
| v36 | Daftar Istilah kembali ke halaman awal (Lampiran E dihapus, lima istilah baru); abstrak dirapikan (Indonesia 280 kata, Inggris 298 kata); penanda `[PERLU DICEK]` 5.2.1.2 dihapus; Gambar 2.1 foto OP3 tampak depan; "Sumber: dokumentasi penulis" pada lima foto |

Di luar naskah:

- Repositori: D28 dicatat; catatan *memory* 26 November dirapikan dan dilengkapi audit 100 *frame* video *teacher*; catatan pekerjaan tersisa diperbarui setelah v36; 96 MB berkas sementara git dibersihkan dengan `git prune`.
- Deck Canva: slide perbedaan cara kerja keempat model ditambahkan sesudah slide "Terima Kasih".

## 5. What failed + why

| Masalah | Penyebab | Penanganan |
|---|---|---|
| PDF sempat dibuat dari DOCX lama | Berkas yang baru disalin ke folder keluaran belum terbaca saat dikirim ke laptop | Tunggu sekitar 8 detik sebelum mengirim, lalu cek ukuran atau waktu berkas di laptop |
| `git fetch` menggantung dan meninggalkan 96 MB `tmp_pack_*` | Unduhan sekitar 35 MB video berjalan lambat (sekitar 234 KiB/s) dan proses dihentikan paksa | Jalankan fetch di latar belakang dan pantau kemajuannya; sisa dibersihkan dengan `git prune --expire=now` |
| Penggantian istilah v28 sempat tidak menyentuh lampiran, "Menerbitkan", dan "penerbitan" | Aturan awalnya terlalu sempit (huruf besar, imbuhan pe-an, cakupan paragraf) | Cakupan diperluas ke semua paragraf kecuali Daftar Referensi; v28 dibangun ulang dan v33 menambal "penerbitan" |
| Skrip konversi Markdown gagal mengenali Lampiran E | Huruf lampiran ditulis tetap "ABCD" | Diubah menjadi berbasis indeks; komentar diperbarui pada v36 |
| Tabel C.1 sempat menambah halaman; `tblCellMar` membuat DOCX tidak valid | Kolom terlalu sempit; urutan elemen XML salah | Lebar kolom diatur ulang; `tblCellMar` disisipkan sebelum `tblLook` |
| Tabel 6.1 kolom ID terpotong pada v31 | Kolom ID ikut dipersempit saat kolom Status dilebarkan | Lebar kolom diatur ulang menjadi 1050, 1450, 1900, 2427, 1100 |
| Huruf Gambar 5.1 baru sekitar 7,4 pt saat tercetak (target 8 pt) | Tata letak Graphviz tidak dapat dipersempit lagi tanpa menyusun ulang diagram | Dibiarkan; masih jauh lebih terbaca daripada sebelumnya (sekitar 5 pt) |
| Rujukan Gholami et al. tetap pracetak | Versi bab buku tidak dapat diakses publik | Tetap memakai arXiv; versi terbit Kronauer et al. juga tidak ditemukan. Total pracetak delapan dari 67 |
| Video *teacher* berjalan menampilkan kotak robot sangat besar tanpa label di 92 dari 100 *frame*, dan gawang tanpa kotak di 19 *frame* | Kemungkinan deteksi palsu; label tidak tergambar karena kotak menempel di tepi atas citra (cacat visualisasi *preview*) | Dicatat di *memory* 26 November; tidak dipakai sebagai bukti di naskah |
| `device_bash` tidak tersedia di laptop ini; API GitHub tidak dapat diakses dari lingkungan cloud | Batas lingkungan | Perintah laptop lewat Desktop Commander (PowerShell); git dijalankan di laptop |
| Hash PNG grafik deck 29 November tidak akan cocok bila dibuat ulang di laptop | Font Inter tidak terpasang di laptop | Data sama; hanya hash yang berbeda (lihat log 29 November) |

## 6. Next step

1. Saat penulis mengirim isian (tanggal ujian, dua tanggal tanda tangan, delapan isian prakata), masukkan sebagai versi berikutnya, pastikan tidak ada penanda `[...]` tersisa, ekspor PDF, dan perbarui repositori **tanpa** menyalin nama ke Markdown publik.
2. Tunggu jawaban penulis soal huruf baris judul lima tabel Kode Program. Bila disetujui, samakan hurufnya dengan tabel lain; isi kode tetap *monospace*.
3. Sarankan penulis menyalin log *runtime* mentah lengkap (`runs/op3_pytorch/20261102_eq_*.csv` dan sejenisnya) serta prediksi, citra, dan label Set Kamera 1 dan 2 dari komputer robot ke laptop atau *flashdisk* sebelum sidang. Data ini tidak ada di laptop maupun di git; *hash*-nya tercatat di T36 dan manifest T43.
4. Simpan salinan kedua bobot *teacher* di drive pribadi.
5. Penyajian CPU sudah diubah pada v37 (D29). Bila ada permintaan baru, sumbernya `cpu_ringkasan_16_cpu_logis.csv` dan `v37_tambal.py`.
6. Persiapan sidang, jawaban yang perlu disiapkan:
   - Alasan *predict path* sebagai jalur utama kamera OP3 dan bahwa arah dua perbandingan utama sama di kedua jalur.
   - Alasan tidak ada selang kepercayaan (tiga *seed* dan tiga *repetition*).
   - Arti CPU 1.300%: jumlah pemakaian semua *thread* per satu CPU logis, setara 13 dari 16 CPU logis atau sekitar 81% kapasitas.
   - Asal setiap angka: Lampiran E dan `scripts/cek_angka_naskah.py`.
   - Delapan rujukan pracetak (dua di antaranya sumber asli metode: Hinton et al. 2015 dan Aharon et al. 2022).
   - Kelemahan video *teacher* berjalan bila video dipakai untuk demo.
