# HALAMAN AWAL

> Isi berkas ini disalin dari naskah skripsi **Skripsi_KD_OP3_v54 (10 Desember 2026)**. Sumber kebenaran tetap berkas DOCX dan PDF di `E:\Kuliah\Thesis\Laporan\Skripsi\`. Gambar tidak disertakan; keterangan gambar tetap dicantumkan supaya nomor dan rujukannya dapat dicocokkan dengan PDF.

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

Robot humanoid ROBOTIS OP3 menjalankan seluruh pemrosesan citra pada CPU komputer *onboard*, sehingga detektor objek untuk bola, gawang, dan robot harus ringan tanpa kehilangan banyak akurasi. Model yang lebih kecil dapat berjalan lebih cepat, tetapi akurasinya dapat turun bila hanya dilatih dengan label. Penelitian ini bertujuan mengimplementasikan *knowledge distillation* (KD) untuk melatih *student* YOLO11 yang jumlah parameternya sekitar sepertiga *teacher* YOLO11n, lalu menjalankannya sebagai *node* ROS 2 (Robot Operating System 2) pada komputer *onboard* OP3. KD hibrida, yang menggabungkan *loss* berlabel dengan distilasi fitur, kotak, dan kelas, dibandingkan dengan *student* berarsitektur sama yang dilatih secara *supervised*, *student* hasil KD murni, dan *teacher*. Ketiga varian *student* dilatih dengan tiga nilai awal acak (*seed*) dan dipilih hanya berdasarkan himpunan validasi, kemudian diuji pada himpunan uji, pada dua set citra kamera OP3, serta pada 24 *run* pengujian langsung saat robot diam dan berjalan. Pada himpunan uji, mAP50-95 KD hibrida, yaitu ukuran ketepatan deteksi dan letak kotak, lebih tinggi daripada *supervised* pada ketiga pasangan *seed* dan mencapai 95,8% nilai *teacher*. Pada ambang yang dipakai di robot, nilai F1 kedua *student*, yaitu gabungan *precision* dan *recall*, setara. Pada citra kamera OP3, mAP50-95 KD hibrida juga lebih tinggi daripada *supervised* pada kedua set, tetapi belum dapat digeneralisasi karena KD hibrida menghasilkan *false detection* pada sekitar sepertiga *frame* tanpa objek di set pertama dan urutan model berubah bila label dibuat peninjau lain. Pada robot, latensi rata-rata KD hibrida sekitar 65 sampai 71 ms, lebih rendah daripada *teacher* yang sekitar 96 ms. Seluruh model memenuhi kebutuhan laju minimal 8 *frame* per detik, sedangkan penggunaan CPU dan memori tidak membedakan model secara jelas. Dengan demikian, KD hibrida meningkatkan akurasi *student* pada himpunan data, sedangkan peningkatannya pada citra kamera robot belum dapat digeneralisasi. Kecepatan yang lebih tinggi daripada *teacher* berasal dari ukuran *student* yang lebih kecil, bukan dari KD.

Kata kunci: *knowledge distillation*, deteksi objek, YOLO11, robot humanoid, ROBOTIS OP3, ROS 2

## Abstract

*The ROBOTIS OP3 humanoid robot runs all image processing on its onboard CPU, so its ball, goal, and robot detector must be lightweight yet accurate. A smaller model runs faster but may lose accuracy when trained with labels alone. This study implements knowledge distillation (KD) to train a YOLO11 student with about one third of the parameters of a YOLO11n teacher, and deploys it as a ROS 2 (Robot Operating System 2) node on the OP3. Hybrid KD, which combines the labelled loss with feature, box, and class distillation, is compared with a supervised student of the same architecture, a pure KD student, and the teacher. The three student variants are trained with three random seeds and selected on the validation set only, then tested on the test set, on two sets of OP3 camera frames, and in 24 live runs with the robot idle and walking. On the test set, hybrid KD scores a higher mAP50-95, a measure that also rewards precise boxes, than the supervised student on all three seed pairs and reaches 95.8% of the teacher. At the thresholds used on the robot, both students have equal F1 scores. On OP3 camera frames, hybrid KD beats the supervised student in mAP50-95 on both sets, but not yet generally: it produces false detections on about one third of the empty frames in the first set, and the ranking changes with another reviewer's labels. On the robot, hybrid KD takes about 65 to 71 ms per frame, against about 96 ms for the teacher. All models exceed 8 frames per second, and CPU and memory usage barely differ. Hybrid KD thus improves student accuracy on the dataset, but not yet generally on camera frames. The speed advantage over the teacher comes from the smaller student, not from KD.*

*Keywords: knowledge distillation, object detection, YOLO11, humanoid robot, ROBOTIS OP3, ROS 2*

## Daftar Istilah dan Singkatan

| **Istilah atau singkatan** | **Keterangan**                                                                                                                           |
|----------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| *Anchor point*             | Setiap posisi pada peta keluaran detektor tempat model membuat prediksi                                                                  |
| AP                         | *Average precision*, luas di bawah kurva *precision*-*recall* untuk satu kelas                                                           |
| BCE                        | *Binary cross-entropy*, *loss* untuk keputusan ada atau tidaknya satu kelas                                                              |
| BoT-SORT                   | Algoritme pelacakan objek yang dipakai *node* deteksi untuk memberi ID                                                                   |
| *Box plot*                 | Grafik ringkas sebaran data berupa kotak dari kuartil pertama sampai ketiga, garis median, dan kumis sampai nilai terendah dan tertinggi |
| C2PSA                      | *Convolutional block with parallel spatial attention*, blok perhatian spasial pada YOLO11                                                |
| *Checkpoint*               | Berkas bobot model hasil pelatihan                                                                                                       |
| CNN                        | *Convolutional neural network*, jaringan saraf konvolusional                                                                             |
| *Confidence*               | Skor keyakinan model terhadap satu deteksi                                                                                               |
| *Confidence floor*         | Ambang *confidence* terendah pada evaluasi agar hampir semua prediksi ikut dihitung                                                      |
| *Confidence sweep*         | Evaluasi ulang pada beberapa ambang *confidence* untuk melihat perubahan metrik                                                          |
| *Confusion matrix*         | Tabel yang memasangkan kelas label dengan kelas prediksi model                                                                           |
| CPU                        | *Central processing unit*                                                                                                                |
| CPU logis                  | Unit pemroses yang dikenali sistem operasi; komputer *onboard* OP3 memiliki 16 CPU logis dari 12 inti fisik                              |
| CSV                        | *Comma-separated values*, format berkas teks berbentuk tabel                                                                             |
| DDS                        | *Data Distribution Service*, standar komunikasi yang mendasari ROS 2                                                                     |
| DFL                        | *Distribution focal loss*, *loss* regresi kotak berbentuk distribusi pada YOLO11                                                         |
| *Dot plot*                 | Grafik yang menampilkan satu nilai setiap model sebagai titik pada sumbu bersama                                                         |
| *Edge device*              | Perangkat berdaya komputasi terbatas tempat model dijalankan secara lokal                                                                |
| *Epoch*                    | Satu putaran pelatihan atas seluruh data latih                                                                                           |
| *Error bar*                | Garis pada grafik yang menunjukkan sebaran nilai, di sini simpangan baku                                                                 |
| *Error frame*              | *Frame* yang gagal diproses oleh *node* deteksi                                                                                          |
| F1                         | *F1-score*, rata-rata harmonik *precision* dan *recall*                                                                                  |
| *Field of view*            | Bidang yang terlihat oleh kamera                                                                                                         |
| *Fitness*                  | Nilai yang dipakai Ultralytics untuk memilih *checkpoint* terbaik; pada deteksi sama dengan mAP50-95 VAL                                 |
| *Floating point*           | Format bilangan pecahan dengan titik desimal yang dapat bergeser                                                                         |
| FN                         | *False negative*, objek berlabel yang tidak terdeteksi                                                                                   |
| FP                         | *False positive*, deteksi yang tidak memiliki pasangan label                                                                             |
| FP32                       | Bilangan *floating point* 32 bit                                                                                                         |
| FPS                        | *Frames per second*, jumlah *frame* yang diproses setiap detik                                                                           |
| *Frame*                    | Satu citra dari aliran kamera                                                                                                            |
| GFLOPs                     | Miliar operasi *floating point* untuk satu kali inferensi                                                                                |
| GMC                        | *Global motion compensation*, kompensasi gerak kamera pada pelacak                                                                       |
| GPU                        | *Graphics processing unit*                                                                                                               |
| *Ground truth*             | Kotak dan kelas acuan dari label himpunan data                                                                                           |
| *Hash*                     | Nilai ringkas berukuran tetap yang dihitung dari isi berkas; perubahan kecil pada berkas menghasilkan nilai yang berbeda                 |
| ID                         | Nomor identitas objek yang diberikan pelacak                                                                                             |
| IDF1                       | *ID F1 score*, metrik pelacakan yang menilai konsistensi identitas objek                                                                 |
| INT8                       | Bilangan bulat 8 bit                                                                                                                     |
| IoU                        | *Intersection over union*, rasio irisan dan gabungan dua kotak                                                                           |
| KD                         | *Knowledge distillation*                                                                                                                 |
| KD hibrida                 | KD yang menggabungkan *loss* berlabel dengan distilasi fitur, kotak, dan kelas                                                           |
| KD murni                   | KD yang hanya memakai keluaran *teacher* tanpa *loss* berlabel                                                                           |
| KF                         | Kebutuhan fungsional                                                                                                                     |
| KL                         | Kullback-Leibler, ukuran perbedaan dua distribusi peluang                                                                                |
| KNF                        | Kebutuhan nonfungsional                                                                                                                  |
| KRI                        | Kontes Robot Indonesia                                                                                                                   |
| KRSBI                      | Kontes Robot Sepak Bola Indonesia                                                                                                        |
| KRSBIH                     | KRSBI Humanoid, divisi KRSBI untuk robot berbentuk manusia                                                                               |
| *Letterbox*                | Penskalaan citra dengan rasio tetap dan penambahan *padding*                                                                             |
| mAP                        | *Mean average precision*, rata-rata AP seluruh kelas                                                                                     |
| mAP50                      | mAP pada ambang IoU 0,50                                                                                                                 |
| mAP50-95                   | Rata-rata mAP pada ambang IoU 0,50 sampai 0,95                                                                                           |
| *Measurement window*       | Rentang waktu pengukuran *runtime* setelah *warm-up*                                                                                     |
| MOTA                       | *Multiple object tracking accuracy*, metrik akurasi pelacakan banyak objek                                                               |
| NMS                        | *Non-maximum suppression*, penghapusan kotak yang tumpang tindih                                                                         |
| ONNX                       | *Open Neural Network Exchange*, format pertukaran model jaringan saraf                                                                   |
| OP3                        | ROBOTIS OP3, robot humanoid yang dipakai dalam penelitian ini                                                                            |
| P95                        | Persentil ke-95                                                                                                                          |
| *Patience*                 | Batas jumlah *epoch* tanpa perbaikan metrik VAL sebelum pelatihan dihentikan                                                             |
| *Predict path*             | Jalur evaluasi melalui fungsi *predict* Ultralytics, sama dengan jalur *runtime* robot                                                   |
| *Projector*                | Lapisan yang menyamakan jumlah kanal fitur *student* dengan fitur *teacher*                                                              |
| PTQ                        | *Post-training quantization*, kuantisasi sesudah pelatihan                                                                               |
| *Publish*                  | Mengirim pesan ROS 2 ke suatu *topic*                                                                                                    |
| QAT                        | *Quantization-aware training*, pelatihan yang memperhitungkan kuantisasi                                                                 |
| QoS                        | *Quality of Service*, pengaturan cara pesan ROS 2 dikirim                                                                                |
| *Repetition*               | Pengulangan *run* dengan model dan kondisi yang sama                                                                                     |
| *Replay*                   | Pemutaran ulang *frame* terekam secara *offline*                                                                                         |
| ROS 2                      | *Robot Operating System 2*                                                                                                               |
| RSS                        | *Resident set size*, memori fisik yang dipakai proses                                                                                    |
| *Run*                      | Satu kali pengujian *runtime* selama *measurement window*                                                                                |
| SD                         | Simpangan baku                                                                                                                           |
| *Seed*                     | Nilai awal pembangkit bilangan acak semu yang menentukan deret bilangan acak selama pelatihan                                            |
| SHA-256                    | Fungsi *hash* 256 bit yang digunakan untuk memeriksa keutuhan berkas                                                                     |
| *Soft target*              | Distribusi probabilitas kelas dari *teacher* yang dipakai sebagai target *student*                                                       |
| SPPF                       | *Spatial pyramid pooling - fast*, blok penggabungan fitur berbagai skala pada YOLO11                                                     |
| SSH                        | *Secure Shell*                                                                                                                           |
| *Student*                  | Model kecil yang dilatih                                                                                                                 |
| *Sub-controller*           | Pengendali tingkat bawah yang meneruskan perintah ke *servo*, yaitu OpenCR                                                               |
| *Subscribe*                | Menerima pesan ROS 2 dari suatu *topic*                                                                                                  |
| *Teacher*                  | Model besar yang menjadi acuan dalam KD                                                                                                  |
| TEST, TRAIN, VAL           | Bagian uji, latih, dan validasi himpunan data                                                                                            |
| *Timestamp*                | Catatan waktu saat suatu *frame* diambil atau diproses                                                                                   |
| TP                         | *True positive*, deteksi yang cocok dengan label                                                                                         |
| *Trade-off*                | Hubungan saling mengorbankan antara dua sifat, misalnya akurasi dan kecepatan                                                            |
| TTL                        | *Transistor-transistor logic*, salah satu antarmuka bus DYNAMIXEL                                                                        |
| UART                       | *Universal asynchronous receiver-transmitter*, antarmuka komunikasi serial                                                               |
| *Validator path*           | Jalur evaluasi melalui fungsi *val* Ultralytics                                                                                          |
| YOLO                       | *You Only Look Once*, keluarga detektor objek satu tahap                                                                                 |
