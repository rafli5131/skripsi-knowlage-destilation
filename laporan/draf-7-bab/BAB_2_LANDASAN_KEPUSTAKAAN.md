# BAB 2 LANDASAN KEPUSTAKAAN

> Isi berkas ini disalin dari naskah skripsi **Skripsi_KD_OP3_v79 (16 Desember 2026)**. Sumber kebenaran tetap berkas DOCX dan PDF di `E:\Kuliah\Thesis\Laporan\Skripsi\`. Gambar tidak disertakan; keterangan gambar tetap dicantumkan supaya nomor dan rujukannya dapat dicocokkan dengan PDF.

## 2.1 Kajian Pustaka

Subbab ini merangkum penelitian terdahulu yang paling dekat dengan penelitian ini dalam dua kelompok, yaitu penelitian KD pada detektor objek dan penelitian deteksi objek pada robot humanoid. Ringkasan kedua kelompok disajikan pada Tabel 2.1 dan Tabel 2.2, sedangkan posisi penelitian ini dijelaskan pada Subbab 2.1.3.

### 2.1.1 Penelitian KD pada Detektor Objek

Penelitian KD pada keluarga YOLO berbeda dalam pasangan *teacher* dan *student*, sinyal yang didistilasi, dan perangkat pengujian. Saltık, et al. (2025) mendistilasi YOLO11x ke YOLO11n untuk deteksi gulma dengan CWD dan *masked generative distillation* (MGD), lalu menguji *student* pada NVIDIA Jetson Orin Nano dan Raspberry Pi 5. Jung dan Nam (2025) memakai YOLOv11-M sebagai *teacher* serta YOLOv11-S dan YOLOv11-N sebagai *student*, dengan gabungan *mean squared error* (MSE) untuk keselarasan spasial dan divergensi Kullback-Leibler (KL) untuk distribusi per kanal pada peta fitur. Arik dan Ağgül (2026) membandingkan KD dengan *pseudo-labeling* untuk *student* YOLOv11-N dari *teacher* YOLOv11-L; hasil terbaiknya, mAP50 0,81 yang mendekati *teacher* (0,84), diperoleh dengan *pseudo-labeling*.

Penelitian lain memadukan KD dengan teknik kompresi atau menggunakan *student* dari keluarga arsitektur yang berbeda. Sabaghian, Keyvanrad, dan Moghadami (2025) memangkas kanal YOLOv8m lalu memulihkan akurasinya dengan CWD dari model asal, sehingga parameter turun dari 25,85 juta menjadi 6,85 juta, *average precision* (AP) pada ambang IoU 0,50, atau AP50, berkurang 2,7%, dan laju naik dari 26 menjadi 45 FPS pada GPU NVIDIA GeForce GTX 1080. Sharma, et al. (2026) memakai *teacher* YOLOv8-L dan *student* berbasis MobileNetV3-Large dengan tiga sinyal distilasi, lalu menjalankannya pada NVIDIA Jetson Nano. *Student* tersebut mencapai mAP50-95, yaitu rata-rata mAP pada ambang IoU 0,50 sampai 0,95, sebesar 0,386. Di Indonesia, Billy (2019) menaikkan mAP detektor YOLO dengan *feature extractor* MobileNet pada himpunan data PASCAL VOC dari 0,3850 menjadi 0,4215 melalui KD, serta memakai *batchnorm fusion* untuk menaikkan laju dari 8,3 menjadi 16,66 FPS pada laptop dengan CPU i7. Zaini (2024) menerapkan KD pada YOLOv5 untuk 25 kelas rambu lalu lintas dengan mAP50 sebesar 0,953.

Ringkasan ketujuh penelitian tersebut disajikan pada Tabel 2.1. Pengujian kecepatan dilakukan pada GPU, perangkat NVIDIA Jetson, Raspberry Pi, atau laptop, dan tidak satu pun dari ketujuh penelitian ini menguji model hasil KD pada robot humanoid sepak bola.

**Tabel 2.1** Penelitian terdahulu tentang KD pada detektor objek

| **Penelitian**                             | **Objek dan perangkat**                            | ***Teacher* ke *student***                                   | **Metode KD**                                                    | **Metrik dan hasil pokok**                                                     | **Perbedaan dengan penelitian ini**                                     |
|--------------------------------------------|----------------------------------------------------|--------------------------------------------------------------|------------------------------------------------------------------|--------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| Billy (2019)                               | Robot layanan; himpunan data VOC; laptop CPU i7    | *Student* YOLO dengan *feature extractor* MobileNet          | KD pada keluaran bertemperatur; *batchnorm fusion*               | mAP 0,3850 menjadi 0,4215; 8,3 menjadi 16,66 FPS                               | Bukan robot humanoid; YOLO generasi lama                                |
| Zaini (2024)                               | Rambu lalu lintas Indonesia, 25 kelas              | YOLOv5 (varian tidak dirinci pada naskah yang dapat diakses) | KD (rincian metode tidak dirinci pada naskah yang dapat diakses) | mAP50 0,953; inferensi 29 ms                                                   | Domain rambu; tidak diuji pada robot                                    |
| Sabaghian, Keyvanrad, dan Moghadami (2025) | Citra udara VisDrone; GPU GTX 1080                 | YOLOv8m asal ke YOLOv8m terpangkas                           | *Pruning* kanal dan CWD                                          | Parameter 25,85 juta menjadi 6,85 juta; AP50 berkurang 2,7%; 26 menjadi 45 FPS | KD sebagai pemulih *pruning*; GPU                                       |
| Saltık, et al. (2025)                      | Gulma; Jetson Orin Nano dan Raspberry Pi 5         | YOLO11x ke YOLO11n                                           | CWD dan MGD                                                      | mAP50 0,838 menjadi 0,859                                                      | Domain pertanian; tanpa ROS 2                                           |
| Jung dan Nam (2025)                        | Deteksi jatuh pada CCTV                            | YOLOv11-M ke YOLOv11-S dan YOLOv11-N                         | Peta fitur dengan MSE dan KL per kanal                           | mAP naik; waktu proses turun 0,8 ms                                            | Domain pengawasan; bukan robot                                          |
| Arik dan Ağgül (2026)                      | Retakan struktur; Raspberry Pi 3B+ dan Jetson Nano | YOLOv11-L ke YOLOv11-N                                       | KD (label dan *soft target* *teacher*) dan *pseudo-labeling*     | Terbaik *pseudo-labeling*: mAP50 0,81 (*teacher* 0,84)                         | Domain retakan struktur; hasil terbaik dari *pseudo-labeling*, bukan KD |
| Sharma, et al. (2026)                      | MS-COCO dan VisDrone; Jetson Nano                  | YOLOv8-L ke MobileNetV3-Large                                | KL bertemperatur, afinitas kanal, dan *detection fidelity loss*  | mAP50-95 0,386; 61 FPS (FP16)                                                  | *Student* beda keluarga; GPU                                            |

### 2.1.2 Penelitian Deteksi Objek pada Robot Humanoid

Penelitian deteksi objek pada robot humanoid berangkat dari keterbatasan perangkat. Barry, et al. (2019) mendapati Tiny-YOLO hanya mencapai 0,14 FPS pada Raspberry Pi 3 B, lalu merancang xYOLO yang mencapai 9,66 FPS pada perangkat yang sama dengan mengorbankan sebagian akurasi. Fiedler, et al. (2019) membangun *pipeline* visi ROS berbahasa Python yang menggunakan *fully convolutional neural network* (FCNN) untuk bola dan metode konvensional untuk robot serta tiang gawang, dan memproses 8,1 citra per detik pada NVIDIA Jetson TX2. Meneghetti, et al. (2021) membandingkan sejumlah arsitektur jaringan kecil untuk deteksi bola dan mendapati MobileNetV3 memberi keseimbangan yang baik antara mAP dan waktu inferensi pada perangkat terbatas, sedangkan implementasi resmi YOLO tidak cocok untuk CPU. Narayanaswami, et al. (2023) mengembangkan xYOLO dan SSD-MobileNet untuk robot NAO v6 yang memakai CPU Intel Atom E3845; salah satu varian xYOLO mencapai mAP50 0,956 dengan waktu jalan 7,7 ms pada CPU.

Penelitian berikutnya memakai versi YOLO yang lebih baru dan perangkat yang beragam. Bordado, Silveria, dan Laureano (2023) menjalankan YOLOv5 *nano* untuk deteksi dan pelacakan bola pada Intel NUC 11, NVIDIA Jetson Nano, dan Raspberry Pi 4 B; pada validasi, YOLOv5 *small* mencapai mAP50 kelas bola 0,988. Jati, Ilyasa, dan Dominic (2024) membandingkan YOLO-NAS dengan YOLOv8 dan YOLOv7 pada NVIDIA Jetson Nano; YOLOv7 memberi laju *pipeline* tertinggi, 28,9 FPS, sedangkan YOLO-NAS mencapai tingkat keberhasilan 53,3% pada tugas pelacakan bola. Addufairi dan Setyawan (2026) menerapkan YOLO11 dengan TensorRT pada robot BRONE yang menggunakan NVIDIA Jetson Orin Nano dan memperoleh mAP50 0,995 dengan laju 27,61 FPS. Setyawan, et al. (2026) mengembangkan *augmented Haar cascade classifier* pada Intel NUC tanpa GPU dengan ROS; metode ini mencapai akurasi 97% dengan 8,49 ms per *frame*, sedangkan YOLOv5 sebagai pembanding mencapai akurasi 99% tetapi memerlukan 34,4 ms per *frame* dan memori 22,3%.

Dua penelitian memakai ROBOTIS OP3. Lau dan Pottier (2026) menjalankan YOLOv9 pada OP3 dengan prosesor Intel Core i3-6100U dan ROS Kinetic setelah model dikonversi ke ONNX dan OpenVINO serta dikuantisasi, dan memperoleh 4 sampai 8 FPS. Adipratama (2026) memakai YOLOv5 dan Convex Hull pada OP3 dengan Intel NUC7i3BNK dan ROS Noetic; sistemnya mencapai *precision* 0,985, *recall* 1,000, mAP50 0,995, dan mAP50-95 0,961 dengan rata-rata 34,3 FPS, dan penggunaan CPU serta memorinya diukur saat robot diam dan berjalan. Ringkasan penelitian kelompok ini disajikan pada Tabel 2.2.

**Tabel 2.2** Penelitian terdahulu tentang deteksi objek pada robot humanoid

| **Penelitian**            | **Robot dan komputer**                           | **Detektor**                                          | **Perangkat lunak dan *runtime*** | **Metrik dan hasil pokok**                   | **Perbedaan dengan penelitian ini** |
|---------------------------|--------------------------------------------------|-------------------------------------------------------|-----------------------------------|----------------------------------------------|-------------------------------------|
| Barry, et al. (2019)      | Robot humanoid berbiaya rendah; Raspberry Pi 3 B | xYOLO, turunan Tiny-YOLO                              | Tidak dirinci                     | 9,66 FPS (Tiny-YOLO 0,14 FPS)                | Tanpa KD; hanya bola dan gawang     |
| Fiedler, et al. (2019)    | Robot humanoid KidSize; Jetson TX2               | FCNN untuk bola; metode konvensional untuk objek lain | ROS, Python                       | 8,1 citra per detik                          | Tanpa KD; GPU                       |
| Meneghetti, et al. (2021) | Robot bergerak; Core i5, V100, dan Xeon          | MobileNet dan YOLO                                    | Tidak dirinci                     | MobileNetV3 seimbang pada perangkat terbatas | Hanya bola; tanpa KD                |
| Bordado, Silveria, dan Laureano (2023) | Robot humanoid Marta; Intel NUC 11, Jetson Nano, Raspberry Pi 4 B | YOLOv5 *nano* dan *optical flow*                        | Tidak dirinci                           | mAP50 bola 0,988 (YOLOv5 *small*, validasi)           | Tanpa KD                            |
| Narayanaswami, et al. (2023)           | NAO v6; Intel Atom E3845                                          | xYOLO dan SSD-MobileNet                                 | Tidak dirinci                           | mAP50 0,956; 7,7 ms pada CPU                          | Robot NAO; tanpa KD                 |
| Jati, Ilyasa, dan Dominic (2024)       | Robot humanoid sepak bola; Jetson Nano                            | YOLO-NAS, YOLOv8, YOLOv7                                | PyTorch dan TensorRT, FP16              | YOLOv7 28,9 FPS; YOLO-NAS 53,3% berhasil melacak bola | GPU; tanpa KD                       |
| Addufairi dan Setyawan (2026)          | Robot BRONE; Jetson Orin Nano                                     | YOLO11                                                  | TensorRT                                | mAP50 0,995; 27,61 FPS                                | Deteksi manusia; GPU                |
| Setyawan, et al. (2026)                | Robot humanoid; Intel NUC tanpa GPU                               | *Augmented Haar cascade classifier* (pembanding YOLOv5) | ROS                                     | Akurasi 97%; 8,49 ms per *frame*                      | Metode klasik; tanpa KD             |
| Lau dan Pottier (2026)                 | ROBOTIS OP3; Core i3-6100U                                        | YOLOv9-T, YOLOv9-S, YOLOv9-M                            | ROS Kinetic; ONNX, OpenVINO, kuantisasi | 4 sampai 8 FPS                                        | Kuantisasi dan ROS 1; tanpa KD      |
| Adipratama (2026)                      | ROBOTIS OP3; NUC7i3BNK                                            | YOLOv5 dan Convex Hull                                  | ROS Noetic                              | mAP50 0,995; 34,3 FPS                                 | ROS 1; tanpa KD; hanya bola         |

### 2.1.3 Posisi Penelitian

Kedua kelompok penelitian tersebut jarang bersinggungan. Penelitian KD pada keluarga YOLO dievaluasi pada domain di luar sepak bola robot dan umumnya diuji kecepatannya di luar robot, sedangkan penelitian deteksi objek pada robot humanoid belum menggunakan KD. Penelitian ini mengambil posisi di antara keduanya dengan tiga keunikan. Dari sisi data, model dilatih pada citra robot sepak bola dengan tiga kelas dan diperiksa pada citra dari kamera OP3. Dari sisi metode, *student* YOLO11 skala t dilatih dengan KD dari *teacher* YOLO11n memakai pengaturan pelatihan yang sama dengan *student* yang dilatih secara *supervised*, masing-masing dengan tiga *seed* acak, sehingga pengaruh KD dapat dipisahkan dari pengaruh ukuran model dan variasi pelatihan. Dari sisi arsitektur sistem, model dijalankan sebagai *node* ROS 2 Jazzy pada CPU komputer *onboard* OP3 dan diuji saat robot diam dan berjalan. Keunikan ini dinyatakan dalam batas pustaka yang ditelusuri penulis.

## 2.2 Dasar Teori

Subbab ini menguraikan teori yang mendasari penelitian, mulai dari robot yang digunakan sampai metrik pengujian.

### 2.2.1 Robot Humanoid ROBOTIS OP3

ROBOTIS OP3 adalah robot humanoid berukuran kecil buatan ROBOTIS dan merupakan penerus ROBOTIS OP (DARwIn-OP) serta ROBOTIS OP2 (ROBOTIS, n.d.a). DARwIn-OP sendiri dikembangkan sebagai robot humanoid terbuka dengan struktur modular berbasis jaringan dan arsitektur *personal computer* (PC) standar, sehingga sistemnya dapat dikembangkan, mudah dipelihara, memakai lingkungan pengembangan yang lazim, dan terjangkau harganya (Ha, Tamura, dan Asama, 2013).

Spesifikasi produsen OP3 mencakup tinggi sekitar 510 mm, bobot sekitar 3,5 kg, dan 20 derajat kebebasan (*degree of freedom*, DOF) dengan aktuator XM430-W350-R. Pengendali utamanya adalah Intel NUC dengan prosesor Intel Core i3 *dual core* dan RAM 8 GB, *sub-controller*-nya OpenCR, kameranya Logitech C920, dan sensornya meliputi giroskop, akselerometer, serta magnetometer tiga sumbu (ROBOTIS, n.d.a). Unit dalam penelitian ini memakai komputer *onboard* yang berbeda dari spesifikasi tersebut, seperti dijelaskan pada Subbab 1.5. Gambar 2.1 memperlihatkan robot OP3.

**Gambar 2.1** Robot humanoid ROBOTIS OP3

### 2.2.2 RoboCup Humanoid League

RoboCup Humanoid League adalah liga sepak bola RoboCup untuk robot berbentuk manusia. Aturannya mengacu pada *Laws of the Game* FIFA dengan sejumlah perubahan khusus untuk robot, dan robot dibagi menurut tingginya ke dalam kelas *KidSize* dan *AdultSize* (RoboCup Humanoid League, 2025). Robot kelas *KidSize* memiliki tinggi 40 sampai 100 cm (RoboCup Humanoid League, 2025, p. 14), sehingga OP3 dengan tinggi sekitar 510 mm (Subbab 2.2.1) termasuk kelas tersebut.

Lapangan kelas *KidSize* berukuran 9 m × 6 m, dikelilingi area batas selebar minimal 1 m, dan berpermukaan rumput sintetis hijau setinggi sekitar 30 mm. Semua garis lapangan memiliki lebar yang sama, yaitu sekitar 5 cm (RoboCup Humanoid League, 2025, pp. 6, 9). Tiang dan mistar gawang berwarna putih dengan lebar dan kedalaman penampang 8 sampai 12 cm (RoboCup Humanoid League, 2025, p. 7), sedangkan bola kelas *KidSize* adalah bola FIFA ukuran 1 (RoboCup Humanoid League, 2025, p. 10). Pencahayaan lapangan menyerupai cahaya buatan atau cahaya alami (RoboCup Humanoid League, 2025, p. 8), sehingga kondisi cahaya pertandingan tidak selalu sama.

Bola, gawang, dan robot lain adalah objek utama yang harus dikenali robot di lapangan ini, sehingga ketiganya menjadi kelas deteksi dalam penelitian ini. Himpunan data penelitian memuat bola berwarna oranye dan bola putih bercorak (Gambar 3.2). Tata letak lapangan disajikan pada Gambar 2.2, sedangkan ukurannya disajikan pada Tabel 2.3.

**Gambar 2.2** Lapangan RoboCup Humanoid League kelas *KidSize*

Sumber: Diadaptasi dari RoboCup Humanoid League (2025, p. 9)

**Tabel 2.3** Ukuran lapangan RoboCup Humanoid League kelas *KidSize*

| **Kode** | **Bagian lapangan** | **Ukuran** |
|----------|---------------------|------------|
| A        | Panjang lapangan    | 9 m        |
| B        | Lebar lapangan      | 6 m        |
| C        | Kedalaman gawang    | 0,6 m      |
| D        | Lebar gawang        | 2,6 m      |
| E        | Tinggi gawang       | 1,2 m      |
| F        | Panjang area gawang | 1 m        |
| G        | Lebar area gawang   | 3 m        |
| H        | Panjang area penalti      | 2 m         |
| I        | Lebar area penalti        | 5 m         |
| J        | Jarak titik penalti       | 1,5 m       |
| K        | Diameter lingkaran tengah | 1,5 m       |
| L        | Lebar area batas luar     | minimal 1 m |

Sumber: RoboCup Humanoid League (2025, p. 9)

### 2.2.3 Deteksi Objek dan YOLO11

YOLO merumuskan deteksi objek sebagai masalah regresi kotak pembatas yang terpisah secara spasial beserta probabilitas kelasnya. Citra dibagi menjadi *grid* $S \times S$, dan satu jaringan memprediksi kotak pembatas serta probabilitas kelas secara langsung dari citra utuh (Redmon, et al., 2016).

YOLO11 tersusun atas tiga komponen. *Backbone* mengubah citra menjadi peta fitur multiskala, *neck* menggabungkan dan memperkuat fitur antarskala, dan *head* menghasilkan prediksi (Khanam dan Hussain, 2024). Blok C3k2 menggantikan blok C2f pada versi sebelumnya, blok *spatial pyramid pooling - fast* (SPPF) dipertahankan, dan blok *convolutional block with parallel spatial attention* (C2PSA) ditambahkan (Khanam dan Hussain, 2024). Ultralytics menyediakan beberapa skala YOLO11; skala terkecil, YOLO11n, berukuran 2,6 juta parameter dan 6,5 miliar *floating point operations* (FLOPs) pada masukan 640 piksel (Ultralytics, n.d.d). Pada konfigurasi model penelitian ini, *head* Detect menerima fitur dari tiga skala. Gambar 2.3 memperlihatkan susunan umum arsitektur tersebut.

**Gambar 2.3** Susunan umum arsitektur YOLO11

Sumber: Diadaptasi dari Khanam dan Hussain (2024)

Sejumlah detektor satu tahap memodelkan letak tepi kotak sebagai distribusi umum alih-alih satu nilai tunggal melalui *distribution focal loss* (DFL) yang diperkenalkan dalam *generalized focal loss* (Li, et al., 2020). Pendahulu YOLO11, yaitu YOLOv8, memakai *binary cross-entropy* (BCE) untuk klasifikasi, *complete* IoU (CIoU) untuk regresi, dan DFL dalam *loss*-nya (Sabaghian, Keyvanrad, dan Moghadami, 2025). Pada Ultralytics 8.4.130, model deteksi tanpa *head end-to-end*, termasuk YOLO11 pada penelitian ini, memakai kelas *loss* yang sama dengan YOLOv8, yaitu v8DetectionLoss (Ultralytics, n.d.i). Prediksi yang bertumpang tindih kemudian disaring dengan *non-maximum suppression* (NMS): kotak diurutkan menurut skornya, kotak berskor tertinggi dipilih, lalu kotak lain yang tumpang tindihnya dengan kotak itu melebihi ambang dibuang (Bodla, et al., 2017).

### 2.2.4 PyTorch dan Ultralytics

PyTorch adalah pustaka pembelajaran mendalam dengan gaya pemrograman imperatif yang tetap efisien dan mendukung akselerator perangkat keras seperti GPU. Model ditulis sebagai program Python biasa, dan gradien *loss* terhadap parameter model dihitung melalui diferensiasi otomatis tanpa perlu diturunkan secara manual (Paszke, et al., 2019). Operator PyTorch dapat dijalankan pada CPU dan GPU (Paszke, et al., 2019), sehingga model yang dilatih dengan GPU di server dapat dijalankan pada CPU komputer *onboard* robot.

Ultralytics adalah pustaka sumber terbuka yang menyediakan implementasi YOLO11 di atas PyTorch. Melalui satu antarmuka, pustaka ini menyediakan mode pelatihan (*train*), validasi (*val*), prediksi (*predict*), dan ekspor model (Jocher dan Qiu, 2024).

Mode *val* dan mode *predict* tidak selalu menyiapkan citra dengan bentuk yang sama. Pada mode *val*, citra dikelompokkan menurut rasio aspeknya, lalu ukuran masukan setiap kelompok ditambah setengah *stride* sebelum dibulatkan ke atas (Ultralytics, n.d.f). Akibatnya, citra yang sama dapat masuk ke model dengan bentuk yang berbeda pada kedua mode. Karena itu, penelitian ini membedakan *validator path*, yaitu jalur evaluasi mode *val*, dan *predict path*, yaitu jalur yang sama dengan *node* deteksi di robot (Subbab 3.3.5).

### 2.2.5 *Knowledge Distillation*

KD melatih model kecil agar meniru model besar. Hinton, Vinyals, dan Dean (2015) menaikkan temperatur $T$ pada fungsi *softmax* agar model besar menghasilkan distribusi probabilitas kelas yang lebih lunak, lalu memakainya sebagai target bagi model kecil. Probabilitas kelas ke-$i$ dihitung dengan Persamaan 2.1.

$q_{i} = \frac{\exp\left( \frac{z_{i}}{T} \right)}{\sum_{j}^{}{\exp\left( \frac{z_{j}}{T} \right)}}$ (2.1)

> Keterangan:
>
> $q_{i}$ : probabilitas kelas ke-$i$, yaitu peluang bernilai 0 sampai 1 bahwa objek termasuk kelas tersebut
>
> $z_{i}$ : *logit* kelas ke-$i$, yaitu nilai mentah keluaran model sebelum diubah menjadi probabilitas
>
> $T$ : temperatur; makin besar nilainya, makin rata sebaran probabilitas antarkelas
>
> $j$ : nomor kelas yang dijumlahkan pada penyebut, dari kelas pertama sampai kelas terakhir, sehingga jumlah probabilitas semua kelas sama dengan 1
>
> exp : fungsi eksponensial, yaitu bilangan Euler (sekitar 2,718) yang dipangkatkan dengan nilai di dalam kurung

Nilai $T = 1$ menghasilkan *softmax* biasa, sedangkan $T$ yang lebih besar menghasilkan distribusi yang lebih lunak (Hinton, Vinyals, dan Dean, 2015).

*Loss* pelatihan *student* merupakan rata-rata berbobot dari dua *cross-entropy*, yaitu terhadap *soft target* *teacher* pada temperatur yang sama dan terhadap label yang benar pada temperatur 1. Karena besar gradien dari *soft target* berskala $\frac{1}{T^{2}}$, suku tersebut dikalikan $T^{2}$ (Hinton, Vinyals, dan Dean, 2015). Bentuk ini dituliskan sebagai Persamaan 2.2.

$L_{\text{KD}} = (1 - \alpha)H\left( y,q_{s}^{(1)} \right) + \alpha T^{2}H\left( q_{t}^{(T)},q_{s}^{(T)} \right)$ (2.2)

> Keterangan:
>
> $L_{\text{KD}}$ : nilai *loss* KD, yaitu ukuran kesalahan yang diperkecil selama pelatihan *student*
>
> $\alpha$ : bobot bernilai 0 sampai 1 yang mengatur porsi suku label dan suku *teacher*
>
> $H$ : fungsi *cross-entropy*, yaitu ukuran perbedaan dua distribusi probabilitas; nilainya makin kecil bila kedua distribusi makin mirip
>
> $y$ : label yang benar dari himpunan data
>
> $q_{s}^{(1)}$ : distribusi probabilitas *student* pada $T = 1$ menurut Persamaan 2.1
>
> $q_{t}^{(T)}$, $q_{s}^{(T)}$ : distribusi probabilitas *teacher* dan *student* pada temperatur $T$ menurut Persamaan 2.1
>
> $T^{2}$ : faktor pengali agar besar gradien suku *teacher* tetap sebanding ketika temperatur dinaikkan

Gou, et al. (2021) mengelompokkan pengetahuan yang dipindahkan menjadi tiga jenis. Pengetahuan berbasis respons berasal dari keluaran lapisan akhir *teacher*, pengetahuan berbasis fitur berasal dari representasi lapisan tengah, dan pengetahuan berbasis relasi berasal dari hubungan antarlapisan atau antarsampel data.

Kerangka umum KD disajikan pada Gambar 2.4. Pada distilasi luring (*offline distillation*), *teacher* dilatih lebih dahulu, lalu pengetahuannya dalam bentuk *logit* atau fitur lapisan tengah dipakai untuk membimbing pelatihan *student* (Gou, et al., 2021, p. 1796). *Loss* distilasi berbasis respons membandingkan *soft target* *teacher* dengan prediksi lunak *student*, sedangkan *loss* distilasi berbasis fitur membandingkan fitur lapisan tengah keduanya. *Loss* tersebut digabung dengan *loss* terhadap label, dan hanya bobot *student* yang diperbarui (Hinton, Vinyals, dan Dean, 2015; Gou, et al., 2021).

**Gambar 2.4** Kerangka umum KD *teacher-student*

Sumber: Diadaptasi dari Hinton, Vinyals, dan Dean (2015) serta Gou, et al. (2021)

Ukuran *teacher* tidak selalu sebanding dengan mutu *student*. Cho dan Hariharan (2019) mendapati bahwa model yang lebih besar sering kali bukan *teacher* yang lebih baik, karena kapasitas yang tidak sepadan membuat *student* kecil tidak mampu meniru *teacher* besar. Mirzadeh, et al. (2020) memakai *teacher assistant* untuk menjembatani kesenjangan antara *teacher* dan *student*, sedangkan Huang, et al. (2022, p. 33716) mendapati bahwa pencocokan persis prediksi dengan divergensi KL dapat mengganggu pelatihan bila *teacher* jauh lebih kuat, lalu menggantinya dengan *loss* berbasis korelasi. Temuan ini menjadi dasar uji ablasi *teacher* yang lebih besar pada Subbab 3.3.4.

Keberhasilan KD juga tidak berarti *student* benar-benar meniru *teacher*. Stanton, et al. (2021, p. 6906) menunjukkan bahwa KD dapat memperbaiki generalisasi *student*, tetapi sebaran prediksi *student* sering tetap berbeda cukup jauh dari sebaran prediksi *teacher*, bahkan ketika kapasitas *student* memadai. Karena itu, mutu *student* hasil KD pada penelitian ini dinilai dari metrik deteksi terhadap label, bukan dari kemiripannya dengan *teacher*.

### 2.2.6 KD pada Detektor Objek

Distilasi fitur memindahkan representasi lapisan tengah. FitNets menggunakan representasi tengah *teacher* sebagai *hint* dan menambahkan lapisan regresi pada lapisan *student* yang dipandu agar keluarannya sebanding dengan *hint* tersebut (Romero, et al., 2015). Chen, et al. (2017, p. 743) menerapkan gagasan ini pada detektor objek dengan *hint learning* dan lapisan adaptasi, serta *cross-entropy* berbobot untuk menangani ketidakseimbangan antara kelas latar dan objek. Wang, et al. (2019) membatasi imitasi fitur pada daerah di sekitar *anchor* objek melalui *imitation mask*, sedangkan Shu, et al. (2021) menormalkan peta aktivasi setiap kanal menjadi peta probabilitas lunak lalu meminimalkan divergensi KL antara *teacher* dan *student*.

Distilasi respons pada detektor padat perlu memperhatikan cara klasifikasinya. Detektor padat memakai fungsi *sigmoid* untuk setiap kelas, sehingga distilasi berbasis *softmax* mengabaikan skor absolut setiap kelas; karena itu, Yang, et al. (2023) memakai BCE untuk mendistilasi setiap peta klasifikasi biner hasil *sigmoid*. Untuk lokalisasi, Zheng, et al. (2022) mengubah kotak pembatas menjadi distribusi probabilitas lalu mendistilasi distribusi tepi kotak dari *teacher* ke *student*.

Ultralytics menyediakan KD bawaan melalui argumen distill_model untuk berkas *teacher* dan argumen dis untuk bobot *loss* distilasi dengan nilai bawaan 6,0. Fitur *student* diselaraskan ke jumlah kanal *teacher* oleh *projector* berupa dua konvolusi 1 × 1 dengan *rectified linear unit* (ReLU), lalu dibandingkan menggunakan *loss* L2 yang dibobot *confidence* kelas *teacher* (Ultralytics, n.d.a). Rumusan suku distilasi yang dipakai pada penelitian ini dijelaskan pada Subbab 5.1.2.2.

### 2.2.7 Robot Operating System 2

ROS 2 berbasis *Data Distribution Service* (DDS), yaitu standar terbuka untuk komunikasi (Macenski, et al., 2022). Program ROS 2 tersusun atas *node* dengan antarmuka *topic*, *service*, dan *action*. *Topic* adalah pertukaran pesan asinkron dengan arsitektur *publish-subscribe* anonim, dan perilaku pengirimannya diatur melalui pengaturan *Quality of Service* (QoS) (Macenski, et al., 2022).

Pengaturan QoS menentukan cara pesan dikirim. Pada pengaturan *reliability*, mode *best-effort* mengirim pesan satu kali dan cocok untuk data yang cepat digantikan data baru, seperti data sensor, sedangkan mode *reliable* terus mengirim pesan sampai penerima mengonfirmasi penerimaannya. Pengaturan *durability* menentukan apakah pesan dilupakan setelah dikirim (*volatile*) atau disimpan untuk *subscriber* yang bergabung belakangan (*transient-local*). Pengaturan *history* mengatur perilaku saat jaringan tidak mampu mengimbangi aliran data; mode *keep-last* yang umum dipakai menyimpan antrean berukuran tetap dan menimpa data terlama (Macenski, et al., 2022).

Cara *node* dijalankan juga memengaruhi kinerja komunikasi. Komunikasi antarproses paling fleksibel, tetapi menghasilkan latensi dan penggunaan CPU tertinggi. Komunikasi *intra-process* melewati tumpukan *middleware* dengan meneruskan *pointer* dari *publisher* ke *subscriber*, dan keuntungannya paling besar pada pesan berukuran sekitar 1 MB atau lebih yang umumnya berupa citra (Macenski, et al., 2022). Karena kamera dan *node* deteksi pada OP3 melakukan *publish* dan menerima citra melalui *topic*, pengaturan QoS dan cara *node* dijalankan ikut menentukan *frame* yang diproses ketika inferensi lebih lambat daripada laju kamera.

Latensi pada sistem ROS 2 multi-*node* dipengaruhi oleh lapisan ROS 2 dan *middleware* antara saat pesan di-*publish* dan saat *callback* dipanggil pada *subscriber* (Kronauer, et al., 2021). Karena itu, penelitian ini membedakan waktu pemrosesan model dari waktu yang dihabiskan sistem ROS 2.

### 2.2.8 Pelacakan Objek BoT-SORT

Pelacakan objek menjaga identitas setiap objek antar-*frame*. BoT-SORT adalah pelacak berbasis deteksi (*tracking-by-detection*) yang menggabungkan informasi gerak dan tampilan, kompensasi gerak kamera, serta vektor keadaan filter Kalman yang lebih akurat (Aharon, Orfaig, dan Bobrovsky, 2022). Alur BoT-SORT disajikan pada Gambar 2.5.

**Gambar 2.5** Alur pelacakan BoT-SORT

Sumber: Aharon, Orfaig, dan Bobrovsky (2022)

Pada setiap *frame*, posisi setiap jejak objek (*tracklet*) dari *frame* sebelumnya diprediksi dengan filter Kalman lalu dikoreksi dengan matriks gerak kamera. Deteksi berskor tinggi dicocokkan lebih dahulu dengan jejak berdasarkan IoU dan, bila diaktifkan, kemiripan tampilan dari ekstraktor *re-identification* (ReID). Deteksi berskor rendah dicocokkan pada tahap kedua dengan jejak yang belum mendapat pasangan. Jejak yang cocok diperbarui, deteksi yang tidak cocok menjadi jejak baru, dan jejak yang lama tidak muncul dihapus (Aharon, Orfaig, dan Bobrovsky, 2022).

Penelitian ini memakai BoT-SORT bawaan Ultralytics 8.4.130 dengan konfigurasi botsort.yaml standar, yaitu tanpa ekstraktor ReID dan dengan kompensasi gerak kamera *sparse optical flow* (Jocher dan Qiu, 2024). BoT-SORT dijalankan pada *node* deteksi untuk menyediakan ID objek, tetapi akurasi pelacakan tidak termasuk metrik yang diuji.

### 2.2.9 Metrik Akurasi Deteksi

Setiap kotak hasil deteksi digolongkan sebagai *true positive* (TP) bila benar mendeteksi suatu kotak *ground truth*, *false positive* (FP) bila mendeteksi objek yang tidak ada atau salah letak, dan *false negative* (FN) untuk kotak *ground truth* yang tidak terdeteksi (Padilla, et al., 2021). Kebenaran letak ditentukan dengan IoU, yaitu perbandingan luas irisan dan luas gabungan kotak prediksi $B_{p}$ dan kotak *ground truth* $B_{gt}$, seperti pada Persamaan 2.3 (Padilla, et al., 2021).

$IoU = \frac{\text{luas}\left( B_{p} \cap B_{gt} \right)}{\text{luas}\left( B_{p} \cup B_{gt} \right)}$ (2.3)

> Keterangan:
>
> IoU : nilai 0 sampai 1; bernilai 0 bila kedua kotak sama sekali tidak tumpang tindih dan bernilai 1 bila kedua kotak berimpit tepat
>
> $B_{p}$ : kotak hasil prediksi model
>
> $B_{gt}$ : kotak *ground truth* dari label
>
> $\cap$, $\cup$ : irisan, yaitu daerah yang ditutupi kedua kotak sekaligus, dan gabungan, yaitu seluruh daerah yang ditutupi salah satu atau kedua kotak
>
> luas : luas daerah dalam satuan piksel persegi

IoU hanya dihitung antara kotak prediksi dan kotak *ground truth* dari kelas yang sama. Ambang IoU yang mendekati 1 lebih ketat karena menuntut kotak yang hampir tepat, dan ambang yang paling sering dipakai adalah 50% dan 75%. *Precision* dan *recall* juga bergantung pada ambang *confidence*, karena hanya deteksi dengan *confidence* lebih besar daripada ambang tersebut yang dihitung sebagai deteksi positif (Padilla, et al., 2021).

Nilai *confidence* tidak selalu sebanding dengan peluang suatu prediksi benar. Guo, et al. (2017, pp. 1321-1322) mendapati bahwa jaringan saraf modern cenderung terlalu yakin, sehingga *confidence* prediksinya perlu dikalibrasi sebelum ditafsirkan sebagai peluang. Akibatnya, satu ambang *confidence* yang sama dapat meloloskan proporsi deteksi yang berbeda pada model yang berbeda. Karena itu, penelitian ini melaporkan AP, yang dihitung pada seluruh ambang *confidence*, bersama *precision* dan *recall* pada satu ambang tetap.

*Precision* menyatakan proporsi deteksi yang benar di antara seluruh deteksi, sedangkan *recall* menyatakan proporsi objek pada label yang berhasil terdeteksi (Padilla, et al., 2021). F1 adalah rata-rata harmonik keduanya, sehingga nilainya tinggi hanya bila *precision* dan *recall* sama-sama tinggi (Ultralytics, n.d.c).

AP adalah luas daerah yang dibatasi kurva *precision* terhadap *recall* untuk satu kelas. Pasangan *precision* dan *recall* diurutkan menurut ambang *confidence*, lalu *precision* diinterpolasi agar kurvanya monoton (Padilla, et al., 2021).

Luas tersebut dapat dihitung dengan interpolasi $N$ titik atau interpolasi semua titik. Interpolasi $N$ titik memakai nilai *recall* acuan yang berjarak sama pada selang 0 sampai 1, misalnya 101 titik pada kompetisi COCO dan 11 titik yang semula digunakan PASCAL VOC. Interpolasi semua titik memakai setiap nilai *recall* yang dihasilkan oleh seluruh ambang *confidence*, dan metode ini kemudian dipakai PASCAL VOC. Apa pun metode interpolasinya, AP dihitung untuk setiap kelas secara terpisah (Padilla, et al., 2021).

Nilai mAP adalah rata-rata AP atas seluruh kelas (Padilla, et al., 2021). mAP50 menggunakan ambang IoU 0,50, sedangkan mAP50-95 merata-ratakan mAP pada ambang IoU 0,50 sampai 0,95 dengan selang 0,05. AP pada rentang ambang tersebut merupakan metrik utama himpunan data COCO (Lin, et al., 2014; COCO, n.d.; Ultralytics, n.d.c). Rumus *precision*, *recall*, F1, AP, dan mAP yang dipakai dalam pengujian disajikan pada Subbab 3.3.5.

### 2.2.10 Metrik Kinerja *Runtime*

Waktu eksekusi pada komputer bersifat nondeterministik. Hoefler dan Belli (2015, pp. 4-5) menganjurkan agar hasil nondeterministik dilaporkan beserta selang kepercayaannya, dan agar data tidak diasumsikan berdistribusi normal tanpa pemeriksaan diagnostik. Ukuran nonparametrik seperti median dan persentil lain tidak mengandaikan bentuk distribusi tertentu, dan persentil selain median diperlukan untuk persoalan seperti latensi terburuk (Hoefler dan Belli, 2015, pp. 5-6). MLPerf memakai latensi persentil ke-90 sebagai metrik skenario *single-stream* (Reddi, et al., 2020).

Penelitian ini melaporkan rata-rata, median, dan persentil ke-95 latensi; alasan pemilihannya dijelaskan pada Subbab 3.4.4. Laju pemrosesan dinyatakan sebagai FPS efektif, yaitu jumlah selang antar-*frame* terproses dibagi rentang *timestamp* kamera dalam *measurement window*, dengan rumus pada Subbab 3.3.5. Penggunaan sumber daya dinyatakan dari penggunaan CPU dan memori proses detektor, dengan definisi operasional pada Subbab 3.3.5.5.

### 2.2.11 Variasi Antar-*Seed* dan Reproduksibilitas

Pelatihan dan inferensi dalam penelitian ini memakai PyTorch. Banyak langkah dalam pelatihan jaringan saraf menggunakan bilangan acak yang dihasilkan oleh pembangkit bilangan acak semu. *Seed* adalah nilai awal yang diberikan kepada pembangkit tersebut. Dengan *seed* yang sama, pembangkit menghasilkan deret bilangan yang sama sehingga langkah yang bergantung pada bilangan acak dapat diulang. PyTorch menyediakan fungsi manual_seed untuk menetapkan *seed* pada CPU dan GPU, sedangkan pustaka yang memiliki pembangkit sendiri, seperti NumPy, perlu diberi *seed* secara terpisah (PyTorch, 2026). Pada Ultralytics, argumen *seed* menetapkan *seed* pelatihan agar hasilnya dapat diulang pada konfigurasi yang sama, argumen *deterministic* memaksa pemakaian algoritme deterministik, dan pelatihan dengan argumen *pretrained* bernilai *false* dimulai dari bobot yang diinisialisasi secara acak (Ultralytics, n.d.b).

Hasil pelatihan jaringan saraf bervariasi menurut sumber keacakannya. Bouthillier, et al. (2021, pp. 1-3) menunjukkan bahwa variasi akibat pengambilan sampel data, inisialisasi parameter, dan pilihan hiperparameter dapat mengubah kesimpulan *benchmark*. Sumber variasi pada prosedur pelatihan dikelompokkan menjadi pengambilan sampel data, augmentasi data, inisialisasi model, *dropout*, dan urutan kunjungan data pada *stochastic gradient descent*. Picard (2021, pp. 1-2) memperlakukan variasi hasil antar-*seed* sebagai akumulasi seluruh faktor acak yang bergantung pada *seed*. Hasilnya menunjukkan bahwa walaupun variansinya tidak terlalu besar, *seed* yang menghasilkan nilai jauh di atas atau jauh di bawah rata-rata mudah ditemukan. Dokumentasi PyTorch versi 2.14 juga menyatakan bahwa hasil yang sepenuhnya dapat diulang tidak dijamin lintas versi PyTorch, *commit*, atau perangkat yang berbeda (PyTorch, 2026). Karena itu, model *supervised*, KD murni, dan varian KD hibrida terpilih dalam penelitian ini dilatih dengan tiga *seed* dan dilaporkan dengan rata-rata serta simpangan baku (Subbab 3.4.4).
