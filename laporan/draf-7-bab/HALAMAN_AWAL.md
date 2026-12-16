# HALAMAN AWAL

> Isi berkas ini disalin dari naskah skripsi **Skripsi_KD_OP3_v82 (16 Desember 2026)**. Sumber kebenaran tetap berkas DOCX dan PDF di `E:\Kuliah\Thesis\Laporan\Skripsi\`. Gambar tidak disertakan; keterangan gambar tetap dicantumkan supaya nomor dan rujukannya dapat dicocokkan dengan PDF.

> Data pribadi (nama, NIM, NIK, email, dan nama pihak dalam prakata) sengaja tidak dicantumkan di repositori publik. Bagian pengesahan, pernyataan, dan prakata hanya diringkas isinya; teks lengkapnya ada di naskah DOCX/PDF.

**Judul:** IMPLEMENTASI *KNOWLEDGE DISTILLATION* UNTUK DETEKSI OBJEK PADA ROBOT HUMANOID ROBOTIS OP3

## Lembar Pengesahan (ringkasan)

- Skripsi diajukan untuk memenuhi sebagian persyaratan memperoleh gelar Sarjana Teknik, Program Studi Teknik Komputer, Departemen Teknik Informatika, Fakultas Ilmu Komputer, Universitas Brawijaya, Malang, 2026.
- Disetujui oleh dosen pembimbing tunggal dan diketahui oleh Ketua Departemen Teknik Informatika.

## Pernyataan Orisinalitas (ringkasan)

- Penulis menyatakan naskah tidak memuat karya ilmiah orang lain yang pernah diajukan untuk gelar akademik, kecuali yang dikutip dan disebut dalam Daftar Referensi.
- Penulis bersedia skripsi digugurkan dan gelar dibatalkan bila terbukti ada unsur plagiasi.

## Prakata (ringkasan)

- Ucapan syukur dan penjelasan bahwa skripsi disusun untuk memenuhi persyaratan gelar Sarjana Teknik.
- Ucapan terima kasih kepada pihak yang membantu menurut perannya: Tuhan Yang Maha Esa, orang tua dan keluarga, dosen pembimbing tunggal, Ketua Departemen Teknik Informatika, Ketua Program Studi Teknik Komputer, dosen penasihat akademik, Kepala Laboratorium Robotika dan Embedded System, dosen dan staf FILKOM, teman sesama bimbingan, lembaga ROBOTIIK FILKOM dan tim robot humanoid yang menyediakan OP3, serta pengelola server laboratorium. Nama pihak tidak disalin.
- Penutup berisi harapan atas kritik dan saran dari dosen penguji dan pembaca.

## Abstrak

Robot humanoid yang bermain sepak bola harus mengenali bola, gawang, dan robot lain secara mandiri dari kamera di tubuhnya, padahal komputer berukuran kecil yang dapat dibawa robot memiliki daya komputasi terbatas. Pada robot humanoid ROBOTIS OP3, seluruh pemrosesan citra berjalan pada CPU komputer *onboard*, sehingga detektor objek perlu berukuran kecil tanpa kehilangan banyak akurasi. Penelitian ini mengimplementasikan *knowledge distillation* (KD) untuk melatih *student* YOLO11 yang jumlah parameternya sekitar sepertiga *teacher* YOLO11n, lalu menjalankannya sebagai *node* ROS 2 (*Robot Operating System* 2) pada komputer *onboard* OP3. KD hibrida, yang menggabungkan *loss* berlabel dengan distilasi fitur, kotak, dan kelas, dibandingkan dengan *student* berarsitektur sama yang dilatih secara *supervised* dan dengan *teacher*. Setiap *student* dilatih dengan tiga nilai awal acak (*seed*) dan dipilih berdasarkan himpunan validasi, lalu diuji pada himpunan uji, pada citra kamera OP3, dan pada 24 *run* pengujian langsung saat robot diam dan berjalan. Pada himpunan uji, mAP50-95 KD hibrida lebih tinggi daripada *supervised* pada ketiga pasangan *seed*, dengan rata-rata 0,7469 berbanding 0,7225, dan mencapai 95,8% nilai *teacher*, sedangkan F1-nya sedikit di bawah *supervised* dan baru setara pada ambang yang dipakai robot. Pada citra kamera OP3, keunggulan mAP50-95 KD hibrida belum dapat digeneralisasi karena masih terdapat *false detection* pada *frame* tanpa objek dan urutan model berubah bila label dibuat peninjau lain. Pada robot, latensi rata-rata KD hibrida sekitar 65 sampai 71 ms, lebih rendah daripada *teacher* yang sekitar 96 ms, seluruh model memenuhi laju minimal 8 *frame* per detik, dan penggunaan CPU serta memori ketiga model berdekatan. Kecepatan yang lebih tinggi berasal dari ukuran *student*, sedangkan KD menaikkan mAP50-95-nya. Penelitian selanjutnya disarankan menambah data dari kamera OP3 pada beberapa adegan dan menggabungkan KD hibrida dengan kuantisasi untuk menurunkan latensi lebih jauh.

Kata kunci: *knowledge distillation*, deteksi objek, YOLO11, robot humanoid, ROBOTIS OP3, ROS 2

## Abstract

A humanoid soccer robot must recognise the ball, goals, and other robots by itself from its own camera, yet the small computer it can carry has limited computing power. On the ROBOTIS OP3 humanoid robot, all image processing runs on the onboard computer’s CPU, so the detector must be small without losing much accuracy. This study implements knowledge distillation (KD) to train a YOLO11 student with about one third of the parameters of a YOLO11n teacher, and runs it as a ROS 2 (Robot Operating System 2) node on the OP3 onboard computer. Hybrid KD, which combines the labelled loss with feature, box, and class distillation, is compared with a supervised student of the same architecture and with the teacher. Each student is trained with three random seeds and selected on the validation set, then tested on the test set, on OP3 camera frames, and in 24 live runs with the robot idle and walking. On the test set, hybrid KD scores a higher mAP50-95 than the supervised student on all three seed pairs, with a mean of 0.7469 against 0.7225, and reaches 95.8% of the teacher, while its F1 is slightly lower, equal only at the threshold used on the robot. On OP3 camera frames, the mAP50-95 advantage of hybrid KD cannot yet be generalised, because false detections remain on empty frames and the ranking changes with another reviewer’s labels. On the robot, hybrid KD takes about 65 to 71 ms per frame against 96 ms for the teacher, all models exceed 8 frames per second, and their CPU and memory usage are close. The speed gain comes from the smaller student, while KD raises its mAP50-95. Future work should add OP3 camera data from several scenes and combine hybrid KD with quantisation to reduce latency further.

Keywords: knowledge distillation, object detection, YOLO11, humanoid robot, ROBOTIS OP3, ROS 2

## Daftar Istilah dan Singkatan

| **Istilah atau singkatan** | **Keterangan**                                                                                                                             |
|----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| AMP                        | *Automatic mixed precision*, pelatihan dengan campuran presisi 16 dan 32 bit                                                               |
| *Anchor point*             | Setiap posisi pada peta keluaran detektor tempat model membuat prediksi                                                                    |
| AP                         | *Average precision*, luas di bawah kurva *precision*-*recall* untuk satu kelas                                                             |
| BCE                        | *Binary cross-entropy*, *loss* untuk keputusan ada atau tidaknya satu kelas                                                                |
| BGR                        | *Blue, green, red*, urutan kanal warna citra yang dipakai OpenCV                                                                           |
| BoT-SORT                   | Algoritme pelacakan objek yang dipakai *node* deteksi untuk memberi ID                                                                     |
| *Box plot*                 | Grafik ringkas sebaran data berupa kotak dari kuartil pertama sampai ketiga, garis median, dan kumis sampai nilai terendah dan tertinggi   |
| C2PSA                      | *Convolutional block with parallel spatial attention*, blok perhatian spasial pada YOLO11                                                  |
| *Checkpoint*               | Berkas bobot model hasil pelatihan                                                                                                         |
| CIoU                       | *Complete intersection over union*, *loss* regresi kotak yang memperhitungkan tumpang tindih, jarak pusat, dan rasio sisi kotak            |
| CNN                        | *Convolutional neural network*, jaringan saraf konvolusional                                                                               |
| *Confidence*               | Skor keyakinan model terhadap satu deteksi                                                                                                 |
| *Confidence floor*         | Ambang *confidence* terendah pada evaluasi agar hampir semua prediksi ikut dihitung                                                        |
| *Confidence sweep*         | Evaluasi ulang pada beberapa ambang *confidence* untuk melihat perubahan metrik                                                            |
| *Confusion matrix*         | Tabel yang memasangkan kelas label dengan kelas prediksi model                                                                             |
| Conv-BN *fusion*           | Penggabungan lapisan konvolusi dengan lapisan *batch normalization* sesudahnya menjadi satu konvolusi saat model disiapkan untuk inferensi |
| CPU                        | *Central processing unit*                                                                                                                  |
| CPU logis                  | Unit pemroses yang dikenali sistem operasi; komputer *onboard* OP3 memiliki 16 CPU logis dari 12 inti fisik                                |
| CSV                        | *Comma-separated values*, format berkas teks berbentuk tabel                                                                               |
| CUDA                       | *Compute Unified Device Architecture*, platform komputasi paralel NVIDIA untuk menjalankan komputasi pada GPU                              |
| CWD                        | *Channel-wise knowledge distillation*, distilasi sebaran aktivasi setiap kanal fitur                                                       |
| DDR4                       | *Double data rate* generasi keempat, jenis memori RAM                                                                                      |
| DDS                        | *Data Distribution Service*, standar komunikasi yang mendasari ROS 2                                                                       |
| DFL                        | *Distribution focal loss*, *loss* regresi kotak berbentuk distribusi pada YOLO11                                                           |
| DOF                        | *Degree of freedom*, derajat kebebasan gerak                                                                                               |
| *Dot plot*                 | Grafik yang menampilkan satu nilai setiap model sebagai titik pada sumbu bersama                                                           |
| *Epoch*                    | Satu putaran pelatihan atas seluruh data latih                                                                                             |
| *Error frame*              | *Frame* yang gagal diproses oleh *node* deteksi                                                                                            |
| F1                         | *F1-score*, rata-rata harmonik *precision* dan *recall*                                                                                    |
| FCNN                       | *Fully convolutional neural network*, jaringan saraf yang seluruh lapisannya konvolusi                                                     |
| *Fitness*                  | Nilai yang dipakai Ultralytics untuk memilih *checkpoint* terbaik; pada deteksi sama dengan mAP50-95 VAL                                   |
| *Floating point*           | Format bilangan pecahan dengan titik desimal yang dapat bergeser                                                                           |
| FLOPs                      | *Floating point operations*, jumlah operasi bilangan pecahan untuk satu kali inferensi                                                     |
| FN                         | *False negative*, objek berlabel yang tidak terdeteksi                                                                                     |
| FP                         | *False positive*, deteksi yang tidak memiliki pasangan label                                                                               |
| FP16                       | Bilangan *floating point* 16 bit                                                                                                           |
| FP32                       | Bilangan *floating point* 32 bit                                                                                                           |
| FPS                        | *Frames per second*, jumlah *frame* yang diproses setiap detik                                                                             |
| *Frame*                    | Satu citra dari aliran kamera                                                                                                              |
| GFLOPs                     | Miliar operasi *floating point* untuk satu kali inferensi                                                                                  |
| GMC                        | *Global motion compensation*, kompensasi gerak kamera pada pelacak                                                                         |
| GPU                        | *Graphics processing unit*                                                                                                                 |
| *Ground truth*             | Kotak dan kelas acuan dari label himpunan data                                                                                             |
| HDMI                       | *High-Definition Multimedia Interface*, antarmuka keluaran video dan audio digital                                                         |
| ID                         | Nomor identitas objek yang diberikan pelacak                                                                                               |
| IDC                        | *Insulation-displacement connector*, konektor yang dipasang dengan menjepit kabel pipih berjajar                                           |
| IDF1                       | *ID F1 score*, metrik pelacakan yang menilai konsistensi identitas objek                                                                   |
| INT8                       | Bilangan bulat 8 bit                                                                                                                       |
| IoU                        | *Intersection over union*, rasio irisan dan gabungan dua kotak                                                                             |
| JSON                       | *JavaScript Object Notation*, format teks untuk menyimpan data terstruktur berupa pasangan kunci dan nilai                                 |
| KD                         | *Knowledge distillation*                                                                                                                   |
| KD hibrida                 | KD yang menggabungkan *loss* berlabel dengan distilasi fitur, kotak, dan kelas                                                             |
| KD murni                   | KD yang hanya memakai keluaran *teacher* tanpa *loss* berlabel                                                                             |
| KF                         | Kebutuhan fungsional                                                                                                                       |
| KL                         | Kullback-Leibler, ukuran perbedaan dua distribusi peluang                                                                                  |
| KNF                        | Kebutuhan nonfungsional                                                                                                                    |
| KVM                        | *Kernel-based Virtual Machine*, teknologi virtualisasi pada Linux untuk menjalankan mesin virtual                                          |
| L2                         | Ukuran selisih berupa jumlah kuadrat selisih setiap elemen; *loss* L2 memakai ukuran ini                                                   |
| LAN                        | *Local area network*, jaringan komputer lokal                                                                                              |
| LED                        | *Light-emitting diode*, lampu indikator                                                                                                    |
| *Letterbox*                | Penskalaan citra dengan rasio tetap dan penambahan *padding*                                                                               |
| LiPo                       | *Lithium polymer*, jenis baterai isi ulang yang dipakai sebagai catu daya robot                                                            |
| mAP                        | *Mean average precision*, rata-rata AP seluruh kelas                                                                                       |
| mAP50                      | mAP pada ambang IoU 0,50                                                                                                                   |
| mAP50-95                   | Rata-rata mAP pada ambang IoU 0,50 sampai 0,95                                                                                             |
| *Measurement window*       | Rentang waktu pengukuran *runtime* setelah *warm-up*                                                                                       |
| MGD                        | *Masked generative distillation*, distilasi fitur dengan membangkitkan ulang fitur yang ditutup                                            |
| MLPerf                     | Kumpulan tolok ukur standar untuk kinerja pelatihan dan inferensi model pembelajaran mesin                                                 |
| MOTA                       | *Multiple object tracking accuracy*, metrik akurasi pelacakan banyak objek                                                                 |
| MSE                        | *Mean squared error*, rata-rata kuadrat selisih                                                                                            |
| NMS                        | *Non-maximum suppression*, penghapusan kotak yang tumpang tindih                                                                           |
| NVMe                       | *Non-Volatile Memory Express*, protokol penyimpanan SSD melalui jalur PCIe                                                                 |
| ONNX                       | *Open Neural Network Exchange*, format pertukaran model jaringan saraf                                                                     |
| OP3                        | ROBOTIS OP3, robot humanoid yang dipakai dalam penelitian ini                                                                              |
| P95                        | Persentil ke-95                                                                                                                            |
| *Patience*                 | Batas jumlah *epoch* tanpa perbaikan metrik VAL sebelum pelatihan dihentikan                                                               |
| PC                         | *Personal computer*, komputer pribadi                                                                                                      |
| PCIe                       | *Peripheral Component Interconnect Express*, antarmuka berkecepatan tinggi untuk perangkat tambahan                                        |
| PID                        | *Proportional-integral-derivative*, algoritme kendali umpan balik pada aktuator                                                            |
| *Predict path*             | Jalur evaluasi melalui fungsi *predict* Ultralytics, sama dengan jalur *runtime* robot                                                     |
| *Projector*                | Lapisan yang menyamakan jumlah kanal fitur *student* dengan fitur *teacher*                                                                |
| *Publish*                  | Mengirim pesan ROS 2 ke suatu *topic*                                                                                                      |
| PWM                        | *Pulse-width modulation*, pengaturan daya melalui lebar pulsa                                                                              |
| QAT                        | *Quantization-aware training*, pelatihan yang memperhitungkan kuantisasi                                                                   |
| QoS                        | *Quality of Service*, pengaturan cara pesan ROS 2 dikirim                                                                                  |
| RAM                        | *Random access memory*, memori kerja komputer                                                                                              |
| ReID                       | *Re-identification*, pengenalan ulang objek berdasarkan kemiripan tampilan                                                                 |
| ReLU                       | *Rectified linear unit*, fungsi aktivasi yang meneruskan nilai positif dan mengubah nilai negatif menjadi nol                              |
| *Repetition*               | Pengulangan *run* dengan model dan kondisi yang sama                                                                                       |
| *Replay*                   | Pemutaran ulang *frame* terekam secara *offline*                                                                                           |
| ROS                        | *Robot Operating System*, kerangka perangkat lunak untuk robot                                                                             |
| ROS 2                      | *Robot Operating System 2*                                                                                                                 |
| RPC                        | Rekayasa Perangkat Cerdas, bidang kajian penelitian ini                                                                                    |
| RS-485                     | Standar komunikasi serial diferensial yang memungkinkan beberapa perangkat berbagi satu jalur bus                                          |
| RSS                        | *Resident set size*, memori fisik yang dipakai proses                                                                                      |
| *Run*                      | Satu kali pengujian *runtime* selama *measurement window*                                                                                  |
| SD                         | Simpangan baku                                                                                                                             |
| *Seed*                     | Nilai awal pembangkit bilangan acak semu yang menentukan deret bilangan acak selama pelatihan                                              |
| SoC                        | *System on a chip*, prosesor yang memadukan inti komputasi dan pengendali antarmuka dalam satu cip                                         |
| *Soft target*              | Distribusi probabilitas kelas dari *teacher* yang dipakai sebagai target *student*                                                         |
| SPPF                       | *Spatial pyramid pooling - fast*, blok penggabungan fitur berbagai skala pada YOLO11                                                       |
| SSD                        | *Solid-state drive*, media penyimpanan tanpa piringan; pada SSD-MobileNet, SSD berarti *Single Shot MultiBox Detector*                     |
| SSH                        | *Secure Shell*                                                                                                                             |
| *Student*                  | Model kecil yang dilatih                                                                                                                   |
| *Sub-controller*           | Pengendali tingkat bawah yang meneruskan perintah ke *servo*, yaitu OpenCR                                                                 |
| *Subscribe*                | Menerima pesan ROS 2 dari suatu *topic*                                                                                                    |
| *Teacher*                  | Model besar yang menjadi acuan dalam KD                                                                                                    |
| TEST, TRAIN, VAL           | Bagian uji, latih, dan validasi himpunan data                                                                                              |
| *Timestamp*                | Catatan waktu saat suatu *frame* diambil atau diproses                                                                                     |
| TP                         | *True positive*, deteksi yang cocok dengan label                                                                                           |
| *Trade-off*                | Hubungan saling mengorbankan antara dua sifat, misalnya akurasi dan kecepatan                                                              |
| TTL                        | *Transistor-transistor logic*, salah satu antarmuka bus DYNAMIXEL                                                                          |
| UART                       | *Universal asynchronous receiver-transmitter*, antarmuka komunikasi serial                                                                 |
| USB                        | *Universal Serial Bus*, antarmuka serial untuk perangkat tambahan                                                                          |
| *Validator path*           | Jalur evaluasi melalui fungsi *val* Ultralytics                                                                                            |
| YAML                       | *YAML Ain’t Markup Language*, format teks yang dipakai untuk berkas konfigurasi                                                            |
| YOLO                       | *You Only Look Once*, keluarga detektor objek satu tahap                                                                                   |
| YUYV                       | Format piksel YUV 4:2:2 yang dikirim kamera                                                                                                |
