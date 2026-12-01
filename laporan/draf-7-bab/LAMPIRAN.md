# LAMPIRAN

> Isi berkas ini disalin dari naskah skripsi **Skripsi_KD_OP3_v38 (2 Desember 2026)**. Sumber kebenaran tetap berkas DOCX dan PDF di `E:\Kuliah\Thesis\Laporan\Skripsi\`. Gambar tidak disertakan; keterangan gambar tetap dicantumkan supaya nomor dan rujukannya dapat dicocokkan dengan PDF.

## LAMPIRAN A KONFIGURASI PELATIHAN

Lampiran ini memuat konfigurasi pelatihan yang sama untuk seluruh varian *student* pada Ultralytics 8.4.130. Nilainya disajikan pada Tabel A.1 sampai Tabel A.3. Parameter lain yang tidak tercantum menggunakan nilai bawaan Ultralytics 8.4.130.

### A.1 Hiperparameter Optimisasi dan *Loss*

**Tabel A.1** Hiperparameter optimisasi dan *loss*

| **Parameter**   | **Nilai**      | **Keterangan**                                             |
|-----------------|----------------|------------------------------------------------------------|
| epochs          | 100            | Jumlah *epoch*                                             |
| batch           | 16             | Ukuran *batch*                                             |
| imgsz           | 640            | Ukuran sisi citra masukan dalam piksel                     |
| optimizer       | AdamW          | *Optimizer*                                                |
| lr0             | 0,001          | Laju belajar awal                                          |
| lrf             | 0,01           | Faktor laju belajar akhir                                  |
| momentum        | 0,937          | *Momentum*                                                 |
| weight_decay    | 0,0005         | *Weight decay*                                             |
| warmup_epochs   | 3              | Jumlah *epoch warmup*                                      |
| warmup_momentum | 0,8            | *Momentum* awal selama *warmup*                            |
| warmup_bias_lr  | 0,1            | Laju belajar awal bias selama *warmup*                     |
| box             | 7,5            | Bobot *loss* kotak dalam $L_{\text{det}}$                  |
| cls             | 0,5            | Bobot *loss* kelas dalam $L_{\text{det}}$                  |
| dfl             | 1,5            | Bobot DFL dalam $L_{\text{det}}$                           |
| amp             | false          | AMP dimatikan                                              |
| patience        | 30             | Batas *epoch* tanpa perbaikan sebelum pelatihan dihentikan |
| pretrained      | false          | *Student* diinisialisasi acak                              |
| deterministic   | true           | Mode deterministik diaktifkan                              |
| seed            | 42, 1337, 2025 | Satu *run* per *seed*                                      |
| iou             | 0,7            | Ambang IoU NMS saat validasi                               |
| max_det         | 300            | Jumlah deteksi maksimum per citra                          |

### A.2 Augmentasi Data

**Tabel A.2** Augmentasi data

| **Parameter**               | **Nilai** | **Keterangan**                                  |
|-----------------------------|-----------|-------------------------------------------------|
| hsv_h                       | 0,015     | Rentang perubahan *hue*                         |
| hsv_s                       | 0,7       | Rentang perubahan saturasi                      |
| hsv_v                       | 0,4       | Rentang perubahan kecerahan                     |
| translate                   | 0,1       | Rentang pergeseran citra                        |
| scale                       | 0,5       | Rentang perubahan skala citra                   |
| fliplr                      | 0,5       | Peluang pencerminan horizontal                  |
| flipud                      | 0         | Pencerminan vertikal tidak dipakai              |
| degrees, shear, perspective | 0         | Rotasi, geseran, dan perspektif tidak digunakan |
| mosaic                      | 1,0       | Peluang augmentasi *mosaic*                     |
| close_mosaic                | 10        | *Mosaic* dimatikan pada 10 *epoch* terakhir     |
| mixup, cutmix, copy_paste   | 0         | Tidak dipakai                                   |

### A.3 Parameter Distilasi

**Tabel A.3** Parameter distilasi

| **Parameter**                 | **KD murni**      | **KD hibrida penuh** | **KD hibrida fitur**                       |
|-------------------------------|-------------------|----------------------|--------------------------------------------|
| *Loss* label $L_{\text{det}}$ | Tidak             | Ya                   | Ya                                         |
| Bobot fitur $\lambda_{f}$     | 1,0               | 1,0                  | 6,0 (dis)                                  |
| Bobot kotak $\lambda_{b}$     | 1,0               | 1,0                  | 0                                          |
| Bobot kelas $\lambda_{c}$     | 1,0               | 1,0                  | 0                                          |
| Temperatur $T$                | 2,0               | 2,0                  | Tidak berpengaruh karena $\lambda_{c} = 0$ |
| *Teacher*                     | YOLO11n FP32 beku | YOLO11n FP32 beku    | YOLO11n FP32 beku                          |

## LAMPIRAN B RINCIAN HIMPUNAN DATA

Lampiran ini merinci jumlah citra dan anotasi setiap bagian himpunan data berdasarkan audit sebelum pelatihan, seperti pada Tabel B.1 dan Tabel B.2.

### B.1 Distribusi Anotasi per Kelas

**Tabel B.1** Distribusi anotasi per kelas

| **Bagian** | **Citra** | **Anotasi** | **Bola** | **Gawang** | **Robot** | **Citra tanpa objek** |
|------------|-----------|-------------|----------|------------|-----------|-----------------------|
| TRAIN      | 4.600     | 6.143       | 881      | 3.662      | 1.600     | 4                     |
| VAL        | 1.213     | 1.525       | 182      | 1.048      | 295       | 2                     |
| TEST       | 592       | 734         | 83       | 532        | 119       | 1                     |
| Jumlah     | 6.405     | 8.402       | 1.146    | 5.242      | 2.014     | 7                     |

Kelas gawang mendominasi setiap bagian, yaitu sekitar 59,6% anotasi TRAIN dan 72,5% anotasi TEST. Jumlah anotasi bola dan robot pada TEST juga terbatas, sehingga metrik per kelas ikut dilaporkan.

### B.2 Nama Sumber Bersama Antarbagian

**Tabel B.2** Nama sumber bersama antarbagian

| **Pasangan bagian** | **Nama sumber bersama** |
|---------------------|-------------------------|
| TRAIN dan VAL       | 326                     |
| TRAIN dan TEST      | 176                     |
| VAL dan TEST        | 155                     |

Nama sumber diperoleh dengan membuang akhiran .rf.\<hash\> dari nama berkas Roboflow. Jumlah ini adalah irisan nama dasar, bukan jumlah citra yang pasti duplikat, dan perbandingan piksel tidak menemukan pasangan citra yang identik.

## LAMPIRAN C HASIL *RUNTIME* SETIAP *RUN*

Lampiran ini memuat hasil setiap *run* pengujian *runtime* pada Subbab 6.4 dan Subbab 6.5. Latensi dihitung dari seluruh *frame* dalam *measurement window* setelah *warm-up*, FPS efektif menurut Persamaan 2.15, dan RSS sebagai rata-rata selama *measurement window*. CPU dinyatakan sebagai persentase kapasitas 16 CPU logis, sedangkan angka di bawahnya dalam kurung adalah nilai yang sama per satu CPU logis (nilai kapasitas dikali 16). Nilai pada Tabel C.1 diambil dari T36 di repositori penelitian (rincian pada Tabel E.1).

**Tabel C.1** Hasil *runtime* setiap *run*

<table>
<colgroup>
<col style="width: 12%" />
<col style="width: 10%" />
<col style="width: 14%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 9%" />
<col style="width: 10%" />
<col style="width: 11%" />
<col style="width: 10%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Model</strong></th>
<th><strong>Kondisi</strong></th>
<th><em><strong>Repetition</strong></em></th>
<th><p><strong>Latensi</strong></p>
<p><strong>rata-rata</strong></p>
<p><strong>(ms)</strong></p></th>
<th><p><strong>Median</strong></p>
<p><strong>(ms)</strong></p></th>
<th><p><strong>P95</strong></p>
<p><strong>(ms)</strong></p></th>
<th><p><strong>FPS</strong></p>
<p><strong>efektif</strong></p></th>
<th><strong>CPU (%)</strong></th>
<th><p><strong>RSS</strong></p>
<p><strong>(MiB)</strong></p></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><em>Teacher</em></td>
<td>Diam</td>
<td>1</td>
<td>98,91</td>
<td>76,48</td>
<td>180,21</td>
<td>9,72</td>
<td><p>83,12</p>
<p>(1.329,91)</p></td>
<td>370,03</td>
</tr>
<tr class="even">
<td><em>Teacher</em></td>
<td>Diam</td>
<td>2</td>
<td>92,15</td>
<td>78,59</td>
<td>181,84</td>
<td>10,24</td>
<td><p>84,32</p>
<p>(1.349,11)</p></td>
<td>369,66</td>
</tr>
<tr class="odd">
<td><em>Teacher</em></td>
<td>Diam</td>
<td>3</td>
<td>97,67</td>
<td>78,19</td>
<td>181,73</td>
<td>9,69</td>
<td><p>83,60</p>
<p>(1.337,67)</p></td>
<td>372,06</td>
</tr>
<tr class="even">
<td>KD hibrida</td>
<td>Diam</td>
<td>1</td>
<td>66,82</td>
<td>52,26</td>
<td>157,52</td>
<td>13,20</td>
<td><p>81,49</p>
<p>(1.303,85)</p></td>
<td>358,63</td>
</tr>
<tr class="odd">
<td>KD hibrida</td>
<td>Diam</td>
<td>2</td>
<td>63,08</td>
<td>49,28</td>
<td>161,77</td>
<td>13,75</td>
<td><p>81,40</p>
<p>(1.302,47)</p></td>
<td>357,76</td>
</tr>
<tr class="even">
<td>KD hibrida</td>
<td>Diam</td>
<td>3</td>
<td>64,21</td>
<td>49,83</td>
<td>162,58</td>
<td>13,85</td>
<td><p>81,97</p>
<p>(1.311,58)</p></td>
<td>360,21</td>
</tr>
<tr class="odd">
<td><em>Supervised</em></td>
<td>Diam</td>
<td>1</td>
<td>74,48</td>
<td>58,74</td>
<td>161,82</td>
<td>12,00</td>
<td><p>81,29</p>
<p>(1.300,69)</p></td>
<td>354,96</td>
</tr>
<tr class="even">
<td><em>Supervised</em></td>
<td>Diam</td>
<td>2</td>
<td>69,39</td>
<td>57,48</td>
<td>158,52</td>
<td>12,47</td>
<td><p>80,96</p>
<p>(1.295,37)</p></td>
<td>359,63</td>
</tr>
<tr class="odd">
<td><em>Supervised</em></td>
<td>Diam</td>
<td>3</td>
<td>75,48</td>
<td>59,95</td>
<td>161,49</td>
<td>11,94</td>
<td><p>81,34</p>
<p>(1.301,47)</p></td>
<td>353,19</td>
</tr>
<tr class="even">
<td>KD murni</td>
<td>Diam</td>
<td>1</td>
<td>72,90</td>
<td>59,49</td>
<td>164,94</td>
<td>12,13</td>
<td><p>81,09</p>
<p>(1.297,43)</p></td>
<td>350,73</td>
</tr>
<tr class="odd">
<td>KD murni</td>
<td>Diam</td>
<td>2</td>
<td>74,60</td>
<td>59,04</td>
<td>163,53</td>
<td>12,04</td>
<td><p>81,37</p>
<p>(1.301,98)</p></td>
<td>357,65</td>
</tr>
<tr class="even">
<td>KD murni</td>
<td>Diam</td>
<td>3</td>
<td>74,78</td>
<td>59,13</td>
<td>163,25</td>
<td>12,05</td>
<td><p>81,33</p>
<p>(1.301,21)</p></td>
<td>362,52</td>
</tr>
<tr class="odd">
<td><em>Teacher</em></td>
<td>Berjalan</td>
<td>1</td>
<td>96,41</td>
<td>77,00</td>
<td>180,86</td>
<td>9,80</td>
<td><p>83,12</p>
<p>(1.329,97)</p></td>
<td>371,36</td>
</tr>
<tr class="even">
<td><em>Teacher</em></td>
<td>Berjalan</td>
<td>2</td>
<td>96,75</td>
<td>78,73</td>
<td>181,19</td>
<td>9,75</td>
<td><p>83,29</p>
<p>(1.332,64)</p></td>
<td>367,92</td>
</tr>
<tr class="odd">
<td><em>Teacher</em></td>
<td>Berjalan</td>
<td>3</td>
<td>94,40</td>
<td>75,37</td>
<td>180,01</td>
<td>10,07</td>
<td><p>83,62</p>
<p>(1.337,99)</p></td>
<td>377,97</td>
</tr>
<tr class="even">
<td>KD hibrida</td>
<td>Berjalan</td>
<td>1</td>
<td>68,37</td>
<td>56,70</td>
<td>158,92</td>
<td>12,87</td>
<td><p>81,24</p>
<p>(1.299,77)</p></td>
<td>358,13</td>
</tr>
<tr class="odd">
<td>KD hibrida</td>
<td>Berjalan</td>
<td>2</td>
<td>71,72</td>
<td>59,52</td>
<td>160,74</td>
<td>12,64</td>
<td><p>81,72</p>
<p>(1.307,51)</p></td>
<td>354,03</td>
</tr>
<tr class="even">
<td>KD hibrida</td>
<td>Berjalan</td>
<td>3</td>
<td>74,32</td>
<td>61,31</td>
<td>161,78</td>
<td>12,12</td>
<td><p>81,50</p>
<p>(1.304,03)</p></td>
<td>356,76</td>
</tr>
<tr class="odd">
<td><em>Supervised</em></td>
<td>Berjalan</td>
<td>1</td>
<td>71,65</td>
<td>56,90</td>
<td>161,84</td>
<td>12,36</td>
<td><p>81,03</p>
<p>(1.296,41)</p></td>
<td>361,63</td>
</tr>
<tr class="even">
<td><em>Supervised</em></td>
<td>Berjalan</td>
<td>2</td>
<td>67,77</td>
<td>54,89</td>
<td>159,98</td>
<td>13,23</td>
<td><p>81,75</p>
<p>(1.307,93)</p></td>
<td>362,18</td>
</tr>
<tr class="odd">
<td><em>Supervised</em></td>
<td>Berjalan</td>
<td>3</td>
<td>72,99</td>
<td>59,74</td>
<td>161,70</td>
<td>12,31</td>
<td><p>81,19</p>
<p>(1.299,04)</p></td>
<td>353,68</td>
</tr>
<tr class="even">
<td>KD murni</td>
<td>Berjalan</td>
<td>1</td>
<td>74,75</td>
<td>58,63</td>
<td>162,51</td>
<td>12,10</td>
<td><p>81,02</p>
<p>(1.296,29)</p></td>
<td>365,05</td>
</tr>
<tr class="odd">
<td>KD murni</td>
<td>Berjalan</td>
<td>2</td>
<td>73,39</td>
<td>58,37</td>
<td>162,35</td>
<td>12,17</td>
<td><p>81,03</p>
<p>(1.296,56)</p></td>
<td>355,69</td>
</tr>
<tr class="even">
<td>KD murni</td>
<td>Berjalan</td>
<td>3</td>
<td>69,82</td>
<td>56,56</td>
<td>159,18</td>
<td>12,38</td>
<td><p>80,88</p>
<p>(1.294,10)</p></td>
<td>359,81</td>
</tr>
</tbody>
</table>

## LAMPIRAN D AKURASI SETIAP *SEED* PADA TEST

Lampiran ini memuat akurasi setiap *checkpoint* pada 592 citra TEST yang diringkas pada Tabel 6.3 dan Tabel 6.10. *Teacher* diwakili satu *checkpoint*. *Precision*, *recall*, dan F1 dihitung pada *confidence* \> 0,25 dan IoU 0,50 melalui *validator path*.

**Tabel D.1** Akurasi setiap *seed* pada TEST

| **Model**         | ***Seed*** | **mAP50** | **mAP50-95** | ***Precision*** | ***Recall*** | **F1** |
|-------------------|------------|-----------|--------------|-----------------|--------------|--------|
| *Teacher* YOLO11n | \-         | 0,9642    | 0,7800       | 0,8915          | 0,9697       | 0,9290 |
| KD hibrida penuh  | 42         | 0,9592    | 0,7447       | 0,8498          | 0,9694       | 0,9057 |
| KD hibrida penuh  | 1337       | 0,9577    | 0,7468       | 0,8513          | 0,9694       | 0,9065 |
| KD hibrida penuh  | 2025       | 0,9579    | 0,7492       | 0,8546          | 0,9707       | 0,9089 |
| *Supervised*      | 42         | 0,9585    | 0,7203       | 0,8573          | 0,9685       | 0,9095 |
| *Supervised*      | 1337       | 0,9578    | 0,7265       | 0,8632          | 0,9673       | 0,9123 |
| *Supervised*      | 2025       | 0,9639    | 0,7208       | 0,8622          | 0,9738       | 0,9146 |
| KD murni          | 42         | 0,9481    | 0,6744       | 0,7451          | 0,9613       | 0,8395 |
| KD murni          | 1337       | 0,9403    | 0,6531       | 0,7404          | 0,9632       | 0,8372 |
| KD murni          | 2025       | 0,9455    | 0,6616       | 0,7787          | 0,9648       | 0,8618 |

Sumber: hasil pengujian, diolah dari ringkasan_per_model.csv verifikasi jalur TEST (rincian pada Tabel E.1)

## LAMPIRAN E JEJAK DATA HASIL PENGUJIAN

Lampiran ini menunjukkan asal setiap angka hasil pengujian. Data, tabel hasil, dan skrip pengolahan disimpan di repositori penelitian dengan alamat berikut.

https://github.com/rafli5131/skripsi-knowlage-destilation

Folder analisis_performa/tabel memuat tabel hasil bernomor T01 sampai T45, folder analisis_performa/lab_server memuat hasil verifikasi jalur evaluasi, folder bukti_kebutuhan memuat bukti pengujian fungsional dan log per *frame* 24 *run*, dan folder scripts memuat skrip pengolah. Log mentah *runtime* dan citra kamera OP3 yang tidak disimpan di repositori dicatat *hash* SHA-256-nya pada T36 dan *manifest* evaluasi, sehingga keasliannya dapat diperiksa bila berkas aslinya dibuka kembali.

Tabel E.1 memetakan setiap tabel dan gambar hasil ke berkas sumber dan cara memperoleh angkanya. Tabel E.2 menjelaskan perhitungan angka turunan yang muncul pada teks. Seluruh nilai *student* pada TEST dihitung dari tiga *seed* dengan simpangan baku sampel (pembagi n − 1). Nilai disajikan empat desimal untuk akurasi dan dua desimal untuk *runtime*, dengan pembulatan biasa. Kecocokan angka diperiksa ulang dengan skrip scripts/cek_angka_naskah.py. Skrip membaca salinan naskah di folder laporan/draf-7-bab, menghitung ulang setiap sel angka dari berkas sumbernya dengan pembulatan yang sama, lalu mencatat hasilnya di dokumentasi/2026-12-01/jejak-angka-naskah. Pada naskah ini, 634 sel angka pada 23 tabel diperiksa dan seluruhnya cocok. Skrip yang sama memastikan bahwa rata-rata latensi, FPS efektif, CPU, dan RSS setiap *run* pada T36 sama dengan hasil hitung ulang dari log per *frame*.

**Tabel E.1** Jejak sumber tabel dan gambar hasil pengujian

| **Tabel atau gambar** | **Berkas di repositori**                                                             | **Cara memperoleh angka**                                                                                                                                                                    |
|-----------------------|--------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tabel 6.1             | bukti\_​kebutuhan/​kasus\_​uji\_​kf\_​knf.csv; bukti\_​kebutuhan/​log/​run\_​live\_​24/​        | Status kasus uji dari pencocokan log dengan kriteria lulus. Jumlah 17.090 *frame* adalah jumlah kolom frames T36, dan 9,69 FPS adalah nilai fps terendah T36.                                |
| Gambar 6.2            | bukti\_​kebutuhan/​KF-03\_​id\_​pelacakan/​bukti\_​id\_​bola\_​per\_​frame.csv                | Pusat kotak bola ber-ID 2 pada 382 *frame* sesi pelacakan; warna menunjukkan urutan *frame*.                                                                                                 |
| Tabel 6.2             | analisis\_​performa/​tabel/​T04\_​ablasi\_​kd\_​val.csv; T28\_​selisih\_​kd\_​hybrid\_​val.csv | Baris *seed* 42. *Precision*, *recall*, dan F1 pada *confidence* 0,25 (kolom val_precision_conf025, val_recall_conf025, dan val_F1_conf025). *Supervised* dari kolom supervised_student T28. |
| Gambar 6.3            | runs/​\<nama run\>/​results.csv (sembilan *run*)                                       | Kolom metrics/mAP50(B) dan metrics/mAP50-95(B); F1 = 2PR/(P + R) per *epoch*. Garis adalah rata-rata tiga *seed*, pita adalah nilai terendah sampai tertinggi.                               |

**Tabel E.1** (lanjutan)

| **Tabel atau gambar**                                                   | **Berkas di repositori**                                                                                                                                                                          | **Cara memperoleh angka**                                                                                                                                                                                                                                                                        |
|-------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tabel 6.3, 6.10, dan D.1; Gambar 6.4, 6.5, dan 6.14 sampai 6.16         | analisis\_​performa/​lab\_​server/​verifikasi\_​jalur\_​test\_​20261113/​ringkasan\_​per\_​kelompok.csv dan ringkasan\_​per\_​model.csv; verifikasi\_​jalur\_​test\_​20261116\_​teacher/​ringkasan\_​per\_​model.csv | Kolom berawalan resmi\_ (*validator path*). *Student* = rata-rata ± simpangan baku sampel tiga *seed*; *teacher* satu *checkpoint*. Nilainya sama dengan T05.                                                                                                                                    |
| Tabel 6.4 dan 6.11; Gambar 6.6 dan 6.17                                 | analisis\_​performa/​tabel/​T30\_​kd\_​hybrid\_​test\_​berpasangan.csv                                                                                                                                   | Kolom delta_hybrid_minus_supervised per *seed* (scope overall); rata-rata ± SD dari baris mean_sd_n3.                                                                                                                                                                                            |
| Tabel 6.5 dan 6.12; Gambar 6.7 sampai 6.9                               | analisis\_​performa/​tabel/​T31\_​kd\_​hybrid\_​test\_​per\_​kelas.csv; T06\_​akurasi\_​per\_​kelas.csv                                                                                                      | KD hibrida dan *supervised* per *seed* dari T31; *teacher* dan KD murni dari T06.                                                                                                                                                                                                                |
| Tabel 6.6 dan 6.13                                                      | Ringkasan verifikasi jalur TEST seperti pada Tabel 6.3                                                                                                                                            | Kolom berawalan resmi\_ dibandingkan dengan kolom berawalan predict\_; F1 ambang *runtime* dari kolom robot_F1. Selisih = nilai *predict path* dikurangi nilai *validator path* yang ditampilkan empat desimal.                                                                                  |
| Tabel 6.7, 6.9, 6.14, dan 6.15; Gambar 6.10, 6.11, 6.13, 6.19, dan 6.20 | analisis\_​performa/​tabel/​T44\_​jalur\_​tunggal\_​op3\_​t38\_​t43.csv; T38\_​akurasi\_​op3\_​empat\_​model\_​260.csv                                                                                         | Set Kamera 1 = dataset t38_primary, Set Kamera 2 = t43_combined. *Validator path* = baris historical_valAP_predictPR, *predict path* = predict_protocol, ambang *runtime* = predict_runtime. F1 = kolom F1_D11, yaitu 2PR/(P + R) dari *precision* dan *recall* rata-rata kelas.                 |
| Tabel 6.8 dan 6.16; Gambar 6.12 dan 6.23                                | analisis\_​performa/​tabel/​T43\_​sensitivitas\_​label\_​52.csv                                                                                                                                         | Baris class macro, kolom mAP50_95 dan F1. Tiga nilai label_set berurutan adalah label penulis, label peninjau kedua, dan konvensi alternatif.                                                                                                                                                    |
| Gambar 6.18                                                             | analisis\_​performa/​tabel/​T11\_​sapuan\_​confidence.csv                                                                                                                                              | *Precision*, *recall*, dan F1 VAL pada setiap ambang *confidence*.                                                                                                                                                                                                                               |
| Gambar 6.21                                                             | dokumentasi/​model/​gabungan/​confusion\_​matrix\_​empat\_​model\_​jumlah.csv                                                                                                                            | Jumlah kotak per sel. Diagonal sama dengan TP T38, dan kolom terlewat ditambah salah kelas sama dengan FN T38.                                                                                                                                                                                   |
| Gambar 6.22                                                             | analisis\_​performa/​tabel/​T43\_​akurasi\_​op3\_​empat\_​model\_​260.csv                                                                                                                                 | Split combined: TP, FN, dan FP setiap kelas.                                                                                                                                                                                                                                                     |
| Tabel 6.17, 6.18, dan C.1; Gambar 6.24 dan 6.25                         | analisis\_​performa/​tabel/​T36\_​runtime\_​live\_​setara\_​per\_​run.csv; bukti\_​kebutuhan/​log/​run\_​live\_​24/​\<run\>/​jendela\_​runtime.csv                                                                | Per *run*: rata-rata, median, dan P95 kolom end_to_end_ms pada *frame* setelah *warm-up*; FPS efektif = (n − 1) dibagi selang capture_stamp_ns *frame* pertama dan terakhir. Tabel ringkas = rata-rata ± simpangan baku sampel tiga *repetition*. Gambar 6.25 merata-ratakan per selang 2 detik. |
| Tabel 6.19; Gambar 6.26                                                 | analisis\_​performa/​tabel/​T45\_​rincian\_​latensi\_​dan\_​cpu\_​op3.csv                                                                                                                                 | Baris stage_model_condition_pooled, kolom mean_ms. Sisa = keseluruhan dikurangi prapemrosesan, inferensi, dan pascapemrosesan.                                                                                                                                                                   |
| Tabel 6.20; Gambar 6.27                                                 | T36; T37; log run\_​live\_​24; dokumentasi/​2026-12-01/​grafik-naskah-v37/​cpu\_​ringkasan\_​16\_​cpu\_​logis.csv                                                                                          | CPU per *run* = rata-rata process_cpu_percent (persen satu CPU logis); kapasitas = nilai tersebut dibagi 16. RSS = rata-rata process_rss_bytes dibagi 2²⁰ (1.048.576).                                                                                                                           |

**Tabel E.1** (lanjutan)

| **Tabel atau gambar**   | **Berkas di repositori**                                          | **Cara memperoleh angka**                                                                                                                                                                                                    |
|-------------------------|-------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tabel 6.21; Gambar 6.28 | analisis\_​performa/​tabel/​T45\_​rincian\_​latensi\_​dan\_​cpu\_​op3.csv | Baris offline_replay: cpu_percent_16_cores, cpu_percent_one_core, dan feed_fps.                                                                                                                                              |
| Tabel 6.22; Gambar 6.29 | analisis\_​performa/​tabel/​T42\_​ablasi\_​teacher\_​yolo11s\_​val.csv   | Kolom teacher_map50_95; student_map50_95 sebagai rata-rata ± SD tiga *seed*.                                                                                                                                                 |
| Gambar 6.2 sampai 6.29  | scripts/​build\_​grafik\_​naskah\_​v38.py                             | Grafik dibuat ulang pada 600 dpi dari berkas di atas; nilai yang juga ada di tabel dicocokkan terlebih dahulu, dan *hash* masukan serta keluaran dicatat pada dokumentasi/2026-12-02/grafik-naskah-v38/manifest_sha256.json. |

**Tabel E.2** Perhitungan angka turunan pada teks

| **Angka**                              | **Letak**                     | **Perhitungan**                                                                                                                                        |
|----------------------------------------|-------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| 95,8%; 92,6%; 85,0%                    | Abstrak; Subbab 6.2.4 dan 7.1 | mAP50-95 *student* dibagi *teacher*: 0,7469/0,7800; 0,7225/0,7800; 0,6630/0,7800                                                                       |
| 31% dan 37%                            | Subbab 4.1, 6.2.4, dan 6.4.4  | Parameter 810.649/2.590.425 dan GFLOPs 2,43/6,50 (T01)                                                                                                 |
| +0,0297                                | Subbab 6.2.3.1                | Rata-rata selisih mAP50-95 VAL KD hibrida dikurangi *supervised* tiga *seed* (T28)                                                                     |
| 72,5%                                  | Subbab 6.3.3.1                | Anotasi gawang dibagi seluruh anotasi TEST: 532/734 (Tabel B.1)                                                                                        |
| 1,49 dan 1,34 kali                     | Subbab 6.4.4                  | Latensi *teacher* dibagi KD hibrida: 96,24/64,70 (diam) dan 95,85/71,47 (berjalan)                                                                     |
| 1,38 dan 1,27 kali                     | Subbab 6.4.4                  | FPS KD hibrida dibagi *teacher*: 13,60/9,88 dan 12,54/9,87                                                                                             |
| 6,77 ms                                | Subbab 6.4.4                  | Latensi KD hibrida berjalan dikurangi diam: 71,47 − 64,70                                                                                              |
| 2,3 sampai 3,2 kali                    | Subbab 6.4.3                  | P95 dibagi median Tabel 6.18, terendah 181,26/77,76 dan tertinggi 160,62/50,46                                                                         |
| 81 sampai 84%; 83,68%                  | Subbab 6.5.3 dan 7.1          | CPU per satu CPU logis dibagi 16, misalnya 1.338,90/16 = 83,68                                                                                         |
| 13 CPU logis; 1.300%                   | Subbab 6.5.3 dan 7.1          | 1.300% dibagi 100% per CPU logis; batas atas 16 × 100% = 1.600%                                                                                        |
| 1,9 sampai 2,1 poin; 30 sampai 33 poin | Subbab 6.5.3                  | CPU *teacher* dikurangi KD hibrida: 1.338,90 − 1.305,97 = 32,93 dan 1.333,54 − 1.303,77 = 29,77 poin satu CPU logis, atau 2,06 dan 1,86 poin kapasitas |
| 12 sampai 16 MiB; 3 sampai 4%          | Subbab 6.5.3 dan 6.5.4        | RSS *teacher* dikurangi KD hibrida: 370,58 − 358,87 = 11,71 dan 372,42 − 356,31 = 16,11, atau 3,2% dan 4,3% RSS *teacher*                              |
| 2 sampai 3%                            | Subbab 6.5.4                  | Selisih CPU dibagi CPU *teacher*: 32,93/1.338,90 = 2,5% dan 29,77/1.333,54 = 2,2%                                                                      |
| 1,5 sampai 2,1 kali                    | Subbab 6.5.3                  | Laju *replay* KD hibrida dibagi *teacher* pada varian yang sama, terendah 24,61/16,30 dan tertinggi 56,10/27,13 (Tabel 6.21)                           |
| sepertiga                              | Abstrak                       | 21 dari 60 *frame* negatif Set Kamera 1 dengan FP (Tabel 6.14)                                                                                         |
