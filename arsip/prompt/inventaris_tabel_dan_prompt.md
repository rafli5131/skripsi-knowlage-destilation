# Inventaris prompt dan tabel skripsi

> Prompt terbaru (30 Desember 2026): [uji tambahan OP3 dengan beberapa checkpoint](PROMPT_UJI_TAMBAHAN_BEBERAPA_CHECKPOINT_OP3_2026-12-30.md), menindaklanjuti catatan sidang. Status: belum dijalankan; checkpoint yang diuji adalah tiga seed pelatihan (42, 1337, 2025), bukan antar-epoch.

> **12 November 2026:** [Grafik runtime](../../dokumentasi/model/README.md) dan [draf tujuh bab](../../laporan/draf-7-bab/README.md) tersedia. Status sebelumnya di bawah adalah arsip; rencana T43 dibahas terpisah.

> Bahan hasil terbaru: [draf terpadu Bab IV–V](../../laporan/draf-bab-iv-v/DRAF_TERPADU_T38_T42.md) dan [arsip draf](../../laporan/draf-bab-iv-v/README.md). Penomoran akhir mengikuti pedoman kampus.

> Prompt terbaru untuk robot (11 November 2026): [grafik garis runtime OP3](PROMPT_GRAFIK_RUNTIME_OP3_GARIS_KONTINU_2026-11-11.md), lalu [evaluasi set frame baru](PROMPT_EVALUASI_SET_FRAME_BARU_OP3_2026-11-11.md).

> Prompt terbaru: [audit celah skripsi](PROMPT_AUDIT_CELAH_SKRIPSI_KD_OP3_2026-11-09.md) dan [perbaikan Bab I–III serta penyelesaian draf](PROMPT_PERBAIKAN_BAB_1-3_DAN_LANJUTAN_SKRIPSI_KD_OP3_2026-11-09.md).

> Pembaruan 9 November 2026: [T42 server2](../../analisis_performa/tabel/T42_ablasi_teacher_yolo11s_val.md) selesai untuk dua teacher dan enam student; status T42 sebelumnya di bawah adalah historis. Lihat [audit teacher](../../analisis_performa/lab_server/audit_teacher_t42_LTOW7Xw5.json).

> Pembaruan 5 November 2026: [T38 empat model pada 260 frame OP3](../../analisis_performa/tabel/T38_akurasi_op3_empat_model_260.md) selesai secara offline. Catatan yang menyebut T38 belum dijalankan di bawah adalah status historis.

> Prompt terbaru penyusunan hasil: [Bab IV–V V3, 3 November](PROMPT_BAB_IV_V_HASIL_KD_OP3_V3_2026-11-03.md). Prompt lama merupakan riwayat dan dapat memuat status pengujian yang belum diperbarui.

> Keputusan terbaru: [pengguna menerima 24 run untuk analisis deskriptif](../../dokumentasi/2026-11-03/percobaan-36-audit-runtime-24-run/KEPUTUSAN_PENGGUNA.md) dengan keterbatasan audit; persetujuan pembimbing belum dicatat.

> Pembaruan terbaru: [audit 24 run, T36/T37 dan batas protokol](../../dokumentasi/2026-11-03/percobaan-36-audit-runtime-24-run/README_ID.md); seluruh cek log/telemetry lulus, pengesahan kesetaraan fisik masih terbuka. Status terdahulu di bawah merupakan snapshot historis.

> Arsip progres: [pengganti KD murni berjalan ulangan 3](../../dokumentasi/2026-11-03/percobaan-35-kd-murni-berjalan-3-ulangan/04-kd-murni/walk-u3-ulang1/README_ID.md) lulus cek otomatis; 24/24 slot aktif lulus cek otomatis. Audit protokol akhir masih terbuka; status di bawah adalah snapshot sebelumnya.

> Arsip progres: [KD murni berjalan tiga ulangan](../../dokumentasi/2026-11-03/percobaan-35-kd-murni-berjalan-3-ulangan/README_ID.md) selesai; 24/24 slot terukur, 23 lulus cek otomatis dan satu perlu audit. Status sebelumnya di bawah merupakan snapshot historis.

> Arsip progres: [KD murni idle tiga ulangan](../../dokumentasi/2026-11-03/percobaan-34-kd-murni-idle-3-ulangan/README_ID.md) selesai; kampanye 21/24 slot. Status sebelumnya di bawah adalah snapshot historis.

