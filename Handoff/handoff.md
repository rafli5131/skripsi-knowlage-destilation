# Handoff naskah skripsi KD OP3

Diperbarui 1 Desember 2026. Dokumen ini untuk melanjutkan pekerjaan naskah tanpa membaca ulang seluruh riwayat. Repositori ini publik: jangan menulis data pribadi (nama lengkap, NIM, NIK, email) di sini.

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

- **Naskah terbaru: `Skripsi_KD_OP3_v36`** (27 November 2026), 117 halaman, DOCX lolos validasi, tidak ada judul subbab tertinggal di dasar halaman.
- Isi, teori, struktur, sitasi (67 entri, semuanya dikutip), penomoran 88 gambar/tabel/kode, dan kebahasaan sudah diperiksa menyeluruh pada v35 sampai v36.
- Keputusan yang sudah final:
  - D25: empat rumusan masalah dan KF-03 (disetujui lisan 25 November).
  - D28: untuk citra kamera OP3, jalur evaluasi utama adalah *predict path*; *validator path* sebagai pembanding (disetujui 27 November). TEST tetap *validator path*.
- Yang masih terbuka:
  - Isian penulis: tanggal ujian, dua "Malang, [tanggal]", dan delapan `[DIISI PENULIS: ...]` di prakata. Penulis meminta ini dibiarkan dulu sampai ia memberi isiannya.
  - Usulan yang belum dijawab penulis: menyamakan huruf baris judul lima tabel Kode Program (sekarang Times New Roman) dengan huruf tabel lain.
  - Penyajian CPU (RM4) sudah memakai dua bentuk (persen satu CPU logis dan persen 16 CPU logis); diubah hanya bila pembimbing meminta.
- Repositori: `main` sinkron dengan `origin/main` pada commit `0b0c291` (30 November). Commit `9f38d51` (29 November) menambah grafik deck progres tanpa mengubah naskah.
- Deck Canva progres versi singkat: 36 slide (per log 29 November). Tautannya privat dan tidak dicantumkan di sini.
- Video dokumentasi keempat model (diam dan berjalan) ada di `dokumentasi/2026-11-25/` dan `dokumentasi/2026-11-26/`. Ini dokumentasi, bukan benchmark.

## 3. Active files dan folder

Naskah dan pembangunnya (laptop):

