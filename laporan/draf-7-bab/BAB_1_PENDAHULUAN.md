# BAB 1 PENDAHULUAN

> Isi berkas ini disalin dari naskah skripsi **Skripsi_KD_OP3_v82 (16 Desember 2026)**. Sumber kebenaran tetap berkas DOCX dan PDF di `E:\Kuliah\Thesis\Laporan\Skripsi\`. Gambar tidak disertakan; keterangan gambar tetap dicantumkan supaya nomor dan rujukannya dapat dicocokkan dengan PDF.

## 1.1 Latar Belakang

Robot humanoid adalah robot yang memiliki struktur umum tubuh manusia, seperti dua kaki, dua lengan, badan, dan kepala, sehingga berpotensi mengerjakan tugas di lingkungan yang dirancang untuk manusia (Ha, Tamura, dan Asama, 2013). Untuk bekerja di lingkungan tersebut, robot harus mampu bergerak, memahami keadaan sekitarnya, dan mengambil keputusan secara mandiri. Ketiga kemampuan itu termasuk bidang penelitian terpenting menurut survei terhadap komunitas RoboCup, kompetisi sepak bola robot yang dipakai sebagai tolok ukur kemajuan penelitian kecerdasan buatan dan robotika (Rossi, et al., 2024, pp. 1-2). Robot yang bertanding dituntut otonom dan hanya memakai sensor pasif seperti manusia, sehingga kamera menjadi sumber utama informasi tentang lingkungannya (Barry, et al., 2019).

Pemahaman keadaan lapangan dari kamera bertumpu pada deteksi objek. Pada RoboCup Humanoid League, pengenalan objek yang andal menjadi fondasi keberhasilan permainan, dan metode deteksi harus terus dikembangkan karena aturan permainan terus diperbarui (Fiedler, et al., 2019). Salah satu perubahan aturan tersebut menyangkut bola. Bola yang semula berwarna oranye penuh mudah dikenali dari warnanya, tetapi aturan kemudian mewajibkan sedikitnya separuh permukaan bola berwarna putih (Bordado, Silveria, dan Laureano, 2023), sementara tiang dan mistar gawang juga berwarna putih (RoboCup Humanoid League, 2025, p. 7). Pendeteksi yang hanya mengandalkan ekstraksi warna dan bentuk menjadi mudah tertukar antarobjek, sehingga banyak tim beralih ke jaringan saraf konvolusional (*convolutional neural network*, CNN) (Bordado, Silveria, dan Laureano, 2023; Fiedler, et al., 2019).

Detektor objek berbasis CNN terbagi menjadi detektor dua tahap, yang lebih dahulu mengusulkan daerah kandidat objek, dan detektor satu tahap seperti YOLO (*You Only Look Once*), yang langsung meregresikan kotak pembatas (*bounding box*) beserta kelasnya (Narayanaswami, et al., 2023). Tanpa tahap pengusulan daerah, detektor satu tahap memproses citra lebih cepat sehingga sesuai untuk aplikasi waktu nyata (Sapkota, et al., 2025). Detektor satu tahap berbasis YOLO juga menjadi metode yang paling sering dipakai tim RoboCup Humanoid League (Fiedler, et al., 2019), dan YOLO dipakai sebagai pembanding dasar pada himpunan data objek sepak bola robot (Bestmann, et al., 2022). Penelitian ini memakai generasi YOLO11 dari Ultralytics, yang membawa sejumlah perbaikan blok arsitektur (Khanam dan Hussain, 2024) dan menyediakan skala terkecil n beserta kerangka pelatihan yang dapat dimodifikasi (Ultralytics, n.d.d). Pada ROBOTIS OP3 sendiri, keluarga YOLO telah dipakai untuk mendeteksi bola (Adipratama, 2026).

Peralihan ke CNN memindahkan beban ke sisi komputasi, sehingga kemampuan komputasi di tubuh robot menjadi batas yang menentukan. Pada kelas *KidSize*, perangkat pemroses dibatasi oleh ukuran dan berat robot (Fiedler, et al., 2019), padahal detektor harus cepat sekaligus hemat memori dan daya komputasi (Barry, et al., 2019; Narayanaswami, et al., 2023). Spesifikasi produsen ROBOTIS OP3 mencantumkan komputer Intel NUC dengan prosesor Intel Core i3 *dual core*, *random access memory* (RAM) 8 GB, dan kamera Logitech C920 (ROBOTIS, n.d.a). Sejumlah penelitian pada perangkat sejenis menjalankan detektor sepenuhnya pada *central processing unit* (CPU). Setyawan, et al. (2026) menguji deteksi bola seluruhnya pada Intel NUC dengan *Robot Operating System* (ROS) tanpa akselerasi *graphics processing unit* (GPU), sedangkan Meneghetti, et al. (2021) mencatat bahwa implementasi resmi YOLO tidak cocok untuk inferensi pada CPU. Lau dan Pottier (2026) membangun sistem visi berbasis YOLOv9 pada OP3 dan memperoleh sekitar 4 sampai 8 FPS (*frames per second*), lebih rendah daripada sistem berbasis GPU walaupun masih cukup untuk tugas yang mereka uji. Karena itu, detektor yang dijalankan pada OP3 perlu dibuat lebih ringan agar laju pemrosesannya dapat dinaikkan tanpa kehilangan banyak akurasi.

Cara paling langsung untuk membuat detektor lebih ringan adalah memakai model yang lebih kecil, tetapi akurasi detektor cenderung turun ketika kapasitas modelnya dikurangi (Saltık, et al., 2025). *Knowledge distillation* (KD) menawarkan jalan tengah. Hinton, Vinyals, dan Dean (2015) memakai probabilitas kelas yang dihasilkan model besar sebagai *soft target* untuk melatih model kecil, dan Gou, et al. (2021) menempatkan KD sebagai salah satu jenis kompresi model dalam kerangka *teacher-student*, yaitu model besar sebagai *teacher* membimbing model kecil sebagai *student*. KD juga telah diterapkan pada deteksi objek, baik pada detektor berbasis CNN maupun Transformer (Shehzadi, et al., 2026). Karena yang diubah hanya cara pelatihan, arsitektur *student* tetap dan biaya inferensinya tidak bertambah (Arik dan Ağgül, 2026; Ultralytics, n.d.a). Dengan demikian, masalahnya bergeser dari memilih antara model kecil yang cepat dan model besar yang akurat menjadi melatih model kecil agar akurasinya mendekati model besar.

Hasil KD pada keluarga YOLO beragam. Pada deteksi gulma, *channel-wise knowledge distillation* (CWD) dengan *teacher* YOLO11x menaikkan *mean average precision* (mAP) pada ambang *intersection over union* (IoU) 0,50, atau mAP50, milik *student* YOLO11n dari 0,838 menjadi 0,859 (Saltık, et al., 2025). Sharma, et al. (2026) melaporkan *student* yang mAP-nya lebih rendah 1,4 poin daripada *teacher* YOLOv8-L dan berjalan pada 61 FPS dengan presisi *floating point* 16 bit (FP16) di NVIDIA Jetson Nano. Hasil KD tidak selalu menonjol. Pada deteksi retakan struktur, Arik dan Ağgül (2026) mendapati *pseudo-labeling* memberi kenaikan yang lebih besar dan lebih stabil daripada KD yang memadukan label dengan *soft target* *teacher*. Oleh karena itu, keberhasilan KD perlu diuji pada domain dan perangkat yang dituju.

Penelitian KD yang paling dekat dengan penelitian ini, yaitu KD pada YOLO11, dievaluasi pada domain di luar sepak bola robot dan kecepatannya diukur di luar robot (Saltık, et al., 2025; Arik dan Ağgül, 2026). Sebaliknya, penelitian deteksi objek pada OP3 belum memakai KD (Adipratama, 2026; Lau dan Pottier, 2026). Sepanjang penelusuran penulis, belum ditemukan penelitian yang menerapkan KD pada YOLO11 lalu menguji hasilnya secara menyeluruh pada robot humanoid yang hanya mengandalkan CPU. Kebaruan penelitian ini terletak pada tiga hal. Pertama, *student* hasil KD dijalankan sebagai *node* ROS 2 pada CPU komputer *onboard* OP3 dan diukur akurasi, latensi, FPS, serta penggunaan CPU dan RAM-nya saat robot diam dan berjalan, bukan hanya di server. Kedua, pengaruh KD dipisahkan dari pengaruh ukuran model dengan membandingkan *student* hasil KD terhadap *student* berarsitektur sama yang dilatih tanpa *teacher* pada tiga pasangan *seed* yang sama. Ketiga, akurasi diuji tidak hanya pada himpunan data, tetapi juga pada citra dari kamera OP3.

Berdasarkan celah tersebut, penelitian ini mengimplementasikan sistem deteksi objek berbasis ROS 2 yang menjalankan *student* YOLO11 hasil KD dari *teacher* YOLO11n pada komputer *onboard* ROBOTIS OP3. ROS 2 dipakai karena OP3 versi tahun 2025 dikembangkan untuk ROS 2 (ROBOTIS, n.d.a), sehingga sistem yang dihasilkan sesuai dengan perangkat lunak robot versi terbaru. Model dilatih pada himpunan data citra sepak bola robot dari Roboflow yang memuat tiga kelas, yaitu bola, gawang, dan robot (Humanoid-Atom, 2026). *Teacher* YOLO11n dipakai karena model ini adalah detektor yang selama ini dijalankan tim ROBOTIIK Divisi Humanoid pada robot sekaligus skala resmi terkecil YOLO11, sehingga *student* dirancang dengan skala khusus yang lebih kecil, yang dalam penelitian ini disebut skala t. Metode KD yang diusulkan adalah KD hibrida, yaitu *loss* berlabel himpunan data digabungkan dengan distilasi fitur, kotak, dan kelas dari *teacher*. Penggabungan ini mengikuti Hinton, Vinyals, dan Dean (2015, p. 3), yang melatih model kecil dengan rata-rata berbobot dari *loss* terhadap *soft target* dan *loss* terhadap label yang benar. Untuk menilai KD hibrida, dua model lain ikut diuji. *Student* berarsitektur sama yang dilatih secara *supervised*, yaitu hanya dengan label tanpa bimbingan *teacher*, menunjukkan seberapa besar perubahan yang berasal dari KD, sedangkan *teacher* menjadi acuan akurasi dan kecepatan model yang lebih besar. Penelitian ini diharapkan menunjukkan bahwa KD hibrida menaikkan akurasi *student* dibandingkan dengan *supervised* tanpa menambah latensi, dan bahwa *student* berjalan lebih cepat daripada *teacher* pada CPU OP3 dengan akurasi yang mendekati *teacher*.

## 1.2 Rumusan Masalah

Berdasarkan latar belakang tersebut, rumusan masalah penelitian ini adalah sebagai berikut.

1.  Bagaimana tingkat akurasi, berdasarkan nilai mAP, *student* hasil KD hibrida dibandingkan dengan *student* berarsitektur sama yang dilatih secara *supervised* dan dengan *teacher* YOLO11n?

2.  Bagaimana *precision*, *recall*, dan *F1-score* *student* hasil KD hibrida dibandingkan dengan *student* *supervised* dan *teacher* YOLO11n?

3.  Berapa rata-rata latensi dan FPS *student* hasil KD hibrida, *student* *supervised*, dan *teacher* YOLO11n saat dijalankan secara *real-time* pada komputer *onboard* OP3 dalam kondisi robot diam dan berjalan?

4.  Bagaimana penggunaan CPU dan RAM *student* hasil KD hibrida, *student* *supervised*, dan *teacher* YOLO11n pada komputer *onboard* OP3?

## 1.3 Tujuan

Untuk menjawab rumusan masalah tersebut, penelitian ini mengimplementasikan sistem deteksi objek berbasis ROS 2 yang menjalankan model YOLO11 skala t hasil KD pada robot humanoid ROBOTIS OP3. Tujuan penelitian ini adalah sebagai berikut.

1.  Mengetahui tingkat akurasi berdasarkan nilai mAP *student* hasil KD hibrida dibandingkan dengan *student* berarsitektur sama yang dilatih secara *supervised* dan dengan *teacher* YOLO11n.

2.  Mengetahui *precision*, *recall*, dan *F1-score* *student* hasil KD hibrida dibandingkan dengan *student* *supervised* dan *teacher* YOLO11n.

3.  Mengukur rata-rata latensi dan FPS *student* hasil KD hibrida, *student* *supervised*, dan *teacher* YOLO11n saat dijalankan secara *real-time* pada komputer *onboard* OP3 dalam kondisi robot diam dan berjalan.

4.  Mengukur penggunaan CPU dan RAM *student* hasil KD hibrida, *student* *supervised*, dan *teacher* YOLO11n pada komputer *onboard* OP3.

## 1.4 Manfaat

Bagi tim ROBOTIIK Divisi Humanoid, penelitian ini diharapkan menghasilkan sistem deteksi bola, gawang, dan robot berbasis ROS 2 yang dapat dijalankan pada komputer *onboard* OP3, beserta data akurasi, latensi, FPS, serta penggunaan CPU dan RAM yang dapat dipakai sebagai dasar pemilihan model.

Bagi penelitian KD pada sistem tertanam atau *embedded system*, penelitian ini diharapkan memberi gambaran tentang pengaruh KD terhadap *student* berukuran kecil pada robot yang hanya mengandalkan CPU. Pembanding berupa *student* berarsitektur sama yang dilatih secara *supervised* memisahkan pengaruh KD dari pengaruh ukuran model, sedangkan prosedur pelatihan dan pengujian yang terdokumentasi dapat digunakan ulang untuk menilai metode lain.

## 1.5 Batasan Masalah

Ruang lingkup penelitian ini dibatasi sebagai berikut.

1.  Objek yang dideteksi terbatas pada tiga kelas yang tersedia pada himpunan data, yaitu bola (label *ball*), gawang, dan robot.

2.  Himpunan data yang digunakan adalah himpunan data Roboflow advance_vision_human versi 1 (Humanoid-Atom, 2026) dengan pembagian bagian latih, validasi, dan uji bawaan himpunan data tersebut, tanpa penambahan citra baru untuk pelatihan.

3.  *Teacher* yang digunakan adalah YOLO11n yang telah dilatih sebelumnya lalu dibekukan. *Student* adalah YOLO11 berskala khusus dengan faktor kedalaman 0,50 dan faktor lebar 0,125 (810.649 parameter sebelum *Conv-BN fusion*), yang dalam penelitian ini disebut skala t. Skala khusus diperlukan karena YOLO11n, skala resmi terkecil di antara n, s, m, l, dan x, sudah dipakai sebagai *teacher* (Ultralytics, n.d.d). Skala t mempertahankan faktor kedalaman YOLO11n (0,50) dan memperkecil faktor lebarnya dari 0,25 menjadi 0,125 (Jocher dan Qiu, 2024), sehingga jumlah parameternya sekitar 31% *teacher*.

4.  Model hasil KD yang dimaksud pada rumusan masalah adalah *student* KD hibrida penuh, yang dibandingkan dengan *student* *supervised* dan *teacher* YOLO11n karena alasan yang diuraikan pada Subbab 1.1. *Student* KD murni, yang dilatih dari *teacher* tanpa label, disertakan sebagai pembanding tambahan. Selanjutnya, *student* KD hibrida penuh disebut KD hibrida dan *teacher* YOLO11n disebut *teacher*.

5.  Seluruh model dijalankan sebagai berkas .pt PyTorch dengan presisi *floating point* 32 bit (FP32), tanpa konversi ke format lain dan tanpa kuantisasi.

6.  Pelatihan model dilakukan di server laboratorium yang memakai GPU, sedangkan komputer *onboard* robot hanya menjalankan inferensi.

7.  Unit ROBOTIS OP3 dalam penelitian ini memakai komputer *onboard* Intel NUC dengan prosesor Intel Core i5-1240P (12 inti fisik dan 16 CPU logis) dan kamera Logitech C920, berbeda dari spesifikasi produsen yang mencantumkan Intel Core i3 (ROBOTIS, n.d.a). Inferensi dijalankan pada CPU tanpa akselerator.

8.  Perangkat lunak robot memakai ROS 2 Jazzy pada sistem operasi Ubuntu 24.04.

9.  Kondisi robot yang diuji ada dua. Pada kondisi diam, seluruh *servo* menyala tanpa *gait*. Pada kondisi berjalan, robot menjalankan *gait* di tempat dengan badan ditopang tatakan sehingga tidak berpindah tempat. Pada kedua kondisi, *servo* kepala tidak menerima perintah posisi sehingga arah kamera tetap.

10. Objek uji pada pengujian *runtime* ditempatkan statis. Pelacakan objek dijalankan pada *node* deteksi, tetapi akurasi pelacakan tidak termasuk tujuan penelitian.

11. Pengujian akurasi pada citra kamera OP3 dilakukan secara *offline* pada set *frame* dari lingkungan laboratorium yang sama, sehingga hasilnya tidak mewakili generalisasi lintas adegan.

12. Pengujian pada robot dilakukan di laboratorium dengan seluruh lampu ruangan menyala. Pengaruh variasi pencahayaan terhadap deteksi tidak diuji.

## 1.6 Sistematika Pembahasan

Sistematika pembahasan disusun untuk memberikan gambaran umum mengenai susunan dan isi setiap bab dalam skripsi ini. Sistematika pembahasan skripsi ini adalah sebagai berikut.

**BAB 1 Pendahuluan**

Bab ini menjelaskan pendahuluan penelitian, yang meliputi latar belakang, rumusan masalah, tujuan, manfaat, batasan masalah, dan sistematika pembahasan.

**BAB 2 Landasan Kepustakaan**

Bab ini menguraikan penelitian terdahulu yang relevan dan dasar teori yang menjadi acuan penelitian. Kajian pustaka membahas penelitian KD pada detektor objek dan penelitian deteksi objek pada robot humanoid, sedangkan dasar teori meliputi ROBOTIS OP3, RoboCup Humanoid League, YOLO11, pustaka PyTorch dan Ultralytics, KD dan penerapannya pada detektor objek, ROS 2, pelacakan objek BoT-SORT, metrik akurasi deteksi dan kinerja *runtime*, serta variasi antar-*seed*.

**BAB 3 Metodologi Penelitian**

Bab ini menjelaskan tipe penelitian, diagram alir penelitian, dan metode setiap tahap, termasuk rumus metrik pengujian. Rancangan penelitian yang diuraikan meliputi subjek, lokasi, teknik pengumpulan dan analisis data, serta peralatan pendukung.

**BAB 4 Rekayasa Kebutuhan**

Bab ini menguraikan kajian masalah, identifikasi *stakeholder*, kebutuhan fungsional, spesifikasi sistem, serta analisis kebutuhan perangkat keras dan perangkat lunak sistem deteksi objek pada OP3.

**BAB 5 Perancangan dan Implementasi**

Bab ini menjelaskan perancangan perangkat keras dan perangkat lunak, yang meliputi model *student*, rumusan *loss* KD hibrida, *node* deteksi, komunikasi ROS 2, dan data *log*, beserta implementasinya pada server laboratorium dan robot.

**BAB 6 Pengujian**

Bab ini memuat pengujian fungsional dan empat pengujian yang menjawab rumusan masalah secara berurutan, yaitu akurasi berdasarkan mAP; *precision*, *recall*, dan *F1-score*; latensi dan FPS; serta penggunaan CPU dan RAM. Setiap pengujian diuraikan mulai dari tujuan, prosedur, dan hasil sampai analisis hasil. Bab ini ditutup dengan perbandingan langsung KD hibrida dan *teacher* serta evaluasi keseluruhan.

**BAB 7 Penutup**

Bab ini memuat kesimpulan yang menjawab setiap rumusan masalah dan saran untuk penelitian selanjutnya.