> Arsip progres: [Supervised berjalan tiga ulangan](../../dokumentasi/2026-11-03/percobaan-33-supervised-berjalan-3-ulangan/README_ID.md) selesai; kampanye 18/24 slot. Status di bawah merupakan snapshot sebelumnya.

> Arsip progres: [Supervised idle tiga ulangan](../../dokumentasi/2026-11-03/percobaan-32-supervised-idle-3-ulangan/README_ID.md) selesai; kampanye 15/24 slot. Pernyataan 12/24 di bawah adalah snapshot sebelumnya.

Pembaruan: 3 November 2026. Eksperimen mencakup **KD murni teacher-only** dan **KD Hybrid full**; student supervised menjadi kontrol. T35 merangkum waktu training dan sesi TEST sebagai informasi pendukung. T41 mengonfirmasi S2 pada tiga seed tetapi tidak memilihnya sebagai pengganti Hybrid full. Uji live OP3 setara (empat model termasuk teacher, idle dan berjalan, tiga ulangan) telah mengukur **12/24 slot**; [12 slot Supervised/KD murni belum diukur](../../dokumentasi/2026-11-03/percobaan-31-kd-hybrid-berjalan-3-ulangan/README_ID.md). T36/T37/T38 belum final. Prompt adalah instruksi kerja; angka dan klaim penelitian harus tetap ditelusuri ke artefak dan tabel hasil.

Inventaris terdahulu mengacu pada proyek YOLO11 QAT/OpenVINO yang berbeda; rujukan aktif adalah tabel T01–T35 di repository ini.

## Temukan hasil tabel

| Kelompok | Isi | Indeks hasil | Status saat ini |
| --- | --- | --- | --- |
| Lab/server T01–T14 | Spesifikasi model, training, VAL, TEST terkunci, dan benchmark server | [Indeks lab/server](../../analisis_performa/lab_server/README.md) | T01–T14 lengkap dalam scope sumbernya; T04 memuat pilot `pure_weighted` satu seed dan tiga baseline. T12/T13 memakai tiga model perwakilan. |
| KD Hybrid T28–T33 | VAL dan TEST tiga seed berpasangan, benchmark L40, serta pelatihan Hybrid | [Laporan TEST Hybrid](../../analisis_performa/lab_server/HASIL_KD_HYBRID_TEST_2026-10-22.md) | Selesai untuk scope lab/server; tidak mengukur kamera OP3 |
| Diagnosis dan penyaringan KD jalur tengah T39–T42 | Audit VAL, delapan konfigurasi `hybrid_v2`, konfirmasi S2 dan ablasi teacher | [T39](../../analisis_performa/tabel/T39_diagnosis_objektif_kd.md) · [T40](../../analisis_performa/tabel/T40_penyaringan_hybrid_v2_val_s1_s8.md) · [T41](../../analisis_performa/tabel/T41_konfirmasi_hybrid_v2_val.md) · [T42](../../analisis_performa/tabel/T42_ablasi_teacher_yolo11s_val.md) | S2 tidak lolos aturan penggantian, Hybrid full tetap utama. T42 server2 selesai untuk dua teacher dan enam student; T43 tidak diperlukan selama model utama tidak berubah. |
| Waktu training dan pengujian T35 | Durasi per run training dan durasi dua sesi TEST multi-model | [T35](../../analisis_performa/tabel/T35_waktu_training_dan_pengujian.md) | Durasi TEST per checkpoint belum tercatat; latensi inferensi per gambar ada di T32 |
| ROBOTIS OP3 T15–T27 dan T34 | Runtime kamera, latensi, FPS, CPU/RAM, tracking, dan akurasi frame berlabel | [Indeks umum](../../analisis_performa/INDEKS.md) | T19/T26 mencakup run historis sebelum uji setara 2 November; T34 membandingkan Hybrid dan Supervised seed 1337 pada frame identik. Fixed-frame OP3 T16, sapuan thread T17, termal T21, kamera-only T22, dan preview terisolasi T24 masih memiliki celah yang tercatat. |
| Uji live T36/T37 | Empat model, idle/berjalan, tiga ulangan per pasangan | [T36](../../analisis_performa/tabel/T36_runtime_live_setara_per_run.md) · [T37](../../analisis_performa/tabel/T37_runtime_live_setara_ringkasan.md) | 24/24 slot aktif lulus pemeriksaan otomatis yang dicatat; interpretasi sesuai [audit](../../dokumentasi/2026-11-03/percobaan-36-audit-runtime-24-run/README_ID.md). |

