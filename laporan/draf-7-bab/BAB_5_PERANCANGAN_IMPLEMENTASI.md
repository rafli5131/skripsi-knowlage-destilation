# BAB 5 PERANCANGAN DAN IMPLEMENTASI

> Isi berkas ini disalin dari naskah skripsi **Skripsi_KD_OP3_v85 (17 Desember 2026)**. Sumber kebenaran tetap berkas DOCX dan PDF di `E:\Kuliah\Thesis\Laporan\Skripsi\`. Gambar tidak disertakan; keterangan gambar tetap dicantumkan supaya nomor dan rujukannya dapat dicocokkan dengan PDF.

Bab ini menjelaskan rancangan perangkat keras dan perangkat lunak yang memenuhi kebutuhan pada Bab 4, lalu implementasinya pada server laboratorium dan pada robot. Bagian perancangan disusun dari gambaran umum sistem, perangkat keras, lalu perangkat lunak. Bagian implementasi mengikuti urutan yang sama dan disertai potongan kode program yang paling menentukan perilaku sistem.

## 5.1 Perancangan Sistem

Sistem tersusun atas masukan, proses, dan keluaran seperti pada Gambar 5.1. Masukan berupa citra kamera Logitech C920. Proses berlangsung pada komputer *onboard* Intel NUC, yaitu *node* deteksi yang menjalankan model YOLO11 pada CPU dan op3_manager yang menjalankan *gait*. Keluaran berupa hasil deteksi, *preview* beranotasi, dan log setiap *frame*. Model yang dijalankan *node* deteksi dihasilkan lebih dahulu oleh subsistem pelatihan di server laboratorium.

**Gambar 5.1** Diagram blok sistem deteksi objek pada OP3

### 5.1.1 Perancangan Perangkat Keras

Perangkat keras dibagi menjadi dua kelompok, yaitu perangkat pada robot yang menjalankan inferensi dan perangkat di laboratorium yang menjalankan pelatihan. Kedua kelompok tidak terhubung selama pengujian; model berpindah dari server ke robot sebagai berkas *checkpoint* yang keutuhannya diperiksa.

#### 5.1.1.1 Desain Robot Humanoid

Desain mekanik robot mengikuti spesifikasi produsen OP3 (Subbab 2.2.1). Kamera Logitech C920 berada di kepala robot, sehingga arah pandang kamera mengikuti posisi aktuator kepala dan ikut bergoyang ketika robot menjalankan *gait*. Desain 3D robot ditunjukkan pada Gambar 5.2. Penelitian ini tidak mengubah struktur mekanik robot.

**Gambar 5.2** Desain 3D robot humanoid ROBOTIS OP3

Dimensi robot dari beberapa sisi disajikan pada Gambar 5.3. Menurut pengukuran penulis pada unit yang dipakai, tinggi robot sekitar 53,4 cm, sesuai dengan tinggi 534,23 mm pada Gambar 5.3. Badan robot memiliki tinggi sekitar 11,7 cm dan lebar sekitar 10,8 cm, sedangkan telapak kaki memiliki panjang sekitar 12,7 cm dan lebar sekitar 7,8 cm.

**Gambar 5.3** Dimensi robot ROBOTIS OP3 dari delapan sisi

#### 5.1.1.2 Koneksi Antarkomponen

Koneksi antarkomponen robot disajikan pada Gambar 5.4. Komputer *onboard* sebagai pengendali utama terhubung ke U2D2 melalui USB, U2D2 terhubung ke OpenCR melalui RS-485, dan setiap aktuator terhubung ke OpenCR melalui jalur RS-485 (Brilliant, 2024). Penyambungan fisik OpenCR dan komputer *onboard* disajikan pada Gambar 5.5. Nomor (1) sampai (5) menunjukkan OpenCR 1.0, komputer *onboard* Intel NUC, kabel daya dari baterai LiPo ke OpenCR, kabel RS-485 empat pin dari OpenCR menuju *servo* DYNAMIXEL, dan U2D2. Nomor (6) adalah kabel RS-485 dari U2D2 ke papan ekstensi *port* RS-485 yang meneruskan jalur ke *servo* lain, nomor (7) kabel IDC dari OpenCR ke tombol Mode, Start, User, dan Reset di punggung robot (ROBOTIS, n.d.a), dan nomor (8) kabel tombol daya PC pada Intel NUC yang terletak di bagian perut robot (ROBOTIS, n.d.e). Gambar 5.4 menggambarkan susunan bawaan robot dengan baterai LiPo sebagai sumber daya.

**Gambar 5.4** Koneksi antarkomponen robot humanoid

Skema rangkaian pengendali utama disajikan pada Gambar 5.6. Kamera Logitech C920 dan U2D2 terhubung ke *port* USB komputer *onboard* Intel NUC12WSHi5, sedangkan catu daya pada skema tersebut digambarkan dari baterai LiPo 2.200 mAh berlabel 11,1 V. Baterai yang terpasang pada unit penelitian adalah LiPo empat sel 14,8 V 2.200 mAh (Subbab 4.5.1.7), dan selama pengujian komputer *onboard* dicatu adaptor 19 V. Skema *sub-controller* dan aktuator disajikan pada Gambar 5.7. OpenCR 1.0 menyediakan *port* TTL dan RS-485, dan jalur RS-485 diteruskan ke aktuator XM430-W350-R melalui papan ekstensi 4P JST. Gambar 5.7 menampilkan sebagian aktuator beserta ID-nya sebagai contoh sambungan.

**Gambar 5.5** Penyambungan OpenCR dan Intel NUC

**Gambar 5.6** Skema rangkaian pengendali utama

**Gambar 5.7** Skema rangkaian *sub-controller* dan aktuator

**Gambar 5.8** Konfigurasi perangkat keras saat pengujian

Konfigurasi perangkat keras saat pengujian disajikan pada Gambar 5.8. Kamera terhubung ke komputer *onboard* melalui USB dan menjadi satu-satunya sensor yang dipakai *node* deteksi. Komputer *onboard* mengirim perintah sendi ke *sub-controller* OpenCR, yang kemudian menggerakkan 20 aktuator DYNAMIXEL XM430-W350-R melalui bus RS-485 (ROBOTIS, n.d.a; ROBOTIS, n.d.c). Komputer *onboard* terhubung ke OpenCR melalui U2D2, pengubah USB untuk bus DYNAMIXEL (ROBOTIS, n.d.d). Selama pengujian, OpenCR dicatu adaptor 12 V dan komputer *onboard* dicatu adaptor 19 V, sedangkan baterai LiPo tidak dipakai. Laptop terhubung ke komputer *onboard* dan ke server melalui SSH, sedangkan model berpindah dari server ke robot sebagai berkas.

#### 5.1.1.3 Tata Letak Pengujian

Pada kedua kondisi robot (Subbab 3.3.5), bola, gawang, dan robot lain ditempatkan statis pada posisi bertanda seperti pada Gambar 5.9. Gambar tersebut adalah ilustrasi tampak atas dengan garis lapangan mengikuti lapangan sebenarnya, yaitu garis gawang mendatar dan garis area gawang tegak lurus terhadapnya, searah dengan arah hadap robot ke gawang. OP3 diletakkan sekitar 40 cm di depan tiang kiri gawang dengan kamera menghadap tiang tersebut, sehingga gawang hanya terlihat sebagian. Bola dan robot lain masing-masing berjarak sekitar 20 cm dari tiang, bola di sisi kiri dan robot lain di sisi kanan.

Jarak tersebut dipilih dengan tiga pertimbangan. Pertama, pada jarak 40 cm ketiga kelas objek berada di dalam bidang pandang kamera secara bersamaan, sehingga setiap *frame* memuat bola, gawang, dan robot dengan beban deteksi antar-*frame* yang relatif sama. Kamera C920 memiliki bidang pandang diagonal 78 derajat (Logitech, n.d.), cukup lebar untuk mencakup objek yang berjarak sekitar 20 cm di kiri dan kanan tiang. Kedua, jarak 20 cm antara tiang dan objek lain dimaksudkan agar kotak pembatas ketiga objek tidak saling bertumpuk dan setiap objek dapat dideteksi terpisah. Ketiga, posisi bertanda menjaga susunan adegan tetap sama pada ke-24 *run* agar perbedaan latensi dan penggunaan sumber daya antarmodel tidak berasal dari perbedaan adegan.

**Gambar 5.9** Tata letak pengujian pada robot

#### 5.1.1.4 Perangkat Pelatihan dan Pengoperasian

Pelatihan dan evaluasi model dijalankan pada server laboratorium (Subbab 4.5.1.9). Laptop terhubung ke komputer *onboard* melalui SSH untuk menjalankan perintah dan menampilkan *preview*, serta terhubung ke server untuk menjalankan pelatihan.

### 5.1.2 Perancangan Perangkat Lunak

Perangkat lunak terdiri atas lima rancangan, yaitu model *student*, pelatihan KD, *node* deteksi, komunikasi ROS 2, dan data *log*. Dua rancangan pertama berjalan di server, sedangkan tiga rancangan terakhir berjalan di komputer *onboard*.

#### 5.1.2.1 Perancangan Model Student

*Student* dirancang dengan topologi yang sama dengan *teacher* YOLO11n, yaitu *backbone*, *neck*, dan *head* Detect pada tiga skala keluaran P3, P4, dan P5. Perbedaannya hanya pada faktor lebar: lebar kanal *student* separuh lebar *teacher*, sedangkan kedalamannya sama. Karena topologinya sama, setiap peta fitur *student* memiliki pasangan pada *teacher* dengan resolusi spasial yang sama, sehingga distilasi fitur hanya membutuhkan *channel projector* dan tidak membutuhkan penyelarasan resolusi.

Susunan kedua model disajikan pada Gambar 5.10. *Backbone* (lapisan 0 sampai 10) mengekstraksi fitur dari citra masukan 640 × 640 piksel. Lima lapisan Conv dengan langkah 2 menurunkan resolusi secara bertahap sampai 20 × 20, blok C3k2 di antaranya mengolah fitur pada setiap resolusi, lalu SPPF menggabungkan hasil *pooling* berbagai ukuran dan C2PSA menambahkan perhatian spasial di ujung *backbone* (Khanam dan Hussain, 2024). Keluaran lapisan 4, 6, dan 10 diteruskan ke *neck* sebagai fitur beresolusi 80 × 80, 40 × 40, dan 20 × 20.

**Gambar 5.10** Susunan *backbone*, *neck*, dan *head* *teacher* YOLO11n dan *student* YOLO11 skala t

*Neck* (lapisan 11 sampai 22) menggabungkan fitur antarskala dalam dua arah. Jalur atas-bawah menaikkan resolusi fitur dengan Upsample lalu menggabungkannya melalui Concat dengan fitur *backbone* beresolusi sama, sehingga fitur 40 × 40 dan 80 × 80 juga memuat fitur dari lapisan yang lebih dalam. Jalur bawah-atas lalu menurunkan kembali resolusinya dengan Conv langkah 2 dan menggabungkannya dengan fitur jalur atas-bawah. Keluaran lapisan 16, 19, dan 22 menjadi fitur P3 (80 × 80), P4 (40 × 40), dan P5 (20 × 20) yang masuk ke *head* dan sekaligus menjadi titik distilasi fitur (Persamaan 5.2).

*Head* Detect memproses ketiga skala secara terpisah dengan dua cabang. Cabang kotak menghasilkan 64 kanal per titik, yaitu distribusi 16 *bin* DFL untuk setiap tepi kotak, dan cabang kelas menghasilkan 3 kanal, yaitu *logit* bola, gawang, dan robot. Dengan masukan 640 × 640, ketiga skala menghasilkan 80² + 40² + 20² = 8.400 titik prediksi. Karena jumlah titik dan jumlah kanal keluaran *head* *teacher* dan *student* sama, setiap prediksi *student* memiliki pasangan pada *teacher* di posisi yang sama, sehingga distilasi kotak dan kelas (Persamaan 5.3 dan Persamaan 5.4) dapat dihitung langsung tanpa pencocokan.

Jumlah parameter dan kanal keluaran setiap bagian kedua model disajikan pada Tabel 5.1. Karena lebar kanal *student* separuh *teacher*, parameter *backbone* dan *neck* *student* tinggal sekitar seperempat *teacher*, sebab parameter lapisan konvolusi sebanding dengan hasil kali jumlah kanal masukan dan keluarannya. Pada *head*, *student* masih memiliki 62,0% parameter *teacher* karena cabang kotak memakai lebar paling sedikit 64 kanal pada kedua model. Angka pada tabel dihitung dari model Ultralytics 8.4.130 dengan tiga kelas dan masukan 640 × 640.

**Tabel 5.1** Kanal keluaran dan jumlah parameter *backbone*, *neck*, dan *head* *teacher* dan *student*

| **Bagian** | **Lapisan** | **Kanal keluaran (*teacher* / *student*)**                      | **Parameter *teacher*** | **Parameter *student*** | **Rasio** |
|------------|-------------|-----------------------------------------------------------------|-------------------------|-------------------------|-----------|
| *Backbone* | 0-10        | Lapisan 4: 128 / 64; lapisan 6: 128 / 64; lapisan 10: 256 / 128 | 1.365.472               | 343.856                 | 25,2%     |
| *Neck*     | 11-22       | P3: 64 / 32; P4: 128 / 64; P5: 256 / 128                        | 793.696                 | 199.472                 | 25,1%     |
| *Head*     | 23          | Setiap skala: kotak 64, kelas 3                                 | 431.257                 | 267.321                 | 62,0%     |
| Total      |             |                                                                 | 2.590.425               | 810.649                 | 31,3%     |

#### 5.1.2.2 Perancangan Pelatihan KD

Mekanisme satu langkah pelatihan KD hibrida disajikan pada Gambar 5.11. Setiap *batch* citra TRAIN diteruskan ke *teacher* dan *student*. *Teacher* YOLO11n FP32 dibekukan dan dijalankan tanpa perhitungan gradien. Pada distilasi berbasis fitur, fitur *neck* *student* pada skala P3, P4, dan P5 diproyeksikan ke jumlah kanal *teacher* oleh *projector*, lalu dibandingkan dengan fitur *teacher* memakai *loss* L2 berbobot (Persamaan 5.2). Bobot setiap titik diambil dari skor kelas *teacher* (Persamaan 5.1). Pada distilasi berbasis respons, keluaran kotak dan *logit* kelas *student* dibandingkan dengan keluaran *teacher* melalui *loss* kotak (Persamaan 5.3) dan *loss* kelas bertemperatur (Persamaan 5.4). Ketiga suku dijumlahkan menjadi *loss* KD murni (Persamaan 5.5), lalu ditambah *loss* deteksi berlabel menjadi *loss* KD hibrida (Persamaan 5.6). Propagasi balik memperbarui bobot *student* dan *projector*, sedangkan bobot *teacher* tidak berubah.

**Gambar 5.11** Diagram blok satu langkah pelatihan KD hibrida

Ketiga suku distilasi pada Gambar 5.11 dirumuskan sebagai berikut. Bobot setiap *anchor point* $i$ diambil dari *confidence* kelas tertinggi *teacher* (Persamaan 5.1).

$w_{i} = \max_{c}{\sigma\left( z_{t,i,c} \right)}$ (5.1)

> Keterangan:
>
> $w_{i}$ : bobot *anchor point* ke-$i$; *anchor point* adalah setiap posisi pada peta keluaran tempat detektor menebak objek
>
> $z_{t,i,c}$ : *logit* kelas $c$ dari *teacher* pada titik $i$
>
> $\sigma$ : fungsi *sigmoid*, yang mengubah *logit* menjadi nilai *confidence* 0 sampai 1
>
> max : nilai terbesar di antara semua kelas $c$, yaitu bola, gawang, dan robot

Dengan bobot ini, titik yang diyakini *teacher* berisi objek berpengaruh lebih besar daripada titik yang berisi latar.

*Loss* fitur pada setiap skala membandingkan fitur *student* yang telah diproyeksikan dengan fitur *teacher* (Persamaan 5.2). Bentuk ini sama dengan *loss* L2 berbobot pada KD bawaan Ultralytics (Ultralytics, n.d.a).

$L_{\text{fitur}}^{l} = \frac{\sum_{i,c}^{}{w_{i}\left( G_{c,i}^{l} - F_{t,c,i}^{l} \right)^{2}}}{C_{l}\sum_{i}^{}w_{i} + \varepsilon}$ (5.2)

> Keterangan:
>
> $L_{\text{fitur}}^{l}$ : *loss* fitur pada skala $l$
>
> $l$ : skala peta fitur; penelitian ini memakai tiga skala, yaitu P3, P4, dan P5
>
> $G_{c,i}^{l}$ : fitur *student* yang telah diproyeksikan ke jumlah kanal *teacher*, pada kanal $c$ dan posisi $i$
>
> $F_{t,c,i}^{l}$ : fitur *teacher* pada kanal $c$ dan posisi $i$
>
> $w_{i}$ : bobot *anchor point* $i$ menurut Persamaan 5.1
>
> $C_{l}$ : jumlah kanal fitur pada skala $l$
>
> $\varepsilon$ : bilangan positif yang sangat kecil agar tidak terjadi pembagian dengan nol
>
> $i$, $c$ : nomor posisi dan nomor kanal; penjumlahan mencakup seluruh posisi dan kanal pada semua citra dalam satu *batch*, yaitu kelompok citra yang diproses bersama dalam satu langkah pelatihan

Selisih fitur dikuadratkan agar selisih positif dan negatif sama-sama menambah *loss*, sedangkan penyebut menormalkan hasilnya terhadap jumlah kanal dan total bobot.

Pada penelitian ini, suku ini mendorong fitur *neck* *student* pada P3, P4, dan P5, yang kanalnya separuh kanal *teacher*, agar setelah diproyeksikan mendekati fitur *teacher*, terutama pada titik yang diyakini *teacher* berisi objek.

*Loss* kotak adalah rata-rata Smooth L1, *loss* regresi kotak yang lazim pada detektor (Chen, et al., 2017, p. 746; Li, et al., 2020), antara keluaran kotak *student* dan *teacher* (Persamaan 5.3).

$L_{\text{kotak}} = \frac{1}{N}\sum_{n = 1}^{N}{\mathcal{l}_{\text{SL1}}\left( b_{s,n} - b_{t,n} \right)}$ (5.3)

> Keterangan:
>
> $L_{\text{kotak}}$ : *loss* kotak
>
> $b_{s,n}$, $b_{t,n}$ : elemen keluaran kotak ke-$n$ dari *student* dan dari *teacher*
>
> $N$ : jumlah seluruh elemen keluaran kotak; nilai *loss* adalah rata-rata atas semua elemen tersebut
>
> $n$ : nomor elemen keluaran kotak, dari 1 sampai $N$
>
> $\mathcal{l}_{\text{SL1}}$ : fungsi Smooth L1 dengan ambang 1: selisih yang nilai mutlaknya kurang dari 1 dihitung sebagai setengah kuadratnya, sedangkan selisih lainnya dihitung sebagai nilai mutlaknya dikurangi 0,5, sehingga selisih yang sangat besar tidak mendominasi

Pada penelitian ini, keluaran kotak yang dibandingkan adalah 64 *logit* distribusi DFL pada setiap titik prediksi (Subbab 5.1.2.1), yaitu nilai sebelum *softmax*. Bila *logit* kedua model sama, sebaran peluang letak setiap tepi kotak juga sama, sehingga yang dipindahkan mencakup sebaran tersebut, bukan hanya letak akhir kotak. Berbeda dengan Zheng, et al. (2022) yang memakai divergensi KL pada sebaran, penelitian ini memakai Smooth L1 pada *logit*; bentuk KL diuji sebagai salah satu konfigurasi perbaikan pada Lampiran G.

*Loss* kelas adalah BCE bertemperatur antara *soft target* *teacher* dan *logit* *student*, lalu dikalikan $T^{2}$ seperti pada Persamaan 2.2 (Persamaan 5.4).

$L_{\text{kelas}} = - \frac{T^{2}}{M}\sum_{m = 1}^{M}\left\lbrack p_{m}\log{\sigma\left( \frac{z_{s,m}}{T} \right)} + \left( 1 - p_{m} \right)\log\left( 1 - \sigma\left( \frac{z_{s,m}}{T} \right) \right) \right\rbrack$ (5.4)

> Keterangan:
>
> $L_{\text{kelas}}$ : *loss* kelas
>
> $p_{m}$ : *soft target* *teacher* untuk elemen skor ke-$m$, yaitu $\sigma\left( \frac{z_{t,m}}{T} \right)$
>
> $z_{t,m}$, $z_{s,m}$ : *logit* *teacher* dan *student* pada elemen skor ke-$m$
>
> $M$ : jumlah seluruh elemen skor kelas dari semua *anchor point*; nilai *loss* adalah rata-rata atas semua elemen tersebut
>
> $m$ : nomor elemen skor, dari 1 sampai $M$
>
> $T$, $\sigma$ : temperatur seperti pada Persamaan 2.1 dan fungsi *sigmoid* seperti pada Persamaan 5.1
>
> log : logaritma natural

Suku pertama di dalam kurung siku menilai peluang suatu kelas ada, sedangkan suku kedua menilai peluang kelas itu tidak ada, karena detektor menilai setiap kelas secara terpisah.

Pada penelitian ini, temperatur pada Persamaan 2.1 diterapkan pada skor *sigmoid*, bukan *softmax*, karena *head* YOLO11 menilai setiap kelas secara terpisah. Dengan T = 2, *soft target* *teacher* lebih lunak daripada skor aslinya, sehingga selisih skor antarkelas dan antartitik ikut dipelajari *student*.

KD murni menjumlahkan ketiga suku tanpa *loss* berlabel (Persamaan 5.5), sedangkan KD hibrida menambahkannya pada *loss* deteksi berlabel bawaan Ultralytics, $L_{\text{det}}$ (Persamaan 5.6). Pada implementasi, jumlah suku KD dikalikan ukuran *batch* karena *loss* deteksi bawaan Ultralytics juga dikembalikan sebagai jumlah komponennya dikali ukuran *batch* (Ultralytics, n.d.i), sehingga kedua bagian berada pada skala yang sama. Varian KD hibrida fitur menggunakan $L_{\text{det}}$ ditambah jumlah *loss* fitur yang dikalikan bobot dis, yaitu bentuk KD bawaan Ultralytics. Nilai bobot $\lambda$ dan temperatur $T$ beserta dasar penetapannya dijelaskan pada Subbab 3.3.4.

$L_{\text{murni}} = \lambda_{f}\sum_{l = 3}^{5}L_{\text{fitur}}^{l} + \lambda_{b}L_{\text{kotak}} + \lambda_{c}L_{\text{kelas}}$ (5.5)

$L_{\text{hibrida}} = L_{\text{det}} + L_{\text{murni}}$ (5.6)

> Keterangan:
>
> $L_{\text{murni}}$, $L_{\text{hibrida}}$ : *loss* KD murni dan *loss* KD hibrida
>
> $L_{\text{fitur}}^{l}$ : *loss* fitur pada skala $l$ menurut Persamaan 5.2, dijumlahkan untuk $l = 3$ sampai 5, yaitu skala P3, P4, dan P5
>
> $L_{\text{kotak}}$, $L_{\text{kelas}}$ : *loss* kotak dan *loss* kelas menurut Persamaan 5.3 dan Persamaan 5.4
>
> $\lambda_{f}$, $\lambda_{b}$, $\lambda_{c}$ : bobot *loss* fitur, *loss* kotak, dan *loss* kelas
>
> $L_{\text{det}}$ : *loss* deteksi berlabel bawaan Ultralytics, yang membandingkan prediksi dengan label himpunan data melalui BCE untuk kelas serta CIoU dan DFL untuk kotak (Subbab 2.2.3)

Persamaan 5.6 mengikuti pola Persamaan 2.2: *loss* deteksi berlabel menjadi suku label dan *loss* KD murni menjadi suku *teacher*. Bedanya, kedua suku dijumlahkan tanpa bobot α dan 1 − α, sedangkan bobot setiap suku distilasi diatur dengan λ (Subbab 3.3.4).

Varian lain memakai sebagian blok pada Gambar 5.11. *Supervised* hanya menggunakan *loss* deteksi berlabel, KD murni memakai *loss* KD murni tanpa *loss* berlabel, dan KD hibrida fitur memakai *loss* berlabel dengan distilasi fitur bawaan Ultralytics, seperti pada Tabel 3.1.

Urutan pelatihan dan pemilihan model di server laboratorium disajikan pada Gambar 5.12. *Student* YOLO11 skala t diinisialisasi acak, dan seluruh varian *student* dilatih dengan pengaturan yang sama. Varian, *seed*, dan *checkpoint* hasil KD dipilih hanya pada VAL dengan aturan seleksi yang ditetapkan sebelum pelatihan, sedangkan *checkpoint* *supervised* mengikuti *seed* KD hibrida terpilih. Berkas konfigurasi data untuk pelatihan tidak memuat entri TEST, sehingga TEST tidak dapat terbaca selama pelatihan. Keutuhan setiap citra dan label diperiksa sebelum pelatihan dan sebelum evaluasi agar himpunan data yang digunakan dapat dipastikan sama.

**Gambar 5.12** Diagram alir pelatihan dan seleksi model

#### 5.1.2.3 Perancangan Node Deteksi

*Node* deteksi dirancang sebagai satu proses Python yang menerima citra, menjalankan model, melakukan *publish* hasil, dan mencatat log, dengan alur pada Gambar 5.13.

Saat mulai, *node* memeriksa keutuhan *checkpoint* terhadap daftar model tepercaya (*model registry*) dan memastikan urutan kelas tetap 0 untuk bola, 1 untuk gawang, dan 2 untuk robot. Setiap *callback* memproses satu *frame*: citra diubah ke format OpenCV, diproses Ultralytics dengan *letterbox* 640, NMS, dan asosiasi BoT-SORT, lalu hasilnya di-*publish* dan dicatat. *Frame* awal sebanyak jumlah *warm-up* ditandai dan tidak dihitung dalam FPS efektif.

**Gambar 5.13** Diagram alir *node* deteksi

#### 5.1.2.4 Perancangan Komunikasi ROS 2

Komunikasi antarkomponen menggunakan *topic* ROS 2 seperti pada Gambar 5.14. *Node* kamera melakukan *publish* citra pada /thesis/image_raw, *node* deteksi melakukan *publish* hasil pada /vision/detections dan *preview* pada /vision/debug_image, sedangkan skrip pengujian kondisi berjalan mengirim perintah mulai dan berhenti ke /robotis/walking/command. *Node* deteksi melakukan *subscribe* citra dengan QoS sesuai spesifikasi nomor 2 pada Subbab 4.4 dan *callback* serial, sehingga *frame* berikutnya baru diproses setelah *callback* sebelumnya selesai.

**Gambar 5.14** Komunikasi *topic* ROS 2 pada sistem

#### 5.1.2.5 Perancangan Data Log

Setiap peluncuran *node* menghasilkan berkas *metadata* JSON dan berkas CSV per *frame*. *Metadata* mencatat konfigurasi aktual, identitas *checkpoint*, pemetaan kelas, versi perangkat lunak, jumlah *thread* PyTorch aktual, kondisi uji, dan alasan sesi berhenti. Kolom CSV per *frame* disajikan pada Tabel 5.2. Data ini menjadi sumber pengujian KF-01, KF-04, KNF-01, dan pengujian *runtime*.

**Tabel 5.2** Kolom berkas CSV per *frame*

| **Kolom**                                                 | **Isi**                                              |
|-----------------------------------------------------------|------------------------------------------------------|
| capture_stamp_ns, receive_time_utc                        | *Timestamp* kamera dan waktu penerimaan *frame*      |
| width, height                                             | Ukuran citra masukan                                 |
| preprocess_ms, inference_ms, postprocess_ms               | Waktu tiga tahap menurut Results.speed Ultralytics   |
| end_to_end_ms                                             | Durasi keseluruhan *callback*                        |
| process_cpu_percent, process_rss_bytes                    | Penggunaan CPU dan RSS proses detektor               |
| detection_count, tracked_count, n_ball, n_gawang, n_robot | Jumlah deteksi, deteksi ber-ID, dan jumlah per kelas |
| is_warmup, error                                          | Penanda *frame warm-up* dan pesan *error*            |

Pada sisi pelatihan, Ultralytics menulis satu baris ke berkas results.csv pada akhir setiap *epoch*. Baris tersebut memuat *loss* pada TRAIN dan VAL, *precision*, *recall*, mAP50, mAP50-95, serta laju belajar (Ultralytics, n.d.b). Kolom yang tercatat bergantung pada fungsi objektif setiap metode, seperti disajikan pada Tabel 5.3. Akhiran (B) pada nama kolom metrik menandai metrik kotak pembatas (Ultralytics, n.d.e).

**Tabel 5.3** Kolom berkas results.csv pada pelatihan *student*

| **Kolom**                                      | **Isi**                                                                                          | **Metode**               |
|------------------------------------------------|--------------------------------------------------------------------------------------------------|--------------------------|
| epoch                                          | Nomor *epoch*, 1 sampai 100                                                                      | Semua                    |
| time                                           | Waktu sejak pelatihan dimulai (detik)                                                            | Semua                    |
| train/box_loss, train/cls_loss, train/dfl_loss | *Loss* kotak, *loss* kelas, dan DFL berlabel pada TRAIN                                          | *Supervised*, KD hibrida |
| train/dis_loss                                 | Suku KD pada Persamaan 5.6 di TRAIN, sebelum dikalikan ukuran *batch*                            | KD hibrida               |
| train/feature_kd, train/box_kd, train/class_kd | *Loss* fitur, *loss* kotak, dan *loss* kelas KD (Persamaan 5.2 sampai Persamaan 5.4) pada TRAIN  | KD murni                 |
| metrics/precision(B), metrics/recall(B)        | *Precision* dan *recall* VAL pada ambang *confidence* yang memaksimalkan rata-rata F1 antarkelas | Semua                    |
| metrics/mAP50(B), metrics/mAP50-95(B)          | mAP50 dan mAP50-95 VAL                                                                           | Semua                    |
| val/box_loss, val/cls_loss, val/dfl_loss       | *Loss* kotak, *loss* kelas, dan DFL berlabel pada VAL                                            | *Supervised*, KD hibrida |
| val/dis_loss                                   | Selalu 0 karena suku KD tidak dihitung saat validasi                                             | KD hibrida               |
| val/feature_kd, val/box_kd, val/class_kd       | Selalu 0 karena suku KD tidak dihitung saat validasi                                             | KD murni                 |
| lr/pg0, lr/pg1, lr/pg2                         | Laju belajar kelompok bobot dengan *weight decay*, bobot *batch normalization*, dan bias         | Semua                    |

Kolom metrics/mAP50-95(B) juga menentukan *checkpoint* yang disimpan. Ultralytics menghitung *fitness* deteksi sebagai jumlah berbobot *precision*, *recall*, mAP50, dan mAP50-95 dengan bobot 0, 0, 0, dan 1, sehingga *fitness* sama dengan mAP50-95 VAL (Ultralytics, n.d.e). Bobot pada *epoch* dengan *fitness* tertinggi disimpan sebagai best.pt dan bobot *epoch* terakhir sebagai last.pt, sedangkan *patience* menghentikan pelatihan lebih awal bila metrik VAL tidak membaik selama jumlah *epoch* yang ditetapkan (Ultralytics, n.d.b). Seluruh *checkpoint student* yang dievaluasi pada Bab 6 adalah best.pt. *Precision* dan *recall* pada results.csv berbeda dari *precision* dan *recall* pengujian, yang dihitung pada ambang *confidence* tetap 0,25.

## 5.2 Implementasi Sistem

Implementasi dijelaskan dalam dua bagian, yaitu perangkat keras dan perangkat lunak. Kode program dicantumkan hanya pada bagian yang menentukan hasil penelitian, yaitu definisi *student*, fungsi objektif KD hibrida, serta pemuatan model dan *callback* inferensi pada *node* deteksi. Nomor baris pada setiap kode program dihitung dari awal potongan, bukan dari awal berkas. Baris yang melebihi lebar kolom dipotong menjadi beberapa baris tanpa mengubah isinya dan tetap memakai satu nomor baris.

### 5.2.1 Implementasi Perangkat Keras

#### 5.2.1.1 Implementasi Tubuh Robot

**Gambar 5.15** Implementasi tubuh robot tampak depan dan samping

Tubuh robot dipakai dalam konfigurasi bawaan OP3 tanpa perubahan mekanik. Kamera C920 terpasang pada kepala, komputer *onboard* berada di badan, dan seluruh aktuator terhubung ke OpenCR. Robot yang dipakai ditunjukkan pada Gambar 5.15 saat berada pada tatakan, yaitu tampak depan (Gambar 5.15a) dan tampak samping (Gambar 5.15b). Menurut pengukuran penulis, tinggi robot beserta tatakan sekitar 67 cm dan lebar tampak samping sekitar 30 cm.

#### 5.2.1.2 Implementasi Rangkaian Elektronika

Rangkaian elektronika mengikuti susunan bawaan OP3, yaitu komputer *onboard*, U2D2, OpenCR, aktuator, dan kamera seperti pada Gambar 5.4 dan Gambar 5.8. Penelitian ini tidak menambah sensor atau papan elektronika baru.

Susunan rangkaian elektronika OP3 dari sisi depan, belakang, dan atas disajikan pada Gambar 5.16 sampai Gambar 5.18, dengan uraian setiap sisi mengikuti Brilliant (2024). Gambar 5.16 memperlihatkan sisi depan, tempat U2D2 terhubung ke komputer *onboard* serta tampak tombol daya dan *port* USB komputer *onboard*.

**Gambar 5.16** Rangkaian elektronika tampak depan

Gambar 5.17 memperlihatkan sisi belakang, yang memuat sakelar OpenCR, *port* USB, Ethernet, HDMI, kipas, serta *power jack* OpenCR dan komputer *onboard*. Kedua *power jack* inilah yang menerima adaptor 12 V dan 19 V selama pengujian.

**Gambar 5.17** Rangkaian elektronika tampak belakang

Gambar 5.18 memperlihatkan sisi atas, yaitu OpenCR beserta *port* *servo*, sakelar, sambungan baterai, dan U2D2 yang terhubung melalui kabel RS-485.

**Gambar 5.18** Rangkaian elektronika tampak atas

### 5.2.2 Implementasi Perangkat Lunak

#### 5.2.2.1 Implementasi Model Student

*Student* didefinisikan dalam berkas YAML Ultralytics pada Kode Program 5.1. Hasilnya adalah model berparameter 810.649 dengan 2,43 GFLOPs (miliar operasi *floating point* untuk satu kali inferensi) pada masukan 640, dibandingkan dengan 2.590.425 parameter dan 6,50 GFLOPs pada *teacher*. Kedua jumlah parameter ini dihitung sebelum *Conv-BN fusion*, yaitu penggabungan setiap lapisan konvolusi dengan lapisan *batch normalization* sesudahnya menjadi satu konvolusi saat model disiapkan untuk inferensi. Ukuran *checkpoint* *student* sekitar 1,82 MiB, sedangkan *teacher* sekitar 5,23 MiB (5.481.875 bait).

**Kode Program 5.1** Konfigurasi model *student*

<table>
<colgroup>
<col style="width: 7%" />
<col style="width: 92%" />
</colgroup>
<thead>
<tr class="header">
<th><pre><code>No</code></pre></th>
<th><pre><code>Kode Program</code></pre></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><pre><code></code></pre></td>
<td><pre><code>models/yolo11_tiny_kd.yaml</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>1</code></pre></td>
<td><pre><code>nc: 3</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>2</code></pre></td>
<td><pre><code>scale: t</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>3</code></pre></td>
<td><pre><code>scales:</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>4</code></pre></td>
<td><pre><code>  t: [0.50, 0.125, 1024]</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>5</code></pre></td>
<td><pre><code></code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>6</code></pre></td>
<td><pre><code>backbone:</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>7</code></pre></td>
<td><pre><code>  - [-1, 1, Conv, [64, 3, 2]]</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>8</code></pre></td>
<td><pre><code>  - [-1, 1, Conv, [128, 3, 2]]</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>9</code></pre></td>
<td><pre><code>  - [-1, 2, C3k2, [256, false, 0.25]]</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>10</code></pre></td>
<td><pre><code>  - [-1, 1, Conv, [256, 3, 2]]</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>11</code></pre></td>
<td><pre><code>  - [-1, 2, C3k2, [512, false, 0.25]]</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>12</code></pre></td>
<td><pre><code>  - [-1, 1, Conv, [512, 3, 2]]</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>13</code></pre></td>
<td><pre><code>  - [-1, 2, C3k2, [512, true]]</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>14</code></pre></td>
<td><pre><code>  - [-1, 1, Conv, [1024, 3, 2]]</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>15</code></pre></td>
<td><pre><code>  - [-1, 2, C3k2, [1024, true]]</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>16</code></pre></td>
<td><pre><code>  - [-1, 1, SPPF, [1024, 5]]</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>17</code></pre></td>
<td><pre><code>  - [-1, 2, C2PSA, [1024]]</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>18</code></pre></td>
<td><pre><code></code></pre></td>
</tr>
<tr class="even">
<td><pre><code>19</code></pre></td>
<td><pre><code>head:</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>20</code></pre></td>
<td><pre><code>  - [-1, 1, nn.Upsample, [null, 2, nearest]]</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>21</code></pre></td>
<td><pre><code>  - [[-1, 6], 1, Concat, [1]]</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>22</code></pre></td>
<td><pre><code>  - [-1, 2, C3k2, [512, false]]</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>23</code></pre></td>
<td><pre><code>  - [-1, 1, nn.Upsample, [null, 2, nearest]]</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>24</code></pre></td>
<td><pre><code>  - [[-1, 4], 1, Concat, [1]]</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>25</code></pre></td>
<td><pre><code>  - [-1, 2, C3k2, [256, false]]</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>26</code></pre></td>
<td><pre><code>  - [-1, 1, Conv, [256, 3, 2]]</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>27</code></pre></td>
<td><pre><code>  - [[-1, 13], 1, Concat, [1]]</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>28</code></pre></td>
<td><pre><code>  - [-1, 2, C3k2, [512, false]]</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>29</code></pre></td>
<td><pre><code>  - [-1, 1, Conv, [512, 3, 2]]</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>30</code></pre></td>
<td><pre><code>  - [[-1, 10], 1, Concat, [1]]</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>31</code></pre></td>
<td><pre><code>  - [-1, 2, C3k2, [1024, true]]</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>32</code></pre></td>
<td><pre><code>  - [[16, 19, 22], 1, Detect, [nc]]</code></pre></td>
</tr>
</tbody>
</table>

Baris 1 menetapkan jumlah kelas, yaitu bola, gawang, dan robot.

Baris 2 sampai 4 memilih skala t dengan faktor kedalaman 0,50, faktor lebar 0,125, dan batas kanal 1024. Skala nano yang digunakan *teacher* memiliki faktor kedalaman yang sama dan faktor lebar 0,25, sehingga lebar kanal *student* menjadi separuhnya.

Baris 6 sampai 17 mendefinisikan *backbone*. Setiap baris berisi indeks masukan, jumlah pengulangan, jenis modul, dan argumen modul. Lapisan Conv dengan langkah 2 menurunkan resolusi, sedangkan SPPF dan C2PSA berada di ujung *backbone*.

Baris 19 sampai 31 berada pada bagian *head* berkas YAML dan berfungsi sebagai *neck*. Bagian ini menaikkan resolusi dengan nn.Upsample, lalu menggabungkan fitur dari *backbone* melalui Concat.

Baris 32 menempatkan *head* Detect pada lapisan 16, 19, dan 22, yaitu keluaran P3, P4, dan P5. Ketiga lapisan ini juga menjadi titik pengambilan fitur untuk distilasi.

#### 5.2.2.2 Implementasi Fungsi Objektif KD Hibrida

Fungsi objektif KD diimplementasikan dalam skrip train_kd.py sebagai pengganti metode *loss* pada kelas DistillationModel milik Ultralytics. Nilai bobot dan temperatur dibaca dari berkas konfigurasi pada Kode Program 5.2, sedangkan perhitungan *loss* disajikan pada Kode Program 5.3. *Teacher* dimuat dari *checkpoint* FP32 hasil pelatihan sebelumnya yang alamatnya tercatat pada baris awal berkas konfigurasi. Pemanggilan pelatihan yang memasang fungsi *loss* ini disajikan pada Kode Program E.1 di Lampiran E.

**Kode Program 5.2** Konfigurasi pelatihan KD hibrida

<table>
<colgroup>
<col style="width: 7%" />
<col style="width: 92%" />
</colgroup>
<thead>
<tr class="header">
<th><pre><code>No</code></pre></th>
<th><pre><code>Kode Program</code></pre></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><pre><code></code></pre></td>
<td><pre><code>configs/kd_hybrid_full.yaml</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>1</code></pre></td>
<td><pre><code>distillation:</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>2</code></pre></td>
<td><pre><code>  mode: hybrid_full</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>3</code></pre></td>
<td><pre><code>  dis: 1.0</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>4</code></pre></td>
<td><pre><code>  feature_weight: 1.0</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>5</code></pre></td>
<td><pre><code>  box_weight: 1.0</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>6</code></pre></td>
<td><pre><code>  class_weight: 1.0</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>7</code></pre></td>
<td><pre><code>  temperature: 2.0</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>8</code></pre></td>
<td><pre><code></code></pre></td>
</tr>
<tr class="even">
<td><pre><code>9</code></pre></td>
<td><pre><code>training:</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>10</code></pre></td>
<td><pre><code>  epochs: 100</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>11</code></pre></td>
<td><pre><code>  batch: 16</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>12</code></pre></td>
<td><pre><code>  workers: 2</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>13</code></pre></td>
<td><pre><code>  imgsz: 640</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>14</code></pre></td>
<td><pre><code>  device: &quot;0&quot;</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>15</code></pre></td>
<td><pre><code>  seed: 42</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>16</code></pre></td>
<td><pre><code>  optimizer: AdamW</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>17</code></pre></td>
<td><pre><code>  lr0: 0.001</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>18</code></pre></td>
<td><pre><code>  lrf: 0.01</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>19</code></pre></td>
<td><pre><code>  warmup_epochs: 3.0</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>20</code></pre></td>
<td><pre><code>  weight_decay: 0.0005</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>21</code></pre></td>
<td><pre><code>  close_mosaic: 10</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>22</code></pre></td>
<td><pre><code>  amp: false</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>23</code></pre></td>
<td><pre><code>  patience: 30</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>24</code></pre></td>
<td><pre><code>  pretrained: false</code></pre></td>
</tr>
</tbody>
</table>

Baris 1 sampai 7 memilih mode hybrid_full dan menetapkan bobot fitur, kotak, dan kelas sebesar 1,0 serta temperatur 2,0 sesuai Persamaan 5.4 dan Persamaan 5.5. Baris 3 mengisi argumen dis Ultralytics. Pada mode hybrid_full, argumen ini tidak dipakai untuk menghitung *loss* pelatihan karena fungsi *loss* bawaan digantikan Kode Program 5.3, yang memakai feature_weight. Nilainya disamakan dengan bobot fitur, dan skrip pelatihan menolak konfigurasi yang nilainya berbeda, agar catatan konfigurasi setiap *run* tidak bertentangan. Pada varian KD hibrida fitur, dis bernilai 6,0 dan menjadi bobot *loss* fitur bawaan Ultralytics.

Baris 9 sampai 24 berisi pengaturan pelatihan yang sama untuk semua varian *student*, yaitu 100 *epoch*, *batch* 16, ukuran masukan 640, *optimizer* AdamW, dan tanpa bobot *pretrained*. Pelatihan memakai FP32 karena AMP dimatikan. Berkas ini memuat *seed* 42; *run* dengan *seed* lain hanya berbeda pada nilai *seed*.

**Kode Program 5.3** Fungsi *loss* KD hibrida

<table>
<colgroup>
<col style="width: 7%" />
<col style="width: 92%" />
</colgroup>
<thead>
<tr class="header">
<th><pre><code>No</code></pre></th>
<th><pre><code>Kode Program</code></pre></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><pre><code></code></pre></td>
<td><pre><code>scripts/train_kd.py, fungsi hybrid_full_loss</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>1</code></pre></td>
<td><pre><code>def hybrid_full_loss(self, batch, preds=None):</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>2</code></pre></td>
<td><pre><code>    if not self.training:</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>3</code></pre></td>
<td><pre><code>        return ORIGINAL_DISTILLATION_LOSS(self, batch, preds)</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>4</code></pre></td>
<td><pre><code></code></pre></td>
</tr>
<tr class="even">
<td><pre><code>5</code></pre></td>
<td><pre><code>    self._teacher_feats.clear()</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>6</code></pre></td>
<td><pre><code>    self._student_feats.clear()</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>7</code></pre></td>
<td><pre><code>    with torch.no_grad():</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>8</code></pre></td>
<td><pre><code>        self.teacher_model(batch[&quot;img&quot;])</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>9</code></pre></td>
<td><pre><code>    student_preds = self.student_model(batch[&quot;img&quot;])</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>10</code></pre></td>
<td><pre><code>    regular_loss, loss_items = self.student_model.loss(batch,
        student_preds)</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>11</code></pre></td>
<td><pre><code></code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>12</code></pre></td>
<td><pre><code>    teacher_head = self._teacher_feats[self.feats_idx[-1]]</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>13</code></pre></td>
<td><pre><code>    student_head = self._student_feats[self.feats_idx[-1]]</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>14</code></pre></td>
<td><pre><code>    teacher_scores = (</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>15</code></pre></td>
<td><pre><code>        self.decouple_outputs(teacher_head,
            branch=&quot;one2many&quot;)[&quot;scores&quot;]</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>16</code></pre></td>
<td><pre><code>        + self.decouple_outputs(teacher_head,
            branch=&quot;one2one&quot;)[&quot;scores&quot;]</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>17</code></pre></td>
<td><pre><code>    ) / 2</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>18</code></pre></td>
<td><pre><code>    neck_features = [self._teacher_feats[index]
        for index in self.feats_idx[:-1]]</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>19</code></pre></td>
<td><pre><code>    score_parts = torch.split(</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>20</code></pre></td>
<td><pre><code>        teacher_scores,</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>21</code></pre></td>
<td><pre><code>        [feature.shape[-2] * feature.shape[-1]
            for feature in neck_features],</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>22</code></pre></td>
<td><pre><code>        dim=-1,</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>23</code></pre></td>
<td><pre><code>    )</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>24</code></pre></td>
<td><pre><code>    teacher_scores = tuple(part.sigmoid().max(dim=1,
        keepdim=True).values for part in score_parts)</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>25</code></pre></td>
<td><pre><code></code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>26</code></pre></td>
<td><pre><code>    feature_loss = torch.zeros((), device=batch[&quot;img&quot;].device)</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>27</code></pre></td>
<td><pre><code>    for level, feature_index in enumerate(self.feats_idx[:-1]):</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>28</code></pre></td>
<td><pre><code>        teacher_feature = self.decouple_outputs(
            self._teacher_feats[feature_index])</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>29</code></pre></td>
<td><pre><code>        student_feature = self.projector[level](
            self.decouple_outputs(
            self._student_feats[feature_index]))</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>30</code></pre></td>
<td><pre><code>        feature_loss = feature_loss + self.loss_sl2(</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>31</code></pre></td>
<td><pre><code>            student_feature, teacher_feature, feat_idx=level,
                teacher_scores=teacher_scores</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>32</code></pre></td>
<td><pre><code>        )</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>33</code></pre></td>
<td><pre><code></code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>34</code></pre></td>
<td><pre><code>    teacher_branches = head_branches(self.decouple_outputs(
        teacher_head))</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>35</code></pre></td>
<td><pre><code>    student_branches = head_branches(self.decouple_outputs(
        student_head))</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>36</code></pre></td>
<td><pre><code>    if not teacher_branches \
        or len(teacher_branches) != len(student_branches):</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>37</code></pre></td>
<td><pre><code>        raise KDRunError(
            &quot;Teacher and student Detect head output branches do &quot;
            &quot;not match.&quot;)</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>38</code></pre></td>
<td><pre><code>    box_losses: list[torch.Tensor] = []</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>39</code></pre></td>
<td><pre><code>    class_losses: list[torch.Tensor] = []</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>40</code></pre></td>
<td><pre><code>    for teacher_branch, student_branch in zip(teacher_branches,
        student_branches):</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>41</code></pre></td>
<td><pre><code>        teacher_boxes = teacher_branch[&quot;boxes&quot;].detach().float()</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>42</code></pre></td>
<td><pre><code>        student_boxes = student_branch[&quot;boxes&quot;].float()</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>43</code></pre></td>
<td><pre><code>        teacher_logits = teacher_branch[&quot;scores&quot;].detach().float()</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>44</code></pre></td>
<td><pre><code>        student_logits = student_branch[&quot;scores&quot;].float()</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>45</code></pre></td>
<td><pre><code>        if teacher_boxes.shape != student_boxes.shape \
            or teacher_logits.shape != student_logits.shape:</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>46</code></pre></td>
<td><pre><code>            raise KDRunError(
                &quot;Teacher/student Detect output shapes differ&quot;)</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>47</code></pre></td>
<td><pre><code>        box_losses.append(F.smooth_l1_loss(student_boxes,
            teacher_boxes))</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>48</code></pre></td>
<td><pre><code>        soft_targets = torch.sigmoid(teacher_logits / temperature)</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>49</code></pre></td>
<td><pre><code>        class_losses.append(</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>50</code></pre></td>
<td><pre><code>            F.binary_cross_entropy_with_logits(
                student_logits / temperature, soft_targets)</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>51</code></pre></td>
<td><pre><code>            * (temperature**2)</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>52</code></pre></td>
<td><pre><code>        )</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>53</code></pre></td>
<td><pre><code>    box_loss = torch.stack(box_losses).mean()</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>54</code></pre></td>
<td><pre><code>    class_loss = torch.stack(class_losses).mean()</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>55</code></pre></td>
<td><pre><code>    kd_loss = feature_weight * feature_loss \
        + box_weight * box_loss + class_weight * class_loss</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>56</code></pre></td>
<td><pre><code>    # Validator Ultralytics menambahkan tensor ini in-place;
    # bentuknya harus</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>57</code></pre></td>
<td><pre><code>    # sama dengan dis_loss bawaan, yaitu satu elemen, pada train
    # dan VAL.</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>58</code></pre></td>
<td><pre><code>    loss_items[&quot;dis_loss&quot;] = kd_loss.detach().reshape(1)</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>59</code></pre></td>
<td><pre><code>    return torch.cat([regular_loss,
        (kd_loss * batch[&quot;img&quot;].shape[0]).reshape(1)]), loss_items</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>60</code></pre></td>
<td><pre><code></code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>61</code></pre></td>
<td><pre><code>DistillationModel.loss = hybrid_full_loss</code></pre></td>
</tr>
</tbody>
</table>

Baris 1 sampai 3 mendefinisikan fungsi *loss*. Saat model tidak dalam mode pelatihan, fungsi menggunakan *loss* bawaan agar perhitungan pada validasi tidak berubah.

Baris 5 sampai 10 mengosongkan penyimpan fitur, menjalankan *teacher* tanpa perhitungan gradien, menjalankan *student*, lalu menghitung *loss* deteksi berlabel bawaan Ultralytics.

Baris 12 sampai 24 mengambil keluaran *head* kedua model, mengambil skor kelas *teacher*, lalu membaginya menurut skala P3, P4, dan P5. Skor maksimum setelah *sigmoid* pada setiap posisi menjadi bobot *anchor point* menurut Persamaan 5.1. Keluaran *head* YOLO11 pada pelatihan tidak memiliki cabang one2many dan one2one, sehingga kedua pemanggilan pada baris 15 dan 16 mengembalikan skor yang sama dan rata-ratanya pada baris 17 sama dengan skor tersebut. Dengan alasan yang sama, fungsi head_branches pada baris 34 dan 35 hanya mengembalikan satu cabang. Bentuk ini dipertahankan agar fungsi yang sama tetap dapat dipakai pada *head* yang memiliki dua cabang.

Baris 26 sampai 32 menghitung *loss* fitur pada ketiga skala. Fitur *student* diproyeksikan ke jumlah kanal *teacher* oleh *projector*, lalu dibandingkan dengan fitur *teacher* menggunakan bobot *anchor point* (Persamaan 5.2).

Baris 34 sampai 52 menghitung *loss* kotak dengan Smooth L1 (Persamaan 5.3) dan *loss* kelas dengan BCE bertemperatur yang dikalikan kuadrat temperatur (Persamaan 5.4). Keluaran *teacher* dilepas dari graf gradien sehingga hanya *student* yang diperbarui. Baris 36, 37, 45, dan 46 menghentikan pelatihan bila bentuk keluaran kedua model berbeda.

Baris 53 sampai 59 menggabungkan *loss* kotak dan kelas dari *head* Detect, menjumlahkan ketiga suku KD sesuai bobotnya, lalu menambahkannya pada *loss* berlabel setelah dikalikan ukuran *batch* (Persamaan 5.6).

Baris 61 memasang fungsi ini sebagai metode *loss* DistillationModel sebelum pelatihan dimulai.

#### 5.2.2.3 Implementasi Node Deteksi

*Node* deteksi diimplementasikan dalam skrip op3_pytorch_detector.py dan dijalankan dengan interpreter Python 3.12 yang dapat mengimpor modul ROS 2 Jazzy sekaligus PyTorch dan Ultralytics. Parameter yang dipakai pada pengujian disajikan pada Tabel 5.4. Ambang *runtime* 0,25 dan 0,45 merupakan parameter eksplisit dan berbeda dari ambang evaluasi *offline* (*confidence floor* 0,001 dan NMS 0,7). *Node* hanya menerima citra dan melakukan *publish* hasil; tidak ada antarmuka ke *servo* atau modul gerak.

**Tabel 5.4** Parameter *node* deteksi pada pengujian

| **Parameter**                            | **Nilai**                       | **Kegunaan**                             |
|------------------------------------------|---------------------------------|------------------------------------------|
| model_variant                            | teacher, hybrid, supervised, kd | Memilih *checkpoint* terdaftar           |
| input_topic                              | /thesis/image_raw               | *Topic* citra kamera                     |
| imgsz                                    | 640                             | Ukuran sisi masukan model                |
| confidence_threshold                     | 0,25                            | Ambang *confidence* *runtime*            |
| iou_threshold                            | 0,45                            | Ambang IoU NMS *runtime*                 |
| enable_tracking, tracker_config          | true, botsort.yaml              | Asosiasi ID BoT-SORT                     |
| torch_num_threads, torch_interop_threads | 4, 2                            | Jumlah *thread* PyTorch                  |
| warmup_frames, duration_s                | 30, 60                          | *Warm-up* dan *measurement window*       |
| publish_debug_image                      | true                            | Melakukan *publish* *preview* beranotasi |
| experiment_condition                     | servo_idle atau walking         | Label kondisi dari operator              |

Asal nilai pada Tabel 5.4 adalah sebagai berikut. Ukuran masukan 640 sama dengan ukuran citra pelatihan. Ambang *confidence* 0,25 adalah nilai bawaan mode *predict* Ultralytics (Ultralytics, n.d.g), sedangkan ambang IoU NMS 0,45 mengikuti *node* visi yang dipakai tim ROBOTIIK Divisi Humanoid pada OP3 agar keluaran sistem sama dengan sistem yang sudah berjalan. Jumlah *thread* 4 dan 2 dipilih agar sebagian CPU tetap tersedia untuk *gait* dan *preview*; sapuan jumlah *thread* tidak dilakukan. *Warm-up* 30 *frame* dan *measurement window* 60 detik ditetapkan sebelum pengujian dan dipakai sama untuk semua model.

Pemuatan model saat *node* dimulai disajikan pada Kode Program 5.4. Bagian ini dijalankan sekali setelah keberadaan *checkpoint* dan pemetaan kelas pada berkas konfigurasi data diperiksa.

**Kode Program 5.4** Pemuatan model pada *node* deteksi

<table>
<colgroup>
<col style="width: 7%" />
<col style="width: 92%" />
</colgroup>
<thead>
<tr class="header">
<th><pre><code>No</code></pre></th>
<th><pre><code>Kode Program</code></pre></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><pre><code></code></pre></td>
<td><pre><code>scripts/op3_pytorch_detector.py, metode __init__</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>1</code></pre></td>
<td><pre><code>if self.requested_torch_threads &gt; 0:</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>2</code></pre></td>
<td><pre><code>    torch.set_num_threads(self.requested_torch_threads)</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>3</code></pre></td>
<td><pre><code>if self.requested_torch_interop_threads &gt; 0:</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>4</code></pre></td>
<td><pre><code>    torch.set_num_interop_threads(
        self.requested_torch_interop_threads)</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>5</code></pre></td>
<td><pre><code>if str(torch.__version__).startswith(&quot;2.4&quot;) is False:</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>6</code></pre></td>
<td><pre><code>    self.get_logger().warning(
        f&quot;PyTorch runtime is {torch.__version__}; verify &quot;
        &quot;checkpoint compatibility&quot;)</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>7</code></pre></td>
<td><pre><code>self.model = ultralytics.YOLO(str(self.model_path), task=&quot;detect&quot;)</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>8</code></pre></td>
<td><pre><code>checkpoint_names = {int(k): str(v) for k,
    v in self.model.names.items()}</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>9</code></pre></td>
<td><pre><code>if checkpoint_names != EXPECTED_NAMES:</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>10</code></pre></td>
<td><pre><code>    raise ValueError(
        f&quot;Checkpoint class mapping mismatch: {checkpoint_names}&quot;)</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>11</code></pre></td>
<td><pre><code>self.model.model.eval()</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>12</code></pre></td>
<td><pre><code>self.model.to(&quot;cpu&quot;)</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>13</code></pre></td>
<td><pre><code>self.model.model.float()</code></pre></td>
</tr>
</tbody>
</table>

Baris 1 sampai 4 menetapkan jumlah *thread* PyTorch dari parameter *node*, yaitu 4 *thread* operasi dan 2 *thread* antaroperasi pada pengujian. Nilai ini berlaku saat inisialisasi. *Replay* pada Subbab 6.5 menunjukkan bahwa inisialisasi *backend* CPU Ultralytics pada inferensi pertama dapat mengubah jumlah *thread* operasi.

Baris 5 dan 6 memberi peringatan bila versi PyTorch di robot berbeda dari versi yang dipakai saat *checkpoint* disimpan.

Baris 7 sampai 10 memuat *checkpoint* dan menghentikan *node* bila pemetaan kelas di dalamnya berbeda dari urutan bola, gawang, dan robot.

Baris 11 sampai 13 menempatkan model pada mode evaluasi, pada CPU, dan dalam presisi FP32.

Inti *callback* yang dijalankan untuk setiap *frame* disajikan pada Kode Program 5.5. Sebelum bagian ini, *callback* mengubah pesan citra ROS 2 menjadi larik BGR dengan cv_bridge dan memeriksa bahwa larik tersebut tidak kosong dan memiliki tiga kanal. Bagian *callback* sesudahnya, yang mengirim hasil deteksi dan mencatat data *runtime*, disajikan pada Kode Program E.2 di Lampiran E.

**Kode Program 5.5** Inferensi pada *callback* *node* deteksi

<table>
<colgroup>
<col style="width: 7%" />
<col style="width: 92%" />
</colgroup>
<thead>
<tr class="header">
<th><pre><code>No</code></pre></th>
<th><pre><code>Kode Program</code></pre></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><pre><code></code></pre></td>
<td><pre><code>scripts/op3_pytorch_detector.py, metode on_image</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>1</code></pre></td>
<td><pre><code>inference = self.model.track \
    if self.enable_tracking else self.model.predict</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>2</code></pre></td>
<td><pre><code>inference_options = {</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>3</code></pre></td>
<td><pre><code>    &quot;source&quot;: frame, &quot;imgsz&quot;: self.imgsz, &quot;batch&quot;: 1,
        &quot;device&quot;: &quot;cpu&quot;,</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>4</code></pre></td>
<td><pre><code>    &quot;conf&quot;: self.conf, &quot;iou&quot;: self.iou, &quot;verbose&quot;: False,
        &quot;save&quot;: False, &quot;plots&quot;: False,</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>5</code></pre></td>
<td><pre><code>    &quot;stream&quot;: False, &quot;max_det&quot;: 300,</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>6</code></pre></td>
<td><pre><code>}</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>7</code></pre></td>
<td><pre><code>if self.enable_tracking:</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>8</code></pre></td>
<td><pre><code>    inference_options.update({&quot;tracker&quot;: self.tracker_config,
        &quot;persist&quot;: True})</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>9</code></pre></td>
<td><pre><code>results = inference(**inference_options)</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>10</code></pre></td>
<td><pre><code>result = results[0]</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>11</code></pre></td>
<td><pre><code>speed = result.speed</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>12</code></pre></td>
<td><pre><code>detections = Detection2DArray()</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>13</code></pre></td>
<td><pre><code>detections.header = message.header</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>14</code></pre></td>
<td><pre><code>boxes = result.boxes</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>15</code></pre></td>
<td><pre><code>track_ids = track_ids_for_boxes(boxes, self.enable_tracking)</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>16</code></pre></td>
<td><pre><code>class_counts = {&quot;ball&quot;: 0, &quot;gawang&quot;: 0, &quot;robot&quot;: 0}</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>17</code></pre></td>
<td><pre><code>tracked_count = 0</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>18</code></pre></td>
<td><pre><code>if boxes is not None:</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>19</code></pre></td>
<td><pre><code>    for index, box in enumerate(boxes):</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>20</code></pre></td>
<td><pre><code>        class_id = int(box.cls.item())</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>21</code></pre></td>
<td><pre><code>        class_name = EXPECTED_NAMES[class_id]</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>22</code></pre></td>
<td><pre><code>        confidence = float(box.conf.item())</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>23</code></pre></td>
<td><pre><code>        x1, y1, x2, y2 = [float(v) for v in box.xyxy[0].tolist()]</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>24</code></pre></td>
<td><pre><code>        track_id = track_ids[index]</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>25</code></pre></td>
<td><pre><code>        detection = Detection2D()</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>26</code></pre></td>
<td><pre><code>        detection.id = detection_identifier(class_name, track_id)</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>27</code></pre></td>
<td><pre><code>        detection.header = message.header</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>28</code></pre></td>
<td><pre><code>        detection.bbox.center.position.x = (x1 + x2) / 2.0</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>29</code></pre></td>
<td><pre><code>        detection.bbox.center.position.y = (y1 + y2) / 2.0</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>30</code></pre></td>
<td><pre><code>        detection.bbox.size_x = max(0.0, x2 - x1)</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>31</code></pre></td>
<td><pre><code>        detection.bbox.size_y = max(0.0, y2 - y1)</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>32</code></pre></td>
<td><pre><code>        hypothesis = ObjectHypothesisWithPose()</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>33</code></pre></td>
<td><pre><code>        hypothesis.hypothesis.class_id = \
            f&quot;{class_id}:{EXPECTED_NAMES[class_id]}&quot;</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>34</code></pre></td>
<td><pre><code>        hypothesis.hypothesis.score = confidence</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>35</code></pre></td>
<td><pre><code>        detection.results.append(hypothesis)</code></pre></td>
</tr>
</tbody>
</table>

Baris 1 memilih fungsi *track* bila pelacakan aktif dan fungsi *predict* bila tidak aktif.

Baris 2 sampai 8 menyusun argumen inferensi, yaitu ukuran masukan 640, *batch* 1, CPU, ambang *confidence* dan IoU *runtime*, serta berkas konfigurasi BoT-SORT dengan status pelacak yang dipertahankan antar-*frame*.

Baris 9 sampai 11 menjalankan inferensi dan mengambil waktu tahap *preprocess*, inferensi, dan *postprocess* dari Results.speed untuk dicatat pada *log*.

Baris 12 sampai 17 menyiapkan pesan Detection2DArray dengan *header* yang sama dengan citra masukan, sehingga *timestamp* deteksi dapat dicocokkan dengan *timestamp* kamera.

Baris 18 sampai 35 mengubah setiap kotak prediksi dari koordinat sudut menjadi titik pusat dan ukuran, lalu mengisi ID kelas, nama kelas, *confidence*, dan ID pelacakan ke dalam pesan Detection2D.

Setelah seluruh kotak diproses, pesan hasil di-*publish* pada /vision/detections. Bila publish_debug_image aktif, citra beranotasi dari result.plot() di-*publish* pada /vision/debug_image. *Callback* kemudian menulis satu baris CSV per *frame* sesuai kolom pada Tabel 5.2.
