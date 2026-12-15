# BAB 7 PENUTUP

> Isi berkas ini disalin dari naskah skripsi **Skripsi_KD_OP3_v77 (16 Desember 2026)**. Sumber kebenaran tetap berkas DOCX dan PDF di `E:\Kuliah\Thesis\Laporan\Skripsi\`. Gambar tidak disertakan; keterangan gambar tetap dicantumkan supaya nomor dan rujukannya dapat dicocokkan dengan PDF.

## 7.1 Kesimpulan

Sistem deteksi objek berbasis ROS 2 Jazzy yang menjalankan *student* YOLO11 skala t hasil KD sebagai berkas .pt FP32 pada CPU komputer *onboard* OP3 telah diimplementasikan. Sistem menerima citra kamera, melakukan *publish* hasil deteksi bola, gawang, dan robot, menampilkan *preview*, dan mencatat data *runtime* per *frame*. Seluruh kasus uji kebutuhan lulus dengan catatan pada pelacakan dan *preview*. Berdasarkan hasil pengujian, jawaban atas rumusan masalah adalah sebagai berikut.

1.  Pada data uji (TEST), KD hibrida lebih akurat daripada *supervised*, dengan mAP50-95 0,7469 berbanding 0,7225, lebih tinggi pada ketiga pasangan *seed*, dan mencapai 95,8% mAP50-95 *teacher* YOLO11n (0,7800). Pada citra kamera OP3 dengan label penulis, mAP50-95 KD hibrida juga lebih tinggi daripada *supervised* pada kedua set dan kedua jalur evaluasi, tetapi keunggulan ini belum dapat digeneralisasi karena urutan model pada sampel Set Kamera 2 berubah bila memakai label peninjau kedua (Lampiran F).

2.  KD hibrida tidak unggul pada *precision*, *recall*, dan F1. Pada TEST dengan ambang yang dipakai robot, F1-nya (0,9334) setara dengan *supervised* (0,9337) dan sedikit di bawah *teacher* (0,9354). Pada Set Kamera 1, KD hibrida menghasilkan *false detection* pada 21 dari 60 *frame* tanpa objek.

3.  Kedua *student* lebih cepat daripada *teacher*. Latensi rata-rata KD hibrida 64,70 ms (13,60 FPS) saat diam dan 71,47 ms (12,54 FPS) saat berjalan, *supervised* 73,12 ms (12,14 FPS) dan 70,80 ms (12,64 FPS), sedangkan *teacher* 96,24 ms (9,88 FPS) dan 95,85 ms (9,87 FPS). Kecepatan KD hibrida dan *supervised* berdekatan dengan urutan yang berganti antarkondisi, sehingga keunggulan kecepatan berasal dari ukuran *student*, bukan dari KD. Semua model melampaui 8 FPS.

4.  Penggunaan CPU proses KD hibrida, *supervised*, dan *teacher* berturut-turut 81,62, 81,20, dan 83,68% kapasitas 16 CPU logis saat diam serta 81,49, 81,32, dan 83,35% saat berjalan. RAM berupa RSS proses berturut-turut 358,87, 355,93, dan 370,58 MiB saat diam serta 356,31, 359,16, dan 372,42 MiB saat berjalan. Selisih antarmodel ini kecil dan tidak membedakan model. Pada *replay offline*, penggunaan CPU turun dari sekitar 60% menjadi 25% kapasitas ketika pelacakan dimatikan atau OpenBLAS dibatasi satu *thread*. Artinya, beban CPU lebih banyak ditentukan oleh komponen di luar model. Jumlah *thread* selama 24 *run live* tidak terekam, sehingga hal ini belum dapat dipastikan pada pengukuran *live*.

Dibandingkan langsung dengan *teacher*, KD hibrida penuh mempertahankan 95,8% mAP50-95 TEST dengan 31% parameter dan 37% GFLOPs *teacher*, serta menurunkan latensi rata-rata di robot menjadi 67 sampai 75% dari *teacher*. Penghematan ini tidak tampak pada CPU dan RSS proses, dan pada citra kamera OP3 arah selisih akurasinya bergantung pada adegan (Subbab 6.6).

## 7.2 Saran

Saran untuk penelitian berikutnya adalah sebagai berikut.

1.  Mengevaluasi model pada set *frame* kamera OP3 baru dari beberapa adegan dan sesi, dengan label yang dibuat independen dari prediksi model, sebelum memilih model untuk pemakaian di robot.

2.  Menyertakan *predict path*, yaitu jalur inferensi yang sama dengan *runtime* robot, sejak tahap seleksi model pada VAL agar model dipilih dengan jalur yang sama dengan pemakaiannya di robot.

3.  Mengulang pengukuran *runtime* dengan urutan model yang digilir dalam satu hari, mencatat jumlah *thread* PyTorch dan OpenBLAS selama *run*, serta membatasi *thread* OpenBLAS agar beban model dapat dipisahkan dari beban pelacakan.

4.  Menambahkan data pelatihan dari kamera OP3, terutama gawang parsial dan *frame* tanpa objek, untuk menekan *false detection*.

5.  Mengukur kinerja pelacakan dengan label identitas acuan dan metrik seperti MOTA atau IDF1 pada beberapa objek bergerak bila sistem akan dipakai untuk perilaku yang bergantung pada ID objek.

6.  Menggabungkan KD hibrida dengan kuantisasi, misalnya *quantization-aware training* (QAT), yang menyimulasikan pembulatan bobot dan aktivasi ke bilangan bulat 8 bit selama pelatihan (Jacob, et al., 2018; Gholami, et al., 2021; Nagel, et al., 2021). *Student* hasil KD hibrida dapat dijadikan titik awal QAT, lalu model INT8 yang dihasilkan diuji pada OP3 dengan prosedur yang sama untuk melihat apakah latensi dan penggunaan CPU turun lebih jauh tanpa kehilangan akurasi yang telah dicapai.

7.  Meningkatkan sistem deteksi robot dengan YOLO26 dan mengulang penelitian KD pada keluarga YOLO26. YOLO26 menghapus DFL dan menyediakan *head* tanpa NMS (Ultralytics, n.d.h). Karena distilasi lintas keluarga tidak didukung (Ultralytics, n.d.a), *teacher* dan *student* perlu sama-sama YOLO26, dan distilasi kotak perlu dirancang ulang karena keluaran kotak YOLO26 tidak lagi berupa distribusi DFL. Pengujian sebaiknya memakai prosedur yang sama dengan penelitian ini agar hasilnya dapat dibandingkan langsung.
