# BAB 4 REKAYASA KEBUTUHAN

> Isi berkas ini disalin dari naskah skripsi **Skripsi_KD_OP3_v63 (15 Desember 2026)**. Sumber kebenaran tetap berkas DOCX dan PDF di `E:\Kuliah\Thesis\Laporan\Skripsi\`. Gambar tidak disertakan; keterangan gambar tetap dicantumkan supaya nomor dan rujukannya dapat dicocokkan dengan PDF.

Bab ini menjabarkan kebutuhan sistem deteksi objek pada ROBOTIS OP3 yang menjadi acuan perancangan pada Bab 5 dan pengujian pada Bab 6. Kebutuhan disusun dari rumusan masalah, keterbatasan komputer *onboard* OP3, dan antarmuka ROS 2 yang dipakai robot.

## 4.1 Kajian Masalah

Robot humanoid sepak bola memerlukan informasi letak bola, gawang, dan robot lain dari kamera di tubuhnya sendiri (Fiedler, et al., 2019). Pada unit OP3 yang digunakan, seluruh pemrosesan citra dijalankan pada CPU Intel Core i5-1240P di komputer *onboard* yang juga menjalankan *gait* robot, tanpa GPU atau akselerator lain (Subbab 1.5). Lau dan Pottier (2026) hanya memperoleh 4 sampai 8 FPS untuk YOLOv9 pada OP3 bahkan setelah model dikonversi dan dikuantisasi, sehingga ukuran model menjadi batas utama bagi detektor berbasis jaringan saraf pada robot ini.

Sebelum penelitian ini, detektor yang dijalankan robot adalah YOLO11n dengan 2.590.425 parameter. Setiap tambahan waktu inferensi mengurangi jumlah *frame* yang dapat diproses dalam satu detik, sehingga informasi letak objek yang diterima perilaku robot menjadi lebih jarang, sedangkan model yang lebih kecil berisiko kehilangan akurasi. Penelitian ini memakai *student* YOLO11 skala t dengan 810.649 parameter, yaitu sekitar 31% *teacher*, lalu melatihnya dengan KD. Karena arsitektur *student* sama untuk semua varian, biaya inferensinya tidak ditentukan oleh fungsi objektif pelatihan; yang diharapkan berubah melalui KD adalah mutu deteksinya.

Dari kondisi tersebut, masalah sistem dapat diuraikan menjadi lima bagian. Pertama, model kecil harus menerima citra kamera dan mengeluarkan kelas serta kotak bola, gawang, dan robot melalui antarmuka ROS 2 yang dipakai robot (KF-01 dan KF-02). Kedua, identitas objek perlu dipertahankan antar-*frame* agar objek yang sama dapat diikuti (KF-03). Ketiga, rumusan masalah nomor 3 dan 4 menuntut data latensi, FPS, CPU, dan RAM pada kondisi diam dan berjalan, sehingga *node* deteksi wajib mencatat waktu setiap tahap dan penggunaan sumber daya pada setiap *frame* (KF-04). Keempat, operator perlu melihat hasil deteksi secara langsung tanpa membebani robot, sehingga *preview* ditampilkan di laptop (KF-05). Kelima, laju pemrosesan harus cukup untuk tugas navigasi dan interaksi objek (KNF-01).

Sistem juga memiliki batasan operasional. *Node* deteksi tidak mengendalikan gerak robot karena gerak diatur terpisah oleh op3_manager, model dipindahkan dari server ke robot sebagai berkas sehingga keasliannya perlu diperiksa sebelum dipakai, dan robot dioperasikan dari laptop melalui SSH. Kelima masalah dan batasan tersebut menjadi dasar kebutuhan fungsional, spesifikasi sistem, serta kebutuhan perangkat keras dan perangkat lunak pada subbab berikutnya.

## 4.2 Identifikasi *Stakeholder*

Pemangku kepentingan (*stakeholder*) adalah pihak yang memanfaatkan atau berkepentingan dengan hasil sistem, sedangkan aktor adalah pihak atau komponen yang berinteraksi langsung dengan sistem saat dijalankan. Keduanya disajikan pada Tabel 4.1.

**Tabel 4.1** Pemangku kepentingan dan aktor sistem

| **Nama**                     | **Jenis**                      | **Peran atau kepentingan**                                                                                                                              |
|------------------------------|--------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tim ROBOTIIK Divisi Humanoid | Pemangku kepentingan           | Memakai hasil deteksi bola, gawang, dan robot serta data kinerja sebagai dasar pemilihan model untuk OP3                                                |
| Peneliti                     | Pemangku kepentingan dan aktor | Melatih model, bertindak sebagai operator saat pengujian, dan menganalisis hasil                                                                        |
| Operator robot               | Aktor                          | Menata objek uji, menyalakan robot dan kamera, menjalankan *node* deteksi dengan parameter yang ditetapkan, serta menetapkan kondisi diam atau berjalan |
| *Node* kamera USB            | Aktor (sistem eksternal)       | Melakukan *publish* citra kamera Logitech C920 pada *topic* ROS 2                                                                                       |
| op3_manager                  | Aktor (sistem eksternal)       | Menjalankan *gait* pada kondisi berjalan                                                                                                                |
| Penampil *preview*           | Aktor (sistem eksternal)       | Menampilkan citra beranotasi di laptop melalui SSH                                                                                                      |

## 4.3 Kebutuhan Fungsional Sistem

Kebutuhan fungsional adalah kebutuhan yang berkaitan dengan perilaku sistem, yaitu fungsi, data, masukan, dan reaksi sistem terhadap masukan, sedangkan kebutuhan nonfungsional adalah atribut atau batasan pada sistem (Glinz, 2007). Kebutuhan fungsional pada penelitian ini disusun agar sistem yang diimplementasikan dapat diverifikasi sebelum pengujian akurasi dan *runtime*. Setiap kebutuhan diberi kode, rumusan, dan indikator verifikasi agar dapat ditelusuri sampai skenario pengujiannya pada Subbab 6.1. Daftar kebutuhan fungsional disajikan pada Tabel 4.2.

**Tabel 4.2** Kebutuhan fungsional

| **Kode** | **Kebutuhan**                                                                              | **Indikator verifikasi**                                                                             |
|----------|--------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| KF-01    | Sistem menerima citra kamera OP3 melalui *topic* ROS 2 dan memproses *frame* yang diterima | *Frame* masuk diproses dan *error frame* tercatat pada log                                           |
| KF-02    | Sistem mendeteksi bola, gawang, dan robot                                                  | Keluaran memuat kelas dan kotak pembatas; ketepatannya terhadap label dinilai pada pengujian akurasi |
| KF-03    | Sistem menyediakan ID pelacakan pada mode pelacakan                                        | ID tersedia pada keluaran dan kestabilannya diperiksa pada objek bergerak                            |
| KF-04    | Sistem mencatat data *runtime* setiap *frame*                                              | *Timestamp*, durasi tahap, CPU, RSS, dan *error* tersedia pada berkas CSV (*comma-separated values*) |
| KF-05    | Sistem menampilkan *preview* hasil deteksi                                                 | Kotak dan kelas tampak pada *preview*                                                                |

## 4.4 Spesifikasi Sistem

Spesifikasi sistem menjelaskan persyaratan nonfungsional yang harus dipenuhi agar kebutuhan fungsional dapat berjalan pada robot. Penelitian ini menetapkan satu kebutuhan nonfungsional yang diuji, yaitu laju pemrosesan, seperti pada Tabel 4.3. Batasan waktu dan kecepatan pemrosesan termasuk kebutuhan kinerja, yang oleh Glinz (2007) digolongkan sebagai salah satu atribut sistem. Nilai 8 FPS diambil dari batas atas rentang 4 sampai 8 FPS yang dinilai Lau dan Pottier (2026) memadai untuk tugas navigasi dan interaksi objek pada robot humanoid. Kriteria ini berlaku untuk FPS efektif rata-rata setiap *run*, bukan untuk setiap selang waktu pendek di dalam *run*.

**Tabel 4.3** Kebutuhan nonfungsional

| **Kode** | **Kebutuhan**                                              | **Kriteria**                                                                                            |
|----------|------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|
| KNF-01   | Laju pemrosesan *node* deteksi pada komputer *onboard* OP3 | FPS efektif rata-rata setiap *run*, menurut Persamaan 3.6, minimal 8 FPS pada kondisi diam dan berjalan |

Selain KNF-01, sistem dirancang dengan spesifikasi berikut agar kebutuhan fungsional dapat dipenuhi pada perangkat OP3.

1.  Karena komputer *onboard* OP3 tidak memiliki GPU diskret, inferensi dijalankan pada CPU dalam presisi FP32. *Node* deteksi menetapkan 4 *thread* operasi dan 2 *thread* antaroperasi PyTorch saat inisialisasi dengan nilai yang sama untuk semua model.

2.  Karena citra kamera cepat digantikan citra baru, *node* deteksi melakukan *subscribe* citra dengan QoS *best-effort* dan *keep-last* dengan *depth* 1, sehingga *frame* lama dilewati bila inferensi tertinggal.

3.  Karena CPU yang sama juga menjalankan *gait*, *node* deteksi hanya membaca citra dan melakukan *publish* hasil, tanpa mengirim perintah ke *servo*.

4.  Karena robot dioperasikan dari laptop, komputer *onboard* diakses melalui SSH dan *preview* ditampilkan di laptop tanpa pemrosesan deteksi di laptop.

5.  Karena model dipindahkan dari server ke robot sebagai berkas, *node* deteksi memeriksa SHA-256 *checkpoint* dan pemetaan kelas sebelum inferensi dimulai.

## 4.5 Analisis Kebutuhan Perangkat Keras dan Perangkat Lunak

Analisis kebutuhan perangkat keras dan perangkat lunak menjelaskan komponen yang dibutuhkan untuk melatih model di server, menjalankan model pada robot, dan mengoperasikan pengujian.

### 4.5.1 Kebutuhan Perangkat Keras

Tabel 4.4 merangkum perangkat keras beserta kebutuhan yang dipenuhinya. Subbab berikutnya tidak mengulang kegunaan pada tabel tersebut, tetapi menguraikan bentuk fisik, spesifikasi, dan keterkaitan setiap perangkat dengan sistem.

**Tabel 4.4** Kebutuhan perangkat keras

| **Perangkat**                                           | **Kebutuhan yang dipenuhi**                                                     |
|---------------------------------------------------------|---------------------------------------------------------------------------------|
| Robot ROBOTIS OP3                                       | Platform robot humanoid yang membawa kamera, komputer *onboard*, dan aktuator   |
| Komputer *onboard* Intel NUC dengan Intel Core i5-1240P | Menjalankan inferensi pada CPU sekaligus *gait* robot                           |
| Antarmuka U2D2                                          | Menghubungkan komputer *onboard* dengan OpenCR pada bus DYNAMIXEL               |
| *Sub-controller* OpenCR 1.0                             | Meneruskan perintah sendi ke aktuator                                           |
| 20 aktuator DYNAMIXEL XM430-W350-R                      | Menggerakkan sendi robot pada kondisi berjalan                                  |
| Kamera Logitech C920                                    | Sumber citra berukuran 640 × 480 piksel bagi *node* deteksi                     |
| Baterai LiPo empat sel 14,8 V                           | Sumber daya robot saat beroperasi tanpa kabel; tidak digunakan selama pengujian |
| Adaptor 12 V dan adaptor 19 V                           | Catu daya OpenCR dan komputer *onboard* selama pengujian                        |
| Tatakan robot                                           | Menopang badan OP3 selama *gait* di tempat untuk mengurangi beban *servo*       |
| Server laboratorium dengan GPU NVIDIA L40               | Pelatihan dan evaluasi model pada VAL dan TEST                                  |
| Laptop                                                  | Akses SSH ke OP3, penampil *preview*, dan analisis data                         |

#### 4.5.1.1 Robot ROBOTIS OP3

ROBOTIS OP3 adalah robot humanoid dengan 20 derajat kebebasan yang digerakkan aktuator DYNAMIXEL XM430-W350-R, dengan komputer Intel NUC sebagai pengendali utama dan OpenCR sebagai *sub-controller* (ROBOTIS, n.d.a). Spesifikasi bawaan OP3 disajikan pada Tabel 4.5. Pengendali utama pada unit yang dipakai dalam penelitian ini berbeda dari spesifikasi bawaan, yaitu Intel NUC12WSHi5 dengan prosesor Intel Core i5-1240P. Seri ini terbaca dari nama host humanoid-NUC12WSHi5 pada *snapshot* sistem 22 Oktober 2026.

**Tabel 4.5** Spesifikasi bawaan ROBOTIS OP3

| **Komponen**      | **Spesifikasi**                                                                 |
|-------------------|---------------------------------------------------------------------------------|
| Tinggi            | Sekitar 510 mm                                                                  |
| Berat             | Sekitar 3,5 kg tanpa penutup badan                                              |
| Derajat kebebasan | 20                                                                              |
| Aktuator          | DYNAMIXEL XM430-W350-R                                                          |
| Pengendali utama  | Intel NUC dengan prosesor Intel Core i3 dua inti, RAM DDR4 8 GB, SSD M.2 250 GB |
| *Sub-controller*  | OpenCR                                                                          |
| Kamera            | Logitech C920 HD Pro Webcam                                                     |
| Sensor            | Giroskop tiga sumbu, akselerometer tiga sumbu, dan magnetometer tiga sumbu      |
| Baterai           | LiPo tiga sel 11,1 V 3.300 mAh                                                  |

Sumber: ROBOTIS (n.d.a)

Letak 20 aktuator beserta nomor ID-nya disajikan pada Gambar 4.1. Aktuator ID 19 dan 20 berada pada leher dan kepala robot, tempat kamera dipasang.

**Gambar 4.1** Kerangka robot OP3 dan letak ID aktuator XM430-W350-R

#### 4.5.1.2 Komputer Onboard Intel NUC 12 Pro Kit NUC12WSHi5

Komputer *onboard* yang dipakai adalah Intel NUC 12 Pro Kit NUC12WSHi5, yaitu varian *tall kit* dari keluarga papan NUC12WS (ASUSTeK Computer Inc., 2024), dengan bentuk fisik seperti pada Gambar 4.2. Komputer ini menjalankan Ubuntu, ROS 2, *node* deteksi, dan op3_manager. Prosesornya adalah Intel Core i5-1240P dengan spesifikasi pada Tabel 4.6 (Intel Corporation, n.d.). Prosesor ini memiliki grafis terintegrasi, tetapi penelitian ini menjalankan inferensi pada CPU melalui PyTorch. Memori yang terbaca oleh sistem operasi pada unit yang dipakai adalah 7,33 GiB dengan sistem operasi Ubuntu 24.04.5 LTS. Pada *snapshot* sistem 22 Oktober 2026, *governor* CPU berada pada mode powersave dengan intel_pstate aktif dan *turbo* diizinkan. *Snapshot* ini menggambarkan kondisi perangkat, tetapi tidak membuktikan bahwa pengaturan tersebut tetap sama sepanjang seluruh sesi pengujian. Karena *gait* dan *node* deteksi berbagi prosesor yang sama, ukuran model menentukan sisa kapasitas CPU bagi proses lain pada robot.

**Gambar 4.2** Intel NUC 12 Pro Kit NUC12WSHi5 tampak depan

Sumber: ASUSTeK Computer Inc. (2024)

**Tabel 4.6** Spesifikasi prosesor Intel Core i5-1240P

| **Komponen**               | **Spesifikasi**                                  |
|----------------------------|--------------------------------------------------|
| Jumlah inti                | 12 (4 *Performance-core* dan 8 *Efficient-core*) |
| Jumlah *thread*            | 16                                               |
| Frekuensi *turbo* maksimum | 4,40 GHz                                         |
| *Cache*                    | 12 MB Intel Smart Cache                          |
| Daya dasar prosesor        | 28 W                                             |
| Grafis terintegrasi        | Intel Iris Xe Graphics                           |

Sumber: Intel Corporation (n.d.)

Papan NUC12WS memiliki dua soket SO-DIMM DDR4 dengan kapasitas hingga 64 GB, satu konektor M.2 22×80 PCIe Gen4 untuk SSD NVMe, LAN hingga 2,5 Gbps, Wi-Fi 6E AX211, dan masukan daya 12 sampai 20 V DC (ASUSTeK Computer Inc., 2024). Seluruh antarmuka tersebut terhubung ke prosesor, yang pada diagram blok papan disebut Intel SoC, seperti pada Gambar 4.3. Rentang masukan daya ini mencakup adaptor 19 V yang mencatu komputer *onboard* selama pengujian (Subbab 4.5.1.7). Konektor pada panel belakang disajikan pada Gambar 4.4 dan Tabel 4.7, sedangkan panel depan menyediakan dua *port* USB 3.2 Gen 2, *jack headset* 3,5 mm, dan tombol daya (ASUSTeK Computer Inc., 2024). Pada unit yang dipakai, kamera dan U2D2 terhubung ke *port* USB komputer *onboard* (Gambar 5.6).

**Gambar 4.3** Diagram blok papan NUC12WS dengan prosesor Intel Core i5-1240P (Intel SoC)

Sumber: ASUSTeK Computer Inc. (2024)

**Gambar 4.4** Konektor panel belakang Intel NUC12WSHi5

Sumber: ASUSTeK Computer Inc. (2024)

**Tabel 4.7** Konektor panel belakang Intel NUC12WSHi5

| **Bagian** | **Konektor**                             |
|------------|------------------------------------------|
| A          | *Jack* masukan daya 12 sampai 20 V DC    |
| B          | HDMI 2.0b *port* 1                       |
| C          | Konektor LAN                             |
| D          | USB 3.2 Gen 2 (biru) dan USB 2.0 (hitam) |
| E          | HDMI 2.0b *port* 2                       |
| F          | Thunderbolt *port* 2                     |
| G          | Thunderbolt *port* 1                     |

Sumber: ASUSTeK Computer Inc. (2024)

#### 4.5.1.3 Antarmuka U2D2

**Gambar 4.5** Tata letak U2D2 dengan *port* USB Micro-B

Sumber: ROBOTIS (n.d.d)

U2D2 adalah pengubah komunikasi USB berukuran kecil yang memungkinkan komputer mengendalikan dan mengoperasikan aktuator DYNAMIXEL. U2D2 mendukung DYNAMIXEL berantarmuka TTL (*transistor-transistor logic*) maupun RS-485, dan juga dapat dihubungkan ke pengendali berantarmuka UART (*universal asynchronous receiver-transmitter*) (ROBOTIS, n.d.d). Tata letak U2D2 disajikan pada Gambar 4.5 dan spesifikasinya pada Tabel 4.8. U2D2 tidak mencatu daya DYNAMIXEL, sehingga aktuator memerlukan sumber daya terpisah (ROBOTIS, n.d.d). Pada unit yang dipakai, U2D2 menghubungkan *port* USB komputer *onboard* dengan OpenCR melalui jalur RS-485 (Gambar 5.4), sedangkan daya bus aktuator berasal dari OpenCR (Subbab 4.5.1.4). U2D2 pada unit ini memakai *port* USB Micro-B seperti pada Gambar 4.5, sedangkan produsen mengganti *port* tersebut menjadi Type-C mulai Agustus 2025 (ROBOTIS, n.d.d).

**Tabel 4.8** Spesifikasi U2D2

| **Komponen**         | **Spesifikasi**                                      |
|----------------------|------------------------------------------------------|
| Berat                | 9 g                                                  |
| Dimensi              | 48 mm × 18 mm × 14,9 mm                              |
| *Port* USB           | Type-C; Micro-B pada produk sebelum Agustus 2025     |
| *Port* DYNAMIXEL     | TTL 3 pin dan RS-485 4 pin                           |
| *Port* pengendali    | UART 4 pin                                           |
| *Baud rate* maksimum | 6 Mbps                                               |
| Indikator            | LED status daya serta pengiriman dan penerimaan data |

Sumber: ROBOTIS (n.d.d)

#### 4.5.1.4 OpenCR 1.0

**Gambar 4.6** OpenCR 1.0

Sumber: ROBOTIS (n.d.c)

OpenCR 1.0 adalah *sub-controller* yang meneruskan perintah sendi dari komputer *onboard* ke aktuator melalui *port* DYNAMIXEL (ROBOTIS, n.d.c). Bentuk fisiknya disajikan pada Gambar 4.6 dan spesifikasinya pada Tabel 4.9. Pada penelitian ini, OpenCR hanya digunakan op3_manager untuk menjalankan *gait*; *node* deteksi tidak berkomunikasi dengan OpenCR. Pada unit yang dipakai, komputer *onboard* berkomunikasi dengan OpenCR, yang memiliki ID 200 pada bus DYNAMIXEL, melalui U2D2 (Subbab 4.5.1.3). Daya bus aktuator diatur oleh register dynamixel_power pada OpenCR, sehingga aktuator baru merespons setelah daya bus diaktifkan.

**Tabel 4.9** Spesifikasi OpenCR 1.0

| **Komponen**      | **Spesifikasi**                                                                           |
|-------------------|-------------------------------------------------------------------------------------------|
| Mikrokontroler    | STM32F746ZGT6, ARM Cortex-M7 32 bit dengan FPU, 216 MHz                                   |
| Sensor            | Giroskop tiga sumbu, akselerometer tiga sumbu, dan *digital motion processor* (ICM-20648) |
| *Port* komunikasi | 1 USB Micro-B, 3 TTL dan 3 RS-485 untuk DYNAMIXEL, 2 UART, 1 CAN                          |
| Masukan daya      | 5 V melalui USB atau 5 sampai 24 V dari baterai atau catu daya                            |
| Dimensi dan berat | 105 mm × 75 mm, 60 g                                                                      |

Sumber: ROBOTIS (n.d.c)

#### 4.5.1.5 Servo DYNAMIXEL XM430-W350-R

**Gambar 4.7** Servo DYNAMIXEL seri X

Sumber: ROBOTIS (n.d.b)

OP3 memakai 20 aktuator DYNAMIXEL XM430-W350-R dengan spesifikasi pada Tabel 4.10 (ROBOTIS, n.d.b). Bentuk fisik servo DYNAMIXEL seri X, termasuk XM430-W350-R, disajikan pada Gambar 4.7. Akhiran R menunjukkan antarmuka RS-485. Konektor RS-485 aktuator ini memiliki empat pin, yaitu pin 1 GND, pin 2 VDD, pin 3 DATA+, dan pin 4 DATA- (ROBOTIS, n.d.b), sehingga daya dan data dialirkan melalui satu kabel. Setiap aktuator memiliki ID tersendiri pada bus *multidrop*, sehingga beberapa aktuator dapat berbagi satu jalur dan dibedakan melalui ID-nya (Gambar 4.1). Aktuator kepala, yaitu ID 19 dan 20 pada Gambar 4.1, menentukan arah kamera, sehingga resolusi *encoder* juga menentukan kepekaan pemeriksaan posisi kepala pada pengujian kondisi berjalan: dengan 4.096 pulsa per putaran, batas pergeseran dua *count* setara dengan sekitar 0,18 derajat.

**Tabel 4.10** Spesifikasi DYNAMIXEL XM430-W350-R

| **Komponen**        | **Spesifikasi**                                                                                                            |
|---------------------|----------------------------------------------------------------------------------------------------------------------------|
| Mikrokontroler      | ARM Cortex-M3, 72 MHz, 32 bit                                                                                              |
| Sensor posisi       | *Encoder* absolut nirsentuh 12 bit, 360° (AS5045)                                                                          |
| Motor               | *Coreless*                                                                                                                 |
| *Baud rate*         | 9.600 bps sampai 4,5 Mbps                                                                                                  |
| Algoritme kendali   | PID                                                                                                                        |
| Resolusi            | 4.096 pulsa per putaran                                                                                                    |
| Mode operasi        | Kendali arus, kecepatan, posisi (0 sampai 360°), posisi diperluas (*multi-turn*), posisi berbasis arus, dan PWM (tegangan) |
| Berat               | 82 g                                                                                                                       |
| Dimensi (L × T × P) | 28,5 mm × 46,5 mm × 34 mm                                                                                                  |
| Rasio roda gigi | 353,5 : 1 |
| Torsi henti | 3,8 N·m pada 11,1 V (2,1 A) 4,1 N·m pada 12,0 V (2,3 A) 4,8 N·m pada 14,8 V (2,7 A) |
| Kecepatan tanpa beban | 43 rpm pada 11,1 V 46 rpm pada 12,0 V 57 rpm pada 14,8 V |
| Suhu operasi | -5 sampai +80 °C |
| Tegangan masukan | 10,0 sampai 14,8 V (disarankan 12,0 V) |
| Sinyal perintah | Paket digital |
| Koneksi fisik | Bus <em>multidrop</em> RS-485 (varian R) atau TTL (varian T); serial asinkron 8 bit, 1 <em>stop bit</em>, tanpa paritas |
| ID | 253 ID (0 sampai 252) |
| Umpan balik | Antara lain posisi, kecepatan, arus, <em>realtime tick</em>, trayektori, suhu, dan tegangan masukan |
| Material | Rangka logam (depan dan tengah) dan plastik rekayasa (belakang); roda gigi logam penuh |
| Arus siaga | 40 mA |

Sumber: ROBOTIS (n.d.b)

#### 4.5.1.6 Kamera Logitech C920

Kamera Logitech C920 adalah kamera bawaan OP3 (ROBOTIS, n.d.a). Kamera ini mendukung resolusi 1920 × 1080 piksel pada 30 FPS, memiliki fokus otomatis, dan bidang pandang diagonal 78 derajat (Logitech, n.d.). Pada penelitian ini, kamera diminta mengirim citra 640 × 480 piksel berformat YUYV pada 30 FPS, lalu *node* kamera melakukan *publish* citra tersebut sebagai pesan ROS 2 berpengodean rgb8 pada /thesis/image_raw. Nilai 30 FPS adalah permintaan konfigurasi, bukan laju yang terukur. Citra kemudian disesuaikan ke sisi panjang 640 dengan *letterbox* tanpa mengubah rasio aspeknya. Bentuk kamera disajikan pada Gambar 4.8.

**Gambar 4.8** Kamera Logitech C920

#### 4.5.1.7 Catu Daya

**Gambar 4.9** Baterai LiPo dan adaptor catu daya

Spesifikasi bawaan OP3 memakai baterai LiPo tiga sel 11,1 V 3.300 mAh (ROBOTIS, n.d.a). Unit yang dipakai dalam penelitian ini terpasang baterai LiPo empat sel 14,8 V 2.200 mAh, sesuai label pada baterai (Gambar 4.9a). Selama pengujian pada robot, baterai tersebut tidak digunakan. OpenCR dicatu adaptor 12 V (Gambar 4.9b) dan komputer *onboard* dicatu adaptor 19 V (Gambar 4.9c), sehingga kedua bagian memiliki sumber daya terpisah. Pemeriksaan awal pada 19 Oktober 2026 membaca tegangan masuk OpenCR sebesar 12,7 V.

#### 4.5.1.8 Tatakan Robot

**Gambar 4.10** Tatakan robot

Tatakan robot berupa rangka profil aluminium dengan alas mendatar, tiang tegak, dan lengan mendatar yang menahan badan OP3, seperti pada Gambar 4.10. Dengan badan tertahan pada lengan tersebut, kaki robot dapat bergerak di tempat tanpa menanggung seluruh berat badan, dan posisi kamera terhadap objek uji tidak berubah di antara *run*.

#### 4.5.1.9 Server Laboratorium dan Laptop

**Gambar 4.11** Prosesor dan GPU server laboratorium: (a) AMD EPYC 7413, (b) NVIDIA L40

Sumber: \[BUTUH SITASI: sumber foto AMD EPYC 7413 dan NVIDIA L40\]

Server laboratorium dibutuhkan karena pelatihan model memerlukan GPU. Prosesor dan GPU server disajikan pada Gambar 4.11. Server berupa mesin virtual KVM labkc-l40-debian dengan Debian 12, AMD EPYC 7413 80 CPU virtual, RAM 283 GiB, dan tiga GPU NVIDIA L40 bermemori 46.068 MiB dengan *driver* NVIDIA 535.261.03. Spesifikasi ini dicatat pada 16 November 2026, sesudah seluruh pelatihan dan pengujian TEST selesai. Setiap *run* pelatihan menggunakan satu GPU, dan *manifest* setiap *run*, termasuk *run* ablasi ukuran *teacher* yang dijalankan dengan akun server yang berbeda, mencatat GPU NVIDIA L40, Python 3.11.2, PyTorch 2.4.1+cu121, dan Ultralytics 8.4.130. Pemeriksaan jalur evaluasi TEST dijalankan pada CPU server yang sama.

Laptop dibutuhkan sebagai terminal untuk mengakses robot dan server, menampilkan *preview*, dan menganalisis data. Laptop yang dipakai adalah ASUS TUF Gaming A14 FA401WV dengan prosesor AMD Ryzen AI 9 HX 370 (12 inti, 24 *thread*), RAM 32 GB, NVIDIA GeForce RTX 4060 Laptop GPU, dan Windows 11. Laptop tidak menjalankan pemrosesan deteksi selama pengujian pada robot.

### 4.5.2 Kebutuhan Perangkat Lunak

Kebutuhan perangkat lunak ditentukan oleh fungsi yang harus dijalankan pada setiap subsistem. Perangkat lunak yang dibutuhkan beserta versi dan fungsinya dalam penelitian disajikan pada Tabel 4.11, lalu diuraikan pada paragraf berikutnya.

**Tabel 4.11** Kebutuhan perangkat lunak

| **Perangkat lunak**  | **Versi**                             | **Fungsi dalam penelitian**                                    |
|----------------------|---------------------------------------|----------------------------------------------------------------|
| Ubuntu               | 24.04.5 (OP3)                         | Sistem operasi komputer *onboard*                              |
| Debian               | 12 (server)                           | Sistem operasi server laboratorium                             |
| ROS 2                | Jazzy                                 | Komunikasi *topic* antara kamera, *node* deteksi, dan penampil |
| Python               | 3.12.3 (OP3), 3.11.2 (server)         | Bahasa pemrograman *node*, pelatihan, dan evaluasi             |
| PyTorch              | 2.4.1+cpu (OP3), 2.4.1+cu121 (server) | Inferensi pada CPU dan pelatihan dengan GPU                    |
| Ultralytics          | 8.4.130                               | Pelatihan, evaluasi, inferensi YOLO11, NMS, dan BoT-SORT       |
| OpenCV dan cv_bridge | 4.11.0 dan Jazzy                      | Konversi pesan citra ROS 2 menjadi masukan model               |
| vision_msgs          | Jazzy                                 | Format pesan Detection2DArray untuk hasil deteksi (KF-02)      |
| lap                  | 0.5.12                                | Asosiasi deteksi lintas *frame* pada BoT-SORT (KF-03)          |
| psutil               | 7.2.2                                 | Pengukuran CPU dan RSS proses detektor (KF-04)                 |
| op3_manager          | Jazzy                                 | Menjalankan *gait* pada kondisi berjalan                       |
| op3_label_reviewer   | Paket penelitian                      | Peninjauan dan perbaikan label *frame* kamera OP3              |

Pada komputer *onboard*, Ubuntu menjadi sistem operasi dan ROS 2 Jazzy menyediakan mekanisme *topic* yang menghubungkan *node* kamera, *node* deteksi, dan penampil *preview* (Macenski, et al., 2022). *Gait* pada kondisi berjalan dijalankan oleh op3_manager dari ROBOTIS, sehingga *node* deteksi tidak perlu mengatur gerak robot.

*Node* deteksi ditulis dengan Python dan menjalankan berkas .pt yang sama dengan hasil pelatihan melalui PyTorch dan Ultralytics, termasuk *letterbox*, NMS, dan pelacak BoT-SORT (Paszke, et al., 2019; Jocher dan Qiu, 2024). PyTorch pada robot memakai versi CPU karena komputer *onboard* tidak memiliki GPU diskret. OpenCV dan cv_bridge mengubah pesan citra ROS 2 menjadi larik citra masukan model, vision_msgs menyediakan format pesan Detection2DArray untuk hasil deteksi, lap dipakai BoT-SORT untuk mengasosiasikan deteksi lintas *frame*, dan psutil mengukur penggunaan CPU dan RSS proses detektor sebagai data *runtime*.

Pada server, pelatihan dan evaluasi berjalan pada Debian dengan PyTorch berakselerasi CUDA dan versi Ultralytics yang sama dengan robot, sehingga model yang dievaluasi di server sama dengan model yang dijalankan di robot. Label *frame* kamera OP3 ditinjau dengan op3_label_reviewer, alat peninjau yang dibuat dalam penelitian ini untuk menampilkan *frame* beserta kotak label awal, lalu menyimpan label hasil tinjauan dan nama peninjaunya. Versi setiap perangkat lunak dicatat karena hasil yang sepenuhnya dapat diulang tidak dijamin lintas versi PyTorch atau perangkat yang berbeda (PyTorch, 2026).