| Lokasi | Isi |
|---|---|
| `E:\Kuliah\Thesis\Laporan\Skripsi\Skripsi_KD_OP3_v36.docx` dan `.pdf` | Naskah terbaru |
| `E:\Kuliah\Thesis\Laporan\Skripsi\CATATAN_SUNTING_vNN.md` | Catatan perubahan setiap versi (v1 sampai v36) |
| `E:\Kuliah\Thesis\Laporan\Skripsi\AUDIT_KATA_v34.md` | Daftar kalimat untuk audit kata (bagian "titik mengambang" tidak berlaku sejak v35) |
| `E:\Kuliah\Thesis\Laporan\Skripsi\CEK_KBBI.md` | Hasil pengecekan KBBI VI Daring |
| `E:\Kuliah\Thesis\Laporan\Skripsi\kerja\sumber_naskah_v36.zip` | **Sumber pembangun naskah**: `bangun.py`, `lib_docx.py`, `konten_bab4_5.py`, `konten_bab6_7.py`, `abstrak_v2.py`, `refs_v15.py`, `lampiran_data.py`, `fig/`, `grafik/`, `proposal.docx`, `template.docx`, beserta cadangan versi lama |
| `E:\Kuliah\Thesis\Laporan\Skripsi\kerja\Skripsi_KD_OP3_vNN_mentah.docx` | Keluaran mentah sebelum field diperbarui |
| `E:\Kuliah\Thesis\Laporan\Proposal\kerja_proposal_kd\skrip\perbarui_field.ps1` dan `ekspor_pdf.ps1` | Memperbarui field Word (daftar isi, nomor) dan mengekspor PDF |
| `E:\Kuliah\Thesis\Paper\` | PDF rujukan, termasuk Hoefler dan Belli (2015), Reddi et al. (2020), Saltık et al. (ICCVW 2025), Sabaghian et al. (arXiv v3) |
| `E:\Kuliah\Thesis\Dokumentasi\` | Foto dokumentasi sumber Gambar 2.1, 4.3, 5.12, 5.16 |
| `E:\Kuliah\Thesis\PanduanSkripsiFilkom-v3.0.pdf` | Panduan format |

Repositori (`E:\Kuliah\Thesis\Kode program\skripsi-knowlage-destilation\`):

| Lokasi | Isi |
|---|---|
| `laporan/draf-7-bab/` | Salinan Markdown naskah v36 (data pribadi disamarkan) |
| `laporan/alat/konversi_naskah_ke_markdown.py` | Pengubah naskah ke Markdown |
| `docs/DECISIONS.md` | Catatan keputusan D1 sampai D28 |
| `dokumentasi/2026-11-25/LOG_PROGRES_SKRIPSI.md` | Riwayat naskah v1 sampai v36 dan pekerjaan tersisa |
| `dokumentasi/2026-11-26/`, `dokumentasi/2026-11-29/` | Log video dokumentasi dan grafik deck |
| `memory/2026-11-25-naskah-skripsi-v20.md` | Ringkasan status naskah |
| `bukti_kebutuhan/log/run_live_24/` | Log per *frame* 24 *run runtime* (sumber Tabel C.1, 6.17, 6.18, 6.20) |
| `analisis_performa/tabel/` | Tabel T01 sampai T45 (T36/T37 *runtime*, T38 Set Kamera 1, T43 Set Kamera 2, T44 jalur evaluasi) |
| `README.md`, `agent.md`, `dokumentasi/INDEKS.md` | Status dan indeks |

Alur membangun versi baru:

1. Ekstrak `sumber_naskah_vNN.zip`, ubah sumber, naikkan nama keluaran di akhir `bangun.py` (`Skripsi_KD_OP3_vNN.docx`), lalu jalankan `python3 bangun.py`.
2. Validasi DOCX, salin ke `Laporan\Skripsi\kerja\Skripsi_KD_OP3_vNN_mentah.docx`.
3. Di laptop: salin ke `Laporan\Skripsi\Skripsi_KD_OP3_vNN.docx`, jalankan `perbarui_field.ps1 -Berkas ...`, lalu `ekspor_pdf.ps1 -Masukan ... -Keluaran ...pdf`, lalu hapus berkas `*.pid`.
4. Periksa PDF (jumlah halaman, judul subbab tertinggal, tampilan halaman yang diubah), tulis `CATATAN_SUNTING_vNN.md`, buat `sumber_naskah_vNN.zip`.
5. Sinkronkan repositori: regenerasi Markdown dengan `konversi_naskah_ke_markdown.py`, naikkan versi di README, agent.md, INDEKS, log 25 November, README draf, memory; periksa tidak ada data pribadi; commit dan push langsung ke `main` dengan baris atribusi.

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

1. Saat penulis mengirim isian (tanggal ujian, dua tanggal tanda tangan, delapan isian prakata), masukkan sebagai v37, pastikan tidak ada penanda `[...]` tersisa, ekspor PDF, dan perbarui repositori **tanpa** menyalin nama ke Markdown publik.
2. Tunggu jawaban penulis soal huruf baris judul lima tabel Kode Program. Bila disetujui, samakan hurufnya dengan tabel lain; isi kode tetap *monospace*.
3. Sarankan penulis menyalin log *runtime* mentah lengkap (`runs/op3_pytorch/20261102_eq_*.csv` dan sejenisnya) serta prediksi, citra, dan label Set Kamera 1 dan 2 dari komputer robot ke laptop atau *flashdisk* sebelum sidang. Data ini tidak ada di laptop maupun di git; *hash*-nya tercatat di T36 dan manifest T43.
4. Simpan salinan kedua bobot *teacher* di drive pribadi.
5. Bila pembimbing meminta bentuk lain untuk penyajian CPU (RM4), sesuaikan Subbab 6.5 dan Tabel 6.20.
6. Persiapan sidang, jawaban yang perlu disiapkan:
   - Alasan *predict path* sebagai jalur utama kamera OP3 dan bahwa arah dua perbandingan utama sama di kedua jalur.
   - Alasan tidak ada selang kepercayaan (tiga *seed* dan tiga *repetition*).
   - Delapan rujukan pracetak (dua di antaranya sumber asli metode: Hinton et al. 2015 dan Aharon et al. 2022).
   - Kelemahan video *teacher* berjalan bila video dipakai untuk demo.