Tabel bernomor tetap tersimpan berpasangan sebagai CSV dan Markdown di [`analisis_performa/tabel/`](../../analisis_performa/tabel/). Rincian interval bootstrap tiap checkpoint melengkapi T05 di [folder lab/server](../../analisis_performa/lab_server/interval_bootstrap_per_model.md).

## Pilih prompt sesuai pekerjaan

| Prompt | Kegunaan | Hasil atau langkah terkait |
| --- | --- | --- |
| [Preview deteksi dan rekam layar SSH-X OP3](PROMPT_PREVIEW_DETEKSI_REKAM_LAYAR_SSH_X_OP3_2026-11-25.md) | Membuka preview model yang dipilih, lalu merekam jendela setelah operator siap | Dokumentasi lokal dengan video, screenshot, manifest, dan klip 10 detik opsional; tanpa perintah motor dan bukan benchmark |
| [Pelengkap log OP3](PROMPT_PELENGKAP_LOG_OP3_2026-11-23.md) | Ekstraksi log jendela 15 run live, manifest capture T38/T43 (metadata saja), dan catatan training teacher ke `log_op3_pelengkap/` | Dijalankan dari laptop melalui SSH ke OP3; robot hanya dibaca; hash log mentah wajib cocok dengan T36; tanpa gambar, label, prediksi, atau bobot |
| [Sesi OP3 offline jalur tunggal dan runtime](PROMPT_SESI_OP3_OFFLINE_JALUR_TUNGGAL_DAN_RUNTIME_2026-11-13.md) | T44 jalur tunggal T38/T43 dan T45 rincian latensi serta CPU | Selesai 16 November |
| [Verifikasi jalur TEST di server](PROMPT_VERIFIKASI_JALUR_TEST_SERVER_2026-11-13.md) | Perbandingan `model.val` dan `model.predict` pada TEST | Selesai 13 dan 16 November (D23, D24) |
| [Uji sensitivitas T43](PROMPT_T43_UJI_SENSITIVITAS_2026-11-12.md) | Sapuan confidence pada 260 frame T43, peninjau kedua, dan konvensi kotak alternatif pada 52 frame sampel | Offline di robot, tanpa perintah gerak; butuh satu peninjau tambahan untuk bagian B. Dasar D21. |
| [Evaluasi set frame OP3 baru](PROMPT_EVALUASI_SET_FRAME_BARU_OP3_2026-11-11.md) | Rekam, pra-label terkendali, tinjau, audit label buta 20%, dan evaluasi empat checkpoint beku pada set frame baru (usulan T43) | Dasar D19; dijalankan di robot setelah prompt grafik runtime; frame dan label tetap lokal kecuali diizinkan. |
| [Grafik garis runtime OP3](PROMPT_GRAFIK_RUNTIME_OP3_GARIS_KONTINU_2026-11-11.md) | Membuat grafik garis latensi, FPS, CPU, dan RSS per model dan gabungan dari 24 log run aktif T36 | Dijalankan di robot; hanya membaca log, tanpa perintah servo atau kamera. Grafik akurasi per epoch dan sapuan confidence sudah ada di [`dokumentasi/model/`](../../dokumentasi/model/README.md). |
| [Audit celah skripsi](PROMPT_AUDIT_CELAH_SKRIPSI_KD_OP3_2026-11-09.md) | Audit rumusan masalah, data, hasil, bukti, sitasi dan status berkas | Prompt audit terbaru; tidak memerlukan robot aktif. |
| [Perbaikan Bab I–III dan draf skripsi lengkap](PROMPT_PERBAIKAN_BAB_1-3_DAN_LANJUTAN_SKRIPSI_KD_OP3_2026-11-09.md) | Revisi naskah awal dan lanjutkan bab yang diwajibkan pedoman | Prompt penulisan terbaru; validasi template dan sumber yang tersedia. |
| [Tes robot setelah audit server 30 Oktober](PROMPT_TES_ROBOT_OP3_2026-10-30.md) | Panduan audit environment dan checkpoint, pemeriksaan fungsi, 24 run T36/T37, set akurasi baru, serta arsip/memory/log | Mempertahankan model D16; durasi node 75 detik dan jendela analisis 60 detik. Pengukuran OP3 setara sudah dimulai; lihat [percobaan 30](../../dokumentasi/2026-11-02/percobaan-30-uji-live-setara-empat-model/README_ID.md). |
| [Proposal Bab 1 sampai 3 sesuai template dan Panduan FILKOM](PROMPT_PROPOSAL_BAB_1-3_TEMPLATE_FILKOM.md) | Menyusun proposal `.docx` Bab 1 sampai 3, Daftar Referensi, dan bagian awal mengikuti Template-ProposalSkripsi-v3.0 dan Panduan v3.0 (RPC implementatif-pengembangan, struktur skripsi tujuh bab), melanjutkan hasil TH-0 | Prompt aktif untuk proposal; mulai dari TH-1 |
| [Proposal Bab I–III KD OP3 V2 (arsip)](PROMPT_PROPOSAL_BAB_I-III_KD_OP3_V2.md) | Versi 22 Oktober | Digantikan prompt template FILKOM; jangan gunakan untuk draf baru. |
| [Perbaikan objektif KD jalur tengah](PROMPT_PERBAIKAN_KD_JALUR_TENGAH.md) | Server lab: diagnosis objektif KD hibrida, mode baru `hybrid_v2` (KL-DFL, bobot foreground kotak, penyetelan di VAL), konfirmasi tiga seed, ablasi teacher YOLO11s ke student t di VAL saja, aturan seleksi terkunci sebelum training, serah terima model final ke uji live | T39–T42 selesai dalam lingkupnya; Hybrid full tetap model KD utama. T42 memakai [protokol tersendiri](../../docs/PROTOKOL_T42_ABLASI_TEACHER_2026-10-24.md). T43 tidak diperlukan selama model final tetap Hybrid full. |
| [Serah terima uji robot OP3 setelah konfirmasi KD](PROMPT_UJI_ROBOT_OP3_SETELAH_KONFIRMASI_KD_2026-10-24.md) | Acuan serah terima 24 Oktober untuk audit, monitor tiga kelas dengan Hybrid full, uji live empat model secara setara, dan set frame OP3 baru yang ditinjau Bhre | Audit/pengukuran live telah dimulai pada [percobaan 30](../../dokumentasi/2026-11-02/percobaan-30-uji-live-setara-empat-model/README_ID.md); set frame baru lintas adegan belum ada. Rincian benchmark ada pada prompt uji live di bawah. |
| [Uji ulang live OP3 setara dengan teacher](PROMPT_UJI_ULANG_LIVE_SETARA_OP3_DENGAN_TEACHER.md) | Pengujian empat model idle/berjalan dan evaluasi retrospektif frame kamera | 24 slot aktif dan T36–T38 tersedia; urutan aktual berupa blok lintas hari, dengan batas pada [audit](../../dokumentasi/2026-11-03/percobaan-36-audit-runtime-24-run/README_ID.md). |
| [Bab IV–V hasil KD V2: uji live OP3 sebagai pengujian akhir](PROMPT_BAB_IV_V_HASIL_KD_OP3_V2.md) | Menulis draf baru Bab IV dan V yang menjawab lima rumusan masalah | Versi sebelumnya; gunakan [V3](PROMPT_BAB_IV_V_HASIL_KD_OP3_V3_2026-11-03.md) dengan sumber T38 dan T42 terkini. |
| [Bab IV–V hasil KD versi 23 Oktober (arsip)](PROMPT_BAB_IV_V_HASIL_KD_OP3_2026-10-23.md) | Versi lama yang berfokus pada waktu training/TEST | Digantikan V2; jangan gunakan untuk draf baru. |
| [Prompt proposal versi awal (arsip)](PROMPT_PROPOSAL_BAB_I-III_KD_OP3.md) | Riwayat prompt fokus pure KD sebelum hasil Hybrid OP3 | Digantikan V2; jangan gunakan untuk proposal terkini. |
| [Tabel lab/server KD](PROMPT_TABEL_LAB_SERVER_KD.md) | Menyusun T01–T14 dari artefak training, VAL, TEST terkunci, dan benchmark server | Sudah dipakai untuk kurasi [T01–T14](../../analisis_performa/lab_server/README.md) pada 20 Oktober 2026 |
| [Tabel ROBOTIS OP3 KD](PROMPT_TABEL_ROBOT_OP3_KD.md) | Menyusun T15–T27 dari log robot yang sudah ada | Dipakai saat pembaruan tabel runtime robot, tanpa menjalankan perangkat |
| [Percobaan KD Hybrid di OP3](PROMPT_PERCOBAAN_KD_HYBRID_DI_ROBOT_OP3.md) | Panduan kandidat Hybrid seed 1337: prasyarat runtime, live tracking, capture, sesi performa, dan evaluasi frame berlabel | Hasil runtime Hybrid tersedia pada dokumentasi percobaan 18–21; gunakan laporan hasil untuk status terkini |
| [Evaluasi eksternal OP3 — Jalur Pertama](PROMPT_EVALUASI_EKSTERNAL_OP3_JALUR_1.md) | Protokol evaluasi baru yang membandingkan Hybrid seed 1337 dan supervised seed 1337 pada frame dengan label berbantuan auto-label yang ditinjau Bhre, serta benchmark runtime idle/berjalan | Untuk sesi OP3 baru; tidak menggantikan atau membersihkan hasil TEST Advance Vision dan T27 eksploratif |
| [Uji live kamera dan tracking OP3](PROMPT_UJI_LIVE_KAMERA_TRACKING_OP3.md) | Panduan pemeriksaan kamera, kelas, dan ID tracking pada perangkat | Hasil uji harus dicatat sebagai observasi runtime, bukan mAP kamera |
| [Monitor dan rekam OP3 bersamaan](PROMPT_MONITOR_DAN_REKAM_KAMERA_OP3_BERSAMAAN.md) | Deteksi/ID live di jendela sambil merekam frame mentah dari topic kamera yang sama | Pra-label setelah capture; log sesi gabungan bukan benchmark |
| [Kumpul frame dan label kamera OP3](PROMPT_KUMPUL_FRAME_DAN_LABEL_OP3.md) | Pengambilan frame mentah dan pra-label otomatis untuk ditinjau manusia | Gambar dan label draf di `data/op3_camera_eval/sessions/<session_id>/`; mAP menunggu label final |
| [Perbaikan kode dan analisis performa](PROMPT_PERBAIKAN_KODE_DAN_ANALISIS_PERFORMA.md) | Peta fase riset, aturan protokol, dan titik henti | Baca keputusan terkunci di [`docs/DECISIONS.md`](../../docs/DECISIONS.md) |
| [Implementasi robot OP3](PROMPT_IMPLEMENTASI_ROBOT_OP3.md) | Rancangan awal node inferensi PyTorch pada OP3 | Runtime terkini ada di [`OP3_PYTORCH_RUNTIME.md`](../../docs/OP3_PYTORCH_RUNTIME.md) |
| [Penyusunan laporan skripsi](PROMPT_PENYUSUNAN_LAPORAN_SKRIPSI.md) | Menyusun naskah dari protokol, tabel, dan bukti | Draf hasil ada di [`DRAF_BAB_IV-V_HASIL_DAN_PEMBAHASAN.md`](../../laporan/arsip/DRAF_BAB_IV-V_HASIL_DAN_PEMBAHASAN.md) |

## Aturan penggunaan hasil

- TRAIN dipakai untuk melatih, VAL untuk memilih konfigurasi dan checkpoint, sedangkan TEST dipakai untuk evaluasi akhir. Split TEST Advance Vision sudah pernah dipakai pada eksperimen teacher dan KD murni; evaluasi Hybrid adalah lanjutan pada split yang sama. Parameter Hybrid tidak dipilih ulang berdasarkan TEST.
- Benchmark NVIDIA L40 adalah hasil server. Pengukuran kamera dan perangkat ROBOTIS OP3 dilaporkan pada kelompok tabel robot.
- Metrik deteksi kamera OP3 memerlukan frame berlabel untuk menjadi precision, recall, F1, atau mAP. Jumlah kotak dan confidence dari log live hanya observasi.
- Berkas dari proyek YOLO11 QAT/OpenVINO lain tidak digabungkan ke hasil KD ini.
