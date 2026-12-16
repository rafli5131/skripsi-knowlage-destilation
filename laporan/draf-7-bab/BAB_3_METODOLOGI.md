# BAB 3 METODOLOGI PENELITIAN

> Isi berkas ini disalin dari naskah skripsi **Skripsi_KD_OP3_v82 (16 Desember 2026)**. Sumber kebenaran tetap berkas DOCX dan PDF di `E:\Kuliah\Thesis\Laporan\Skripsi\`. Gambar tidak disertakan; keterangan gambar tetap dicantumkan supaya nomor dan rujukannya dapat dicocokkan dengan PDF.

## 3.1 Tipe Penelitian

Penelitian ini bertipe implementatif-pengembangan pada bidang Rekayasa Perangkat Cerdas (RPC). Artefak utamanya adalah sistem deteksi objek berbasis ROS 2 yang menjalankan model YOLO11 skala t hasil KD pada komputer *onboard* robot humanoid ROBOTIS OP3. Oleh karena itu, hasil penelitian berupa sistem yang bekerja pada perangkat tertanam, bukan hanya model yang dievaluasi di server.

Tipe ini dipilih karena penelitian membuat artefak yang utuh melalui tahap analisis kebutuhan, perancangan, implementasi, dan pengujian. Metode KD diimplementasikan untuk menghasilkan model yang dijalankan pada *embedded system*, dan kinerja sistem dipengaruhi lebih dari satu variabel, yaitu varian model dan kondisi robot. Kecukupan tipe ini dipenuhi dengan menganalisis minimal empat kebutuhan fungsional dan satu kebutuhan nonfungsional, memodelkan perangkat keras dan perangkat lunak setiap subsistem, lalu menguji kebutuhan tersebut secara sistematis melalui skenario pengujian fungsional dan pengujian kinerja.

## 3.2 Strategi Penelitian

Strategi penelitian ini adalah pembuatan artefak yang disertai eksperimen pembandingan model. Artefak berupa alur pelatihan KD dan sistem deteksi berbasis ROS 2 pada OP3, sedangkan eksperimen membandingkan KD hibrida dengan model berarsitektur sama yang dilatih secara *supervised* dan dengan *teacher*. Subbab ini menguraikan tahapan penelitian, sedangkan metode setiap tahap dijelaskan pada Subbab 3.3 dan rancangan penelitian, yang meliputi subjek, lokasi, teknik pengumpulan dan analisis data, serta peralatan pendukung, dijelaskan pada Subbab 3.4.

Penelitian dilaksanakan mengikuti diagram alir pada Gambar 3.1. Tahap awal berupa studi pustaka serta pengumpulan dan audit himpunan data. Hasil kedua tahap itu menjadi masukan bagi analisis kebutuhan dan perancangan sistem. Setelah itu, *student* dilatih dengan beberapa varian fungsi objektif. Varian KD hibrida disaring dengan satu *seed* pada bagian validasi (VAL), lalu varian terpilih dan pembandingnya dilatih dengan tiga *seed*. *Seed* yang digunakan pada robot juga dipilih pada VAL, sebelum akurasi dievaluasi pada bagian uji (TEST). Model terpilih kemudian diimplementasikan sebagai *node* ROS 2 pada komputer *onboard* OP3.

Pengujian terdiri atas pengujian fungsional dan empat pengujian yang masing-masing menjawab satu rumusan masalah, yaitu mAP, *precision*, *recall*, dan *F1-score*, latensi dan FPS, serta penggunaan CPU dan RAM. Pengujian akurasi dilakukan pada TEST dan pada citra kamera OP3, sedangkan pengujian latensi, FPS, CPU, dan RAM dilakukan secara *live* pada kondisi robot diam dan berjalan. Gambar 3.1 menunjukkan tahapan penelitian beserta subbab dan bab yang menguraikannya, bukan urutan waktu pelaksanaan setiap pengujian. Pemenuhan kebutuhan fungsional dinilai dari log dan bukti yang dihasilkan selama pengujian *runtime*, sehingga pengujian fungsional bersifat retrospektif. Urutan pelaksanaan pengujian dan perbedaannya dengan rencana pada proposal dijelaskan pada Subbab 3.3.5.

**Gambar 3.1** Diagram alir penelitian

## 3.3 Metode Setiap Tahap

Subbab ini menjelaskan metode yang dipakai pada setiap tahap dalam Gambar 3.1 beserta hasilnya.

### 3.3.1 Studi Pustaka

Studi pustaka dilakukan dengan menelusuri artikel jurnal, prosiding, skripsi, dan dokumentasi resmi tentang KD pada detektor objek, deteksi objek pada robot humanoid, arsitektur YOLO11, ROS 2, serta metrik akurasi dan kinerja *runtime*. Setiap klaim yang digunakan dicatat bersama sumber dan halamannya. Hasilnya adalah dasar teori dan posisi penelitian pada Bab 2, serta acuan nilai kebutuhan nonfungsional bagi tahap analisis kebutuhan.

### 3.3.2 Analisis Kebutuhan

Analisis kebutuhan dilakukan dengan mengkaji rumusan masalah, keterbatasan komputer *onboard* OP3 yang hanya mengandalkan CPU, antarmuka ROS 2 yang dipakai robot, dan kebutuhan tim terhadap deteksi bola, gawang, dan robot. Kebutuhan dikelompokkan menjadi kebutuhan perangkat keras, perangkat lunak, fungsional, dan nonfungsional. Setiap kebutuhan diberi kode, rumusan, dan cara verifikasi agar dapat ditelusuri sampai skenario pengujiannya.

Analisis kebutuhan menghasilkan lima kebutuhan fungsional dan satu kebutuhan nonfungsional yang dijabarkan pada Bab 4. Untuk kebutuhan nonfungsional laju pemrosesan, nilai acuan yang dipakai adalah FPS efektif rata-rata minimal 8 pada kondisi diam dan berjalan. Nilai ini diambil dari batas atas rentang 4 sampai 8 FPS yang dinilai Lau dan Pottier (2026) memadai untuk tugas navigasi dan interaksi objek pada robot humanoid. Batas atas dipilih karena tugas navigasi masih dapat berjalan pada laju pembaruan yang lebih rendah, sedangkan tugas interaksi objek lebih diuntungkan oleh laju yang lebih tinggi (Lau dan Pottier, 2026, p. 12). Mengejar dan menendang bola termasuk tugas interaksi objek.

### 3.3.3 Perancangan

Perancangan dilakukan per subsistem, yaitu subsistem pelatihan model di server, subsistem inferensi, dan subsistem *node* ROS 2 di robot. Perangkat keras dimodelkan dengan diagram blok yang menunjukkan hubungan kamera, komputer *onboard*, *sub-controller*, dan *servo*. Perangkat lunak dimodelkan dengan diagram blok untuk mekanisme pelatihan KD, diagram alir untuk alur pelatihan dan *node* deteksi, serta diagram komunikasi *topic* antara kamera, *node* deteksi, dan penampil. Rancangan tersebut disajikan pada Bab 5.

### 3.3.4 Implementasi

Implementasi pelatihan dilakukan pada server laboratorium memakai Ultralytics. Seluruh varian *student* memakai pengaturan pelatihan yang sama, yaitu 100 *epoch*, ukuran *batch* 16, *optimizer* AdamW dengan laju belajar awal 0,001 dan faktor laju belajar akhir 0,01, *warmup* 3 *epoch*, *weight decay* 0,0005, augmentasi *mosaic* yang dimatikan pada 10 *epoch* terakhir, *automatic mixed precision* (AMP) yang dimatikan, *patience* 30, dan ukuran masukan 640. Kedua varian KD hibrida disaring lebih dahulu dengan *seed* 42 pada VAL menggunakan aturan yang ditetapkan sebelum pelatihan. Varian terpilih, model *supervised*, dan KD murni kemudian dilatih dengan ketiga *seed*. Perbedaan antarvarian hanya terletak pada fungsi objektif pelatihan seperti pada Tabel 3.1, sedangkan konfigurasi lengkapnya disajikan pada Tabel A.1 sampai Tabel A.3 di Lampiran A. Bobot distilasi fitur, kotak, dan kelas sebesar 1 serta temperatur 2 ditetapkan sebelum pelatihan dan dipakai sama pada KD murni dan KD hibrida tanpa penyetelan ulang, sehingga KD hibrida hanya berbeda dari KD murni pada penambahan *loss* deteksi berlabel. Nilai temperatur terbaik pada KD detektor berbeda antarpenelitian, misalnya 1 pada Chen, et al. (2017), 4 pada Sharma, et al. (2026), dan 6 pada Sabaghian, Keyvanrad, dan Moghadami (2025). Pada dua penelitian KD dengan YOLO11, temperatur 2 memberi mAP50 tertinggi di antara nilai yang diuji, baik pada distilasi *logit* kelas (Arik dan Ağgül, 2026) maupun pada distilasi fitur per kanal (Saltık, et al., 2025). Kepekaan hasil terhadap bobot dan temperatur yang dipakai diperiksa pada penyaringan perbaikan fungsi objektif yang dilaporkan pada Lampiran G.

Sebagian besar nilai pengaturan pelatihan adalah nilai bawaan Ultralytics 8.4.130, yaitu jumlah *epoch*, ukuran *batch*, ukuran masukan, faktor laju belajar akhir, *warmup*, *weight decay*, bobot *loss* deteksi, dan seluruh augmentasi (Ultralytics, n.d.g). *Optimizer* AdamW dengan laju belajar awal 0,001 mengikuti resep pelatihan *teacher* YOLO11n oleh tim ROBOTIIK Divisi Humanoid. Nilai 0,001 sama dengan nilai bawaan yang dianjurkan Kingma dan Ba (2015, p. 2) untuk Adam. AdamW memisahkan *weight decay* dari langkah pembaruan gradien, sehingga nilai *weight decay* terbaik tidak lagi bergantung pada laju belajar yang dipilih (Loshchilov dan Hutter, 2019). Karena itu, *weight decay* bawaan dapat dipertahankan tanpa disetel bersama laju belajar. AMP dimatikan agar seluruh pelatihan berjalan dalam FP32, sama dengan presisi *teacher* dan presisi inferensi di robot. *Patience* 30 berarti pelatihan dihentikan bila *fitness* VAL tidak membaik selama 30 *epoch* berturut-turut. Menurut Prechelt (1998), kriteria penghentian umumnya dipilih secara *ad hoc*, dan kriteria yang lebih lambat memberi sedikit perbaikan generalisasi dengan waktu pelatihan yang lebih panjang. Nilai 30 dari anggaran 100 *epoch* tergolong longgar. Pada penelitian ini tidak ada *run* yang berhenti sebelum *epoch* ke-100 (Subbab 6.2.3.1), sehingga nilai ini tidak memengaruhi hasil. *Student* diinisialisasi acak karena Ultralytics tidak menyediakan bobot *pretrained* untuk skala t.

**Tabel 3.1** Varian pelatihan *student* dan fungsi objektifnya

| **Varian**       | **Fungsi objektif pelatihan**                                                                                    | **Peran dalam penelitian**                                                            |
|------------------|------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|
| *Supervised*     | $L_{\text{det}}$ dengan label TRAIN                                                                              | Pembanding berarsitektur sama untuk memisahkan pengaruh KD dari pengaruh ukuran model |
| KD murni         | $L_{\text{murni}}$ (Persamaan 5.5) tanpa label, dengan $\lambda_{f} = \lambda_{b} = \lambda_{c} = 1$ dan $T = 2$ | Varian KD tanpa *loss* label                                                          |
| KD hibrida penuh | $L_{\text{hibrida}}$ (Persamaan 5.6) dengan bobot dan temperatur yang sama                                       | Varian KD dengan *loss* label serta distilasi fitur, kotak, dan kelas                 |
| KD hibrida fitur | $L_{\text{det}}$ ditambah distilasi fitur bawaan Ultralytics dengan argumen dis 6,0                              | Varian KD dengan *loss* label dan distilasi fitur saja                                |

Model hasil KD dan *seed* yang dijalankan di robot dipilih hanya berdasarkan hasil pada VAL, dengan aturan seleksi yang ditetapkan sebelum pelatihan. TEST tidak digunakan untuk memilih varian, *checkpoint*, *seed*, maupun ambang, dan hanya dipakai untuk evaluasi akhir. Perbaikan fungsi objektif KD hibrida diuji pada delapan konfigurasi dengan *seed* 42, lalu konfigurasi terbaik dikonfirmasi dengan tiga *seed*; konfigurasi itu hanya menggantikan model hasil KD apabila memenuhi aturan seleksi di VAL. Sebagai pengujian tambahan, *student* juga dilatih dengan *teacher* YOLO11s dan dievaluasi di VAL saja untuk melihat pengaruh ukuran *teacher* yang dibahas pada Subbab 2.2.5. Hasil pengujian tambahan ini disajikan pada Lampiran G dan tidak menggantikan *teacher* utama.

Penelitian ini tidak menggunakan *grid search*, yaitu pelatihan untuk setiap kombinasi nilai hiperparameter. Hiperparameter pelatihan tidak disetel dan dipakai sama pada semua varian agar tidak ada varian yang memperoleh penyetelan lebih banyak. Penyetelan hanya dilakukan pada fungsi objektif KD hibrida melalui delapan konfigurasi di atas, antara lain temperatur kelas 1 dan 4 serta bobot distilasi kotak dan kelas 0,5 dan 2,0 (Lampiran G). *Grid search* tiga nilai untuk temperatur, bobot kotak, dan bobot kelas saja sudah memerlukan 27 *run* untuk satu *seed*.

Implementasi pada robot dilakukan dengan menjalankan model sebagai berkas .pt PyTorch FP32 pada CPU komputer *onboard* di dalam sebuah *node* ROS 2. *Node* tersebut menerima citra dari *topic* kamera, menjalankan deteksi dan pelacakan BoT-SORT, melakukan *publish* hasil deteksi, serta mencatat log *runtime* per *frame*. Rancangan rinci *node* disajikan pada Bab 5.

### 3.3.5 Pengujian

Pengujian terdiri atas pengujian fungsional dan empat skenario pengujian yang disusun mengikuti urutan rumusan masalah, yaitu mAP, *precision*, *recall*, dan *F1-score*, latensi dan FPS, serta penggunaan CPU dan RAM. Setiap skenario disertai rancangan tabel hasil yang kolomnya sama dengan tabel hasil pada Bab 6.

Pengujian *runtime* dan pengujian akurasi pada citra kamera OP3 dilakukan pada dua kondisi robot sesuai Batasan Masalah nomor 9 (Subbab 1.5). Pada kondisi berjalan, tatakan robot mengurangi beban *servo* kaki, dan perintah mulai dan berhenti *gait* dikirim oleh skrip pengujian ke modul jalan op3_manager. Karena *servo* kepala tidak diberi perintah posisi, pergeseran arah kamera hanya dapat berasal dari goyangan badan dan diperiksa dengan batas berikut. Skrip pengujian mengirim perintah mulai setelah 30 *frame* *warm-up*, lalu menghentikan *gait* setelah 63 detik atau lebih awal bila *servo* kepala bergeser lebih dari dua *count*, yaitu sekitar 0,18° karena satu *count* XM430-W350 sama dengan sekitar 0,088° (ROBOTIS, n.d.b), atau aliran data status *servo* terputus. Batas 63 detik membuat *gait* masih berjalan sampai *measurement window* 60 detik berakhir.

#### 3.3.5.1 Skenario Pengujian Fungsional

Pengujian fungsional memakai metode pengujian kotak hitam (*black-box testing*), yaitu pengujian berdasarkan spesifikasi kebutuhan tanpa memeriksa struktur internal program (Khan dan Khan, 2012; Nidhra dan Dondeti, 2012). Setiap kebutuhan fungsional diberi skenario yang memuat prasyarat, masukan, langkah, dan keluaran yang diharapkan, dan skenario dinyatakan berhasil bila keluaran aktual sesuai dengan keluaran yang diharapkan. Penilaian dilakukan secara retrospektif dari log, *metadata*, dan tangkapan *preview* 24 *run* pengujian *runtime*.

Kasus uji setiap kebutuhan disajikan pada Tabel 3.2, sedangkan hasilnya diisi pada Tabel 6.1.

**Tabel 3.2** Rancangan kasus uji kebutuhan fungsional dan nonfungsional

| **ID uji** | **Kebutuhan**                             | **Hasil yang diharapkan**                                                         | **Hasil aktual** | **Status** |
|------------|-------------------------------------------|-----------------------------------------------------------------------------------|------------------|------------|
| UJ-KF-01   | KF-01 Menerima citra kamera OP3           | Setiap *run* memproses *frame* dan tidak ada *error frame*                        |                  |            |
| UJ-KF-02   | KF-02 Mendeteksi bola, gawang, dan robot  | Ketiga kelas muncul sebagai kotak berlabel kelas pada setiap *run*                |                  |            |
| UJ-KF-03   | KF-03 Menyediakan ID pelacakan            | Bola memiliki ID dan ID yang sama muncul pada setiap *frame* selama bola bergerak |                  |            |
| UJ-KF-04   | KF-04 Mencatat data *runtime* per *frame* | Setiap baris memuat *timestamp*, durasi tahap, CPU, RSS, dan kolom *error*        |                  |            |
| UJ-KF-05   | KF-05 Menampilkan *preview*               | Kotak, nama kelas, *confidence*, dan ID tampak pada *preview*                     |                  |            |
| UJ-KNF-01  | KNF-01 Laju pemrosesan                    | FPS efektif rata-rata setiap *run* minimal 8 FPS                                  |                  |            |

#### 3.3.5.2 Skenario Pengujian Akurasi Berdasarkan mAP

Skenario ini menjawab rumusan masalah nomor 1. Pengujian akurasi berdasarkan mAP dilakukan pada TEST dan pada citra kamera OP3. Pada TEST, ketiga *seed* setiap varian *student* diuji bersama *teacher*. Metrik utamanya adalah mAP50-95, dengan mAP50 sebagai metrik pendukung, baik secara keseluruhan maupun per kelas (Subbab 2.2.9). mAP dihitung dari seluruh prediksi dengan *confidence* lebih besar daripada 0,001 dan NMS IoU 0,7.

AP setiap kelas didefinisikan sebagai jumlah Riemann pada Persamaan 3.1, dengan *precision* yang diinterpolasi seperti dijelaskan pada Subbab 2.2.9 (Padilla, et al., 2021).

$AP = \sum_{k = 0}^{K}{\left( R_{r}(k) - R_{r}(k + 1) \right)P_{\text{interp}}\left( R_{r}(k) \right)}$ (3.1)

> Keterangan:
>
> $AP$ : nilai AP untuk satu kelas
>
> $R_{r}(k)$ : nilai *recall* acuan ke-$k$, diurutkan dari yang terbesar sampai yang terkecil, dengan nilai ke-0 sama dengan 1 dan nilai ke-(K + 1) sama dengan 0
>
> $P_{\text{interp}}(R)$ : *precision* tertinggi pada *recall* yang lebih besar atau sama dengan $R$
>
> $k$, $K$ : nomor urut nilai *recall* acuan, dari 0 sampai $K$

Setiap suku penjumlahan adalah luas persegi panjang dengan lebar selisih dua nilai *recall* acuan yang berurutan dan tinggi *precision* terinterpolasi, sehingga jumlahnya mendekati luas daerah yang dibatasi kurva *precision* terhadap *recall*. Pada implementasinya, Ultralytics 8.4.130 memakai 101 nilai *recall* acuan berjarak sama seperti COCO, tetapi menghitung luasnya dengan aturan trapesium, bukan jumlah persegi panjang, sehingga nilainya dapat sedikit berbeda dari Persamaan 3.1 (Ultralytics, n.d.e).

Nilai mAP dihitung sebagai rata-rata AP atas tiga kelas menurut Persamaan 3.2 (Padilla, et al., 2021). Ambang IoU untuk mAP50 dan mAP50-95 mengikuti Subbab 2.2.9.

$mAP = \frac{1}{C}\sum_{i = 1}^{C}{AP}_{i}$ (3.2)

> Keterangan:
>
> $mAP$ : nilai mAP, yaitu rata-rata AP semua kelas
>
> $AP_{i}$ : nilai AP kelas ke-$i$ menurut Persamaan 3.1
>
> $C$ : jumlah kelas; pada penelitian ini $C = 3$, yaitu bola, gawang, dan robot

Pada penelitian ini, mAP50-95 dipakai sebagai metrik utama karena menilai keberhasilan deteksi sekaligus ketepatan letak kotak pada sepuluh ambang IoU. mAP50 hanya mensyaratkan IoU 0,50, sehingga lebih menggambarkan apakah objek ditemukan daripada seberapa tepat kotaknya. IoU (Persamaan 2.3) menentukan TP pada setiap ambang tersebut, sedangkan NMS memakai ambang IoU 0,7 pada evaluasi dan 0,45 pada *node* di robot.

Pengujian akurasi pada citra kamera OP3 mengukur kinerja model dengan kamera yang dipakai robot. Pengujian dilakukan secara *offline* pada komputer *onboard* terhadap dua set *frame* berlabel, dengan metrik dan ambang yang sama dengan pengujian pada TEST. Prediksi pada *frame* tanpa objek dihitung sebagai FP, dan hasil pengujian ini tidak digunakan untuk memilih ulang model maupun ambang. Untuk citra kamera OP3, setiap model dievaluasi melalui dua jalur, yaitu *validator path* bawaan Ultralytics yang juga dipakai pada TEST sehingga angkanya sebanding dengan hasil TEST, dan *predict path* yang sama dengan jalur *node* di robot (*letterbox* 640 dan NMS tanpa *multi-label*). Perbandingan antarmodel pada citra kamera OP3 dinyatakan sebagai temuan hanya bila arahnya sama pada kedua jalur.

Set Kamera 1 terdiri atas 260 *frame* dari satu rangkaian pengambilan, yaitu 200 *frame* berobjek dan 60 *frame* tanpa objek, ditambah 50 *frame* gawang parsial yang dianalisis terpisah. *Frame* dipilih dari sesi yang telah direkam sebelumnya, termasuk sesi dengan objek bergerak, sehingga set ini bersifat retrospektif dan tidak dipisahkan menurut kondisi robot. Label awal dibuat dengan bantuan prediksi KD murni, lalu seluruh *frame* ditinjau dan diperbaiki manual.

Set Kamera 2 direkam pada 12 November 2026 setelah model, ambang, dan protokol ditetapkan dan setelah pengujian *runtime* selesai, dengan 100 *frame* berobjek dan 30 *frame* tanpa objek pada setiap kondisi diam dan berjalan. Seluruh gawang pada set ini tampak sebagian; kotak gawang diberikan pada bagian bawah gawang dan kotak robot hanya pada badan. Label awal berasal dari gabungan prediksi keempat model, sebanyak 52 *frame* sampel dilabeli lebih dahulu tanpa melihat prediksi, dan seluruh *frame* ditinjau manual. Untuk memeriksa kepekaan hasil terhadap pelabelan, 52 *frame* sampel tersebut juga dilabeli oleh peninjau kedua dan dengan konvensi kotak alternatif, yaitu seluruh rangka gawang dan seluruh tubuh robot yang tampak.

Hasil skenario ini disajikan dengan format Tabel 3.3 untuk TEST dan Tabel 3.4 untuk citra kamera OP3. Kedua tabel diisi pada Subbab 6.2 sebagai Tabel 6.4 dan Tabel 6.7.

**Tabel 3.3** Rancangan tabel hasil mAP50 dan mAP50-95 pada TEST

| **Model**         | **mAP50** | **mAP50-95** |
|-------------------|-----------|--------------|
| *Teacher* YOLO11n |           |              |
| KD hibrida        |           |              |
| *Supervised*      |           |              |
| KD murni          |           |              |

**Tabel 3.4** Rancangan tabel hasil mAP pada citra kamera OP3

| **Model**                | **Set 1 mAP50** | **Set 1 mAP50-95** | **Set 2 mAP50** | **Set 2 mAP50-95** |
|--------------------------|-----------------|--------------------|-----------------|--------------------|
| *Teacher* YOLO11n        |                 |                    |                 |                    |
| KD hibrida *seed* 1337   |                 |                    |                 |                    |
| *Supervised* *seed* 1337 |                 |                    |                 |                    |
| KD murni *seed* 42       |                 |                    |                 |                    |

#### 3.3.5.3 Skenario Pengujian *Precision*, *Recall*, dan *F1-Score*

Skenario ini menjawab rumusan masalah nomor 2. *Precision*, *recall*, dan F1 diukur pada data dan model yang sama dengan Subbab 3.3.5.2, yaitu TEST serta Set Kamera 1 dan Set Kamera 2. Ketiganya dihitung pada ambang *confidence* 0,25 dan IoU 0,50, dengan NMS IoU 0,7. Kelas yang tidak memiliki prediksi di atas ambang diberi *precision* 0 sebelum dirata-ratakan antarkelas, sama dengan perlakuan Ultralytics terhadap kelas tanpa prediksi (Ultralytics, n.d.e). F1 keseluruhan dihitung sebagai rata-rata harmonik dari *precision* dan *recall* rata-rata kelas, sedangkan rata-rata F1 per kelas dilaporkan sebagai pelengkap. Ketiga nilai dihitung dengan Persamaan 3.3 sampai Persamaan 3.5 (Padilla, et al., 2021; Ultralytics, n.d.c).

$P = \frac{TP}{TP + FP}$ (3.3)

$R = \frac{TP}{TP + FN}$ (3.4)

$F1 = \frac{2 \cdot P \cdot R}{P + R}$ (3.5)

> Keterangan:
>
> $P$ : *precision*, yaitu proporsi deteksi yang benar di antara seluruh deteksi
>
> $R$ : *recall*, yaitu proporsi objek pada label yang berhasil terdeteksi
>
> $F1$ : rata-rata harmonik *precision* dan *recall*; nilainya tinggi hanya bila keduanya tinggi
>
> $TP$, $FP$, $FN$ : jumlah TP, FP, dan FN seperti dijelaskan pada Subbab 2.2.9

Pada penelitian ini, ambang *confidence* 0,25 ditetapkan sama untuk semua model sebelum evaluasi TEST dan sama dengan ambang *node* di robot. *Precision* yang rendah berarti robot lebih sering menerima deteksi objek yang tidak ada, sedangkan *recall* yang rendah berarti objek yang ada lebih sering terlewat.

Hasil skenario ini disajikan dengan format Tabel 3.5 sampai Tabel 3.7, yang diisi pada Subbab 6.3 sebagai Tabel 6.9, Tabel 6.13, dan Tabel 6.14. Kolom F1 ambang *runtime* memakai *confidence* 0,25 dan NMS IoU 0,45 seperti *node* di robot.

**Tabel 3.5** Rancangan tabel hasil *precision*, *recall*, dan F1 pada TEST

| **Model**         | ***Precision*** | ***Recall*** | **F1** |
|-------------------|-----------------|--------------|--------|
| *Teacher* YOLO11n |                 |              |        |
| KD hibrida        |                 |              |        |
| *Supervised*      |                 |              |        |
| KD murni          |                 |              |        |

**Tabel 3.6** Rancangan tabel hasil *precision*, *recall*, dan F1 pada Set Kamera 1

| **Model**                | ***Precision*** | ***Recall*** | **F1** | **F1 ambang *runtime*** | ***Frame* negatif dengan FP** |
|--------------------------|-----------------|--------------|--------|-------------------------|-------------------------------|
| *Teacher* YOLO11n        |                 |              |        |                         |                               |
| KD hibrida *seed* 1337   |                 |              |        |                         |                               |
| *Supervised* *seed* 1337 |                 |              |        |                         |                               |
| KD murni *seed* 42       |                 |              |        |                         |                               |

**Tabel 3.7** Rancangan tabel hasil *precision*, *recall*, dan F1 pada Set Kamera 2

| **Model**                | ***Precision*** | ***Recall*** | **F1** | **F1 ambang *runtime*** | **TP gawang** |
|--------------------------|-----------------|--------------|--------|-------------------------|---------------|
| *Teacher* YOLO11n        |                 |              |        |                         |               |
| KD hibrida *seed* 1337   |                 |              |        |                         |               |
| *Supervised* *seed* 1337 |                 |              |        |                         |               |
| KD murni *seed* 42       |                 |              |        |                         |               |

#### 3.3.5.4 Skenario Pengujian Latensi dan FPS

Skenario ini menjawab rumusan masalah nomor 3. Pengujian latensi dan FPS dilakukan secara *live* di OP3. KD hibrida, *supervised*, dan *teacher* menjadi pembanding utama, sedangkan KD murni menjadi pembanding pelengkap. Setiap model diuji pada kedua kondisi dengan adegan berisi bola, gawang, serta robot pada posisi bertanda. Tata letak dan jarak objek uji dijelaskan pada Subbab 5.1.1.3. Seluruh lampu ruangan dinyalakan pada setiap *run* agar pencahayaan antar-*run* sama, karena intensitas, arah, dan perubahan cahaya dapat memengaruhi kinerja deteksi objek (Sapkota, et al., 2025).

Seluruh *run* memakai pengaturan yang sama: inferensi FP32 pada CPU dengan masukan 640, *confidence* 0,25, NMS IoU 0,45, pelacakan BoT-SORT, empat *thread* operasi dan dua *thread* antaroperasi PyTorch yang ditetapkan saat inisialisasi *node*, 30 *frame* *warm-up* yang tidak dianalisis, *measurement window* 60 detik, serta *preview* deteksi yang ditampilkan melalui SSH pada laptop. Setiap model diuji tiga kali pada setiap kondisi, sehingga terdapat 24 *run* aktif. Rencana awal menggilir urutan model pada setiap putaran dengan jeda minimal 120 detik. Penyimpangan pelaksanaan dari rencana ini dilaporkan pada Subbab 6.4.2. Sebuah *run* dinyatakan sah bila *measurement window*-nya penuh, *error frame* tidak lebih dari 1%, simpangan *servo* kepala tidak lebih dari 2 *count*, dan gerak sendi sesuai kondisi yang diuji. *Run* yang gagal kriteria diganti, dan *run* yang diganti tetap diarsipkan.

Metrik yang dihitung adalah rata-rata, median, dan P95 latensi untuk prapemrosesan, inferensi, pascapemrosesan, dan keseluruhan *callback*, serta FPS efektif menurut Persamaan 3.6 dari *timestamp* kamera.

$FPS_{\text{efektif}} = \frac{N - 1}{t_{N} - t_{1}}$ (3.6)

> Keterangan:
>
> $FPS_{\text{efektif}}$ : laju pemrosesan, dalam *frame* per detik
>
> $N$ : jumlah *frame* yang diproses dalam *measurement window*
>
> $t_{1}$, $t_{N}$ : *timestamp* kamera pada *frame* pertama dan terakhir, dalam detik
>
> $N - 1$ : jumlah selang antara dua *frame* yang berurutan

Pada penelitian ini, FPS efektif dibandingkan dengan batas KNF-01, yaitu minimal 8 FPS (Subbab 3.3.2). Nilai ini dihitung dari *timestamp* kamera, sehingga menyatakan laju *frame* yang benar-benar diproses *node*. Hasil skenario ini disajikan dengan format Tabel 3.8 dan diisi pada Tabel 6.16.

**Tabel 3.8** Rancangan tabel hasil latensi dan FPS efektif pada OP3

| **Model**    | **Kondisi** | **Latensi (ms)** | **FPS efektif** |
|--------------|-------------|------------------|-----------------|
| *Teacher*    | Diam        |                  |                 |
| KD hibrida   | Diam        |                  |                 |
| *Supervised* | Diam        |                  |                 |
| KD murni     | Diam        |                  |                 |
| *Teacher*    | Berjalan    |                  |                 |
| KD hibrida   | Berjalan    |                  |                 |
| *Supervised* | Berjalan    |                  |                 |
| KD murni     | Berjalan    |                  |                 |

#### 3.3.5.5 Skenario Pengujian Penggunaan CPU dan RAM

Skenario ini menjawab rumusan masalah nomor 4. Penggunaan CPU dan RAM diukur pada 24 *run* yang sama dengan Subbab 3.3.5.4. Metrik yang dihitung adalah penggunaan CPU proses, yang dinyatakan sebagai persentase kapasitas 16 CPU logis komputer *onboard* dan RSS, yaitu memori fisik yang ditempati proses *node*. Hasil skenario ini disajikan dengan format Tabel 3.9 dan diisi pada Tabel 6.19.

**Tabel 3.9** Rancangan tabel hasil penggunaan CPU proses dan RSS pada OP3

<table>
<colgroup>
<col style="width: 15%" />
<col style="width: 12%" />
<col style="width: 32%" />
<col style="width: 22%" />
<col style="width: 16%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Model</strong></th>
<th><strong>Kondisi</strong></th>
<th><p><strong>CPU proses</strong></p>
<p><strong>(% kapasitas 16 CPU logis)</strong></p></th>
<th><p><strong>Setara % satu</strong></p>
<p><strong>CPU logis</strong></p></th>
<th><strong>RSS (MiB)</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><em>Teacher</em></td>
<td>Diam</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr class="even">
<td>KD hibrida</td>
<td>Diam</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr class="odd">
<td><em>Supervised</em></td>
<td>Diam</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr class="even">
<td>KD murni</td>
<td>Diam</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr class="odd">
<td><em>Teacher</em></td>
<td>Berjalan</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr class="even">
<td>KD hibrida</td>
<td>Berjalan</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr class="odd">
<td><em>Supervised</em></td>
<td>Berjalan</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr class="even">
<td>KD murni</td>
<td>Berjalan</td>
<td></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

### 3.3.6 Analisis dan Penarikan Kesimpulan

Hasil pengujian dianalisis dengan memetakan setiap rumusan masalah ke pengujian dan metriknya, seperti pada Tabel 3.10. Untuk rumusan masalah nomor 1 dan 2, KD hibrida dibandingkan dengan model *supervised* untuk melihat pengaruh KD dan dengan *teacher* untuk melihat sisa selisih terhadap model yang lebih besar. Perbandingan dilakukan pada TEST dan pada citra kamera OP3 untuk setiap kondisi robot. Untuk rumusan masalah nomor 3 dan 4, KD hibrida, *supervised*, dan *teacher* dibandingkan pada setiap kondisi, beserta perubahan dari kondisi diam ke kondisi berjalan; perbandingan dengan *supervised* memisahkan pengaruh KD dari pengaruh ukuran *student*. Pengujian fungsional tidak dipetakan ke rumusan masalah, tetapi dipakai untuk memastikan sistem berjalan sesuai kebutuhan sebelum pengujian akurasi dan *runtime*.

**Tabel 3.10** Pemetaan rumusan masalah ke pengujian dan metrik

| **Rumusan masalah** | **Pengujian**                                                             | **Metrik**                        | **Model yang dibandingkan**                                                   |
|---------------------|---------------------------------------------------------------------------|-----------------------------------|-------------------------------------------------------------------------------|
| Nomor 1             | Akurasi berdasarkan mAP pada TEST dan citra kamera OP3 (Subbab 6.2)       | mAP50 dan mAP50-95                | KD hibrida, *supervised*, dan *teacher*; KD murni sebagai pembanding tambahan |
| Nomor 2             | *Precision*, *recall*, dan F1 pada TEST dan citra kamera OP3 (Subbab 6.3) | *Precision*, *recall*, dan F1     | KD hibrida, *supervised*, dan *teacher*; KD murni sebagai pembanding tambahan |
| Nomor 3             | Latensi dan FPS pada *runtime live* (Subbab 6.4)                          | Rata-rata latensi dan FPS efektif | KD hibrida, *supervised*, dan *teacher*; KD murni sebagai pembanding tambahan |
| Nomor 4             | Penggunaan CPU dan RAM pada *runtime live* (Subbab 6.5)                   | Penggunaan CPU dan RSS            | KD hibrida, *supervised*, dan *teacher*; KD murni sebagai pembanding tambahan |

Kesimpulan ditarik untuk menjawab setiap rumusan masalah berdasarkan hasil tersebut. Kesimpulan juga menyebut batas yang berasal dari jumlah *seed*, jumlah *repetition*, kemiripan sumber antarbagian himpunan data, dan cara pengambilan set *frame* kamera OP3.

## 3.4 Rancangan Penelitian

Subbab ini menguraikan subjek, lokasi, teknik pengumpulan data, teknik analisis data, dan peralatan pendukung penelitian.

### 3.4.1 Subjek Penelitian

Subjek penelitian terdiri atas model deteksi objek dan robot. *Teacher* adalah YOLO11n FP32 tiga kelas dengan 2.590.425 parameter yang telah dilatih sebelumnya dan dibekukan selama pelatihan *student*. YOLO11n dipilih sebagai *teacher* karena model tersebut adalah detektor yang digunakan tim ROBOTIIK Divisi Humanoid pada OP3, dan *student* hasil KD perlu dibandingkan langsung dengan model yang dijalankan robot. *Teacher* tersebut telah dilatih dan diperbarui beberapa kali sebagai bagian dari sistem visi robot sebelum penelitian ini dimulai, dan himpunan data yang dipakai untuk melatihnya tidak terdokumentasi lengkap. Karena itu, pengaruh KD dinilai dari perbandingan antar-*student* yang dilatih dengan data dan pengaturan yang sama. Ablasi pada Lampiran G memeriksa pengaruh ukuran *teacher* serta melatih ulang *teacher* YOLO11n pada himpunan data yang sama untuk memeriksa apakah pengaruh KD bergantung pada riwayat *teacher* utama. *Student* adalah YOLO11 skala t dengan faktor kedalaman 0,50 dan faktor lebar 0,125, berjumlah 810.649 parameter, dan diinisialisasi acak. Dari arsitektur *student* tersebut dilatih varian *supervised*, KD murni, dan KD hibrida yang diuraikan pada Subbab 3.3.4.

Robot yang digunakan adalah satu unit ROBOTIS OP3 dengan komputer *onboard* dan kamera sesuai Subbab 1.5. Penelitian ini tidak melibatkan partisipan manusia.

### 3.4.2 Lokasi Penelitian

Penelitian dilaksanakan di Fakultas Ilmu Komputer Universitas Brawijaya. Pelatihan dan evaluasi model dilakukan pada server laboratorium fakultas, sedangkan implementasi *node* dan pengujian pada robot bertempat di Lab A2.22 Ruang Kerja Humanoid.

### 3.4.3 Teknik Pengumpulan Data

Data citra berasal dari himpunan data Roboflow advance_vision_human versi 1 (Humanoid-Atom, 2026) berlisensi CC BY 4.0. Himpunan data ini berisi 6.405 citra berukuran 640 × 640 piksel tanpa augmentasi dengan tiga kelas, yaitu bola (label *ball*), gawang, dan robot. Pembagian bawaan himpunan data dipakai apa adanya: bagian latih (TRAIN) 4.600 citra (6.143 objek), VAL 1.213 citra (1.525 objek), dan TEST 592 citra (734 objek). Himpunan data ini disimpan dan diunduh dari platform Roboflow Universe, dan contoh citra yang memuat setiap kelas disajikan pada Gambar 3.2 sampai Gambar 3.4. Rincian per kelas disajikan pada Tabel B.1 di Lampiran B.

Sebelum pelatihan, himpunan data diaudit untuk memeriksa pasangan citra dan label, keabsahan anotasi, dan kemiripan sumber antarbagian. Keutuhan setiap citra dan label dicatat agar dapat dipastikan bahwa data tidak berubah selama eksperimen. Nama sumber yang sama ditemukan di lebih dari satu bagian (Tabel B.2), sehingga TEST hanya digunakan untuk mengukur generalisasi pada tingkat citra, bukan pada adegan baru. TEST juga pernah dipakai untuk mengevaluasi model terdahulu, sehingga hasil pada TEST tidak diklaim sebagai hasil pada data yang belum pernah dibuka.

**Gambar 3.2** Contoh citra yang memuat kelas bola pada himpunan data di Roboflow

**Gambar 3.3** Contoh citra yang memuat kelas gawang pada himpunan data di Roboflow

**Gambar 3.4** Contoh citra yang memuat kelas robot pada himpunan data di Roboflow

Data lain dikumpulkan dari tiga sumber. Pertama, log pelatihan dan evaluasi setiap *run* beserta berkas konfigurasinya. Kedua, log *runtime* per *frame* dari *node* ROS 2 di OP3 yang mencatat *timestamp* kamera; waktu prapemrosesan, inferensi, dan pascapemrosesan; penggunaan CPU proses; *resident set size* (RSS), yaitu memori fisik yang ditempati proses; serta jumlah deteksi per kelas. Ketiga, dua set *frame* kamera OP3 berlabel untuk pengujian akurasi pada robot, yang diuraikan pada Subbab 3.3.5.2. Seluruh log, tabel hasil, dan skrip pengolahan disimpan di repositori penelitian beserta catatan keutuhan setiap berkas.

### 3.4.4 Teknik Analisis Data

Analisis data bersifat deskriptif. Untuk akurasi, model *supervised*, KD murni, dan varian KD hibrida terpilih masing-masing dilatih dengan tiga *seed*, yaitu 42, 1337, dan 2025. Hasilnya dilaporkan per *seed* serta sebagai rata-rata dan simpangan baku antar-*seed*. Cara ini dipakai karena hasil pelatihan jaringan saraf bervariasi menurut sumber keacakannya, termasuk inisialisasi parameter dan pilihan *seed* (Bouthillier, et al., 2021; Picard, 2021). Pengaruh KD dinyatakan sebagai selisih berpasangan antara model hasil KD dan model *supervised* pada *seed* yang sama. Pada citra kamera OP3, setiap model diwakili oleh satu *checkpoint* yang juga digunakan pada pengujian *runtime*, sehingga hasilnya dilaporkan per model dan per kondisi.

Ketiga *seed* hanya berbeda pada nilai awal pembangkit bilangan acak. Arsitektur *student*, data TRAIN, VAL, dan TEST, pengaturan pelatihan, serta fungsi objektif setiap varian sama pada ketiga *seed*. Karena *student* dilatih tanpa bobot *pretrained*, perbedaan *seed* menghasilkan bobot awal, urutan data, dan augmentasi acak yang berbeda, sehingga setiap *seed* menghasilkan *checkpoint* yang berbeda walaupun pengaturannya sama (Bouthillier, et al., 2021, p. 3; Ultralytics, n.d.b). Angka 42, 1337, dan 2025 hanya menjadi label ketiga *repetition* pelatihan dan tidak menunjukkan urutan mutu model.

Peran ketiga *seed* dalam alur penelitian berbeda. *Seed* 42 dipakai lebih dahulu untuk menyaring varian KD hibrida pada VAL (Tabel 6.2) dan tercantum pada berkas konfigurasi (Kode Program 5.2). *Seed* 1337 dan 2025 menjadi *repetition* bagi varian terpilih dan pembandingnya. *Checkpoint* KD hibrida yang digunakan pada OP3 adalah *seed* 1337 karena memberi mAP50-95 VAL tertinggi di antara ketiga *seed*, dan *checkpoint* KD murni adalah *seed* 42 menurut aturan yang sama (Subbab 6.2.2). *Checkpoint* *supervised* tidak dipilih dari mAP50-95 VAL tertinggi, tetapi memakai *seed* 1337 yang sama dengan KD hibrida. Dengan begitu, perbandingan KD hibrida dan *supervised* di OP3 tetap berupa pasangan ber-*seed* sama, seperti selisih berpasangan pada TEST. Di antara ketiga *seed* *supervised*, *seed* 1337 justru memberi mAP50-95 VAL terendah, yaitu 0,7179, dibandingkan dengan 0,7190 pada *seed* 42 dan 0,7250 pada *seed* 2025 (Tabel 6.3). Nilai setiap *seed* pada TEST disajikan pada Tabel D.1 di Lampiran D.

Untuk *runtime*, setiap pasangan model dan kondisi diukur dalam tiga *repetition*. Nilai yang dilaporkan per *repetition* adalah rata-rata, median, dan persentil ke-95 (P95) latensi, FPS efektif, penggunaan CPU, dan RSS, lalu diringkas sebagai rata-rata dan simpangan baku antar-*repetition*. Median dan P95 dilaporkan di samping rata-rata karena latensi per *frame* tidak diasumsikan berdistribusi normal, sedangkan median dan persentil tidak bergantung pada bentuk distribusi tertentu (Hoefler dan Belli, 2015, p. 5). P95 dipilih sebagai ukuran ekor distribusi yang lebih ketat daripada persentil ke-90 pada MLPerf (Reddi, et al., 2020), sehingga lebih peka terhadap *frame* yang lambat. Dengan tiga *seed* dan tiga *repetition*, penelitian ini tidak memakai uji hipotesis statistik. Perbedaan antarmodel dibahas dari besar selisih dan konsistensinya pada setiap *seed* atau *repetition*. Sebaran dilaporkan sebagai nilai setiap *repetition* dan setiap *seed* (Lampiran C dan Lampiran D) beserta simpangan bakunya. Hoefler dan Belli (2015, p. 4) menganjurkan selang kepercayaan untuk data nondeterministik, tetapi selang kepercayaan tidak dilaporkan di sini karena jumlah *seed* dan *repetition* hanya tiga, sehingga selang yang dihasilkan akan sangat lebar dan tidak informatif.

### 3.4.5 Peralatan Pendukung

Peralatan pendukung penelitian dibagi menurut tempat penggunaannya. Server laboratorium dengan GPU NVIDIA L40 dipakai untuk pelatihan model serta evaluasi pada VAL dan TEST, karena pelatihan memerlukan GPU. Robot ROBOTIS OP3 dengan komputer *onboard* Intel NUC dan kamera Logitech C920 dipakai untuk menjalankan *node* deteksi sekaligus *gait*, dengan tatakan robot sebagai penopang selama kondisi berjalan. Laptop dipakai untuk mengakses OP3 dan server melalui *Secure Shell* (SSH), menampilkan *preview* deteksi, dan menulis laporan.

Perangkat lunak yang dipakai meliputi Ubuntu dan ROS 2 Jazzy pada OP3, Debian pada server, serta Python, PyTorch, dan Ultralytics untuk pelatihan dan inferensi. Spesifikasi perangkat keras, versi perangkat lunak, dan fungsi setiap perangkat dalam penelitian diuraikan pada Subbab 4.5 sebagai bagian dari analisis kebutuhan.
