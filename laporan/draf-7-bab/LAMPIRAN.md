# LAMPIRAN

> Isi berkas ini disalin dari naskah skripsi **Skripsi_KD_OP3_v79 (16 Desember 2026)**. Sumber kebenaran tetap berkas DOCX dan PDF di `E:\Kuliah\Thesis\Laporan\Skripsi\`. Gambar tidak disertakan; keterangan gambar tetap dicantumkan supaya nomor dan rujukannya dapat dicocokkan dengan PDF.

## LAMPIRAN A KONFIGURASI PELATIHAN

Lampiran ini memuat konfigurasi pelatihan yang sama untuk seluruh varian *student* pada Ultralytics 8.4.130. Nilainya disajikan pada Tabel A.1 sampai Tabel A.3. Parameter lain yang tidak tercantum menggunakan nilai bawaan Ultralytics 8.4.130. Kolom asal nilai pada Tabel A.1 membedakan nilai bawaan Ultralytics 8.4.130 (Ultralytics, n.d.g), nilai yang mengikuti resep pelatihan *teacher* YOLO11n oleh tim ROBOTIIK Divisi Humanoid, dan nilai yang ditetapkan peneliti. Seluruh nilai augmentasi pada Tabel A.2 adalah nilai bawaan. Nilai distilasi pada Tabel A.3 ditetapkan peneliti dengan dasar yang dijelaskan pada Subbab 3.3.4, kecuali bobot dis 6,0 yang merupakan nilai bawaan.

### A.1 Hiperparameter Optimisasi dan *Loss*

**Tabel A.1** Hiperparameter optimisasi dan *loss*

| **Parameter**   | **Nilai**      | **Keterangan**                                             | **Asal nilai**  |
|-----------------|----------------|------------------------------------------------------------|-----------------|
| epochs          | 100            | Jumlah *epoch*                                             | Bawaan          |
| batch           | 16             | Ukuran *batch*                                             | Bawaan          |
| imgsz           | 640            | Ukuran sisi citra masukan dalam piksel                     | Bawaan          |
| optimizer       | AdamW          | *Optimizer*                                                | Resep *teacher* |
| lr0             | 0,001          | Laju belajar awal                                          | Resep *teacher* |
| lrf             | 0,01           | Faktor laju belajar akhir                                  | Bawaan          |
| momentum        | 0,937          | *Momentum*                                                 | Bawaan          |
| weight_decay    | 0,0005         | *Weight decay*                                             | Bawaan          |
| warmup_epochs   | 3              | Jumlah *epoch warmup*                                      | Bawaan          |
| warmup_momentum | 0,8            | *Momentum* awal selama *warmup*                            | Bawaan          |
| warmup_bias_lr  | 0,1            | Laju belajar awal bias selama *warmup*                     | Bawaan          |
| box             | 7,5            | Bobot *loss* kotak dalam $L_{\text{det}}$                  | Bawaan          |
| cls             | 0,5            | Bobot *loss* kelas dalam $L_{\text{det}}$                  | Bawaan          |
| dfl             | 1,5            | Bobot DFL dalam $L_{\text{det}}$                           | Bawaan          |
| amp             | false          | AMP dimatikan                                              | Peneliti        |
| patience        | 30             | Batas *epoch* tanpa perbaikan sebelum pelatihan dihentikan | Peneliti        |
| pretrained      | false          | *Student* diinisialisasi acak                              | Peneliti        |
| deterministic   | true           | Mode deterministik diaktifkan                              | Bawaan          |
| seed            | 42, 1337, 2025 | Satu *run* per *seed*                                      | Peneliti        |
| iou             | 0,7            | Ambang IoU NMS saat validasi                               | Bawaan          |
| max_det         | 300            | Jumlah deteksi maksimum per citra                          | Bawaan          |

### A.2 Augmentasi Data

**Tabel A.2** Augmentasi data

| **Parameter** | **Nilai** | **Keterangan**              |
|---------------|-----------|-----------------------------|
| hsv_h         | 0,015     | Rentang perubahan *hue*     |
| hsv_s         | 0,7       | Rentang perubahan saturasi  |
| hsv_v         | 0,4       | Rentang perubahan kecerahan |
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

Nama sumber diperoleh dengan membuang akhiran .rf.\<kode acak\> dari nama berkas Roboflow. Jumlah ini adalah irisan nama dasar, bukan jumlah citra yang pasti duplikat, dan perbandingan piksel tidak menemukan pasangan citra yang identik.

## LAMPIRAN C HASIL *RUNTIME* SETIAP *RUN*

Lampiran ini memuat hasil setiap *run* pengujian *runtime* pada Subbab 6.4 dan Subbab 6.5. Latensi dihitung dari seluruh *frame* dalam *measurement window* setelah *warm-up*, FPS efektif menurut Persamaan 3.6, dan RSS sebagai rata-rata selama *measurement window*. CPU dinyatakan sebagai persentase kapasitas 16 CPU logis, sedangkan angka di bawahnya dalam kurung adalah nilai yang sama per satu CPU logis (nilai kapasitas dikali 16).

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

Lampiran ini memuat akurasi setiap *checkpoint* pada 592 citra TEST yang diringkas pada Tabel 6.4 dan Tabel 6.9. *Teacher* diwakili satu *checkpoint*. *Precision*, *recall*, dan F1 dihitung pada *confidence* \> 0,25 dan IoU 0,50 melalui *validator path*.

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

## LAMPIRAN E KODE PROGRAM

Lampiran ini memuat dua potongan kode yang tidak disajikan pada Bab 5, yaitu pemanggilan pelatihan *student* dan pencatatan data *runtime* setiap *frame* pada *node* deteksi. Isi kode sama dengan berkas sumber. Indentasi awal blok dihilangkan, dan baris yang melebihi lebar kolom dipotong menjadi beberapa baris dengan satu nomor baris agar muat pada halaman.

### E.1 Pemanggilan Pelatihan KD Hibrida

Kode Program E.1 memanggil pelatihan *student* melalui Ultralytics. Sebelum bagian ini dijalankan, fungsi *loss* KD hibrida penuh pada Kode Program 5.3 dipasang menggantikan *loss* bawaan.

**Kode Program E.1** Pemanggilan pelatihan *student* KD hibrida penuh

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
<td><pre><code>scripts/train_kd.py, fungsi main</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>1</code></pre></td>
<td><pre><code>model = YOLO(str(student), task=&quot;detect&quot;)</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>2</code></pre></td>
<td><pre><code>results = model.train(</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>3</code></pre></td>
<td><pre><code>    model=str(student),</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>4</code></pre></td>
<td><pre><code>    data=str(data_yaml),</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>5</code></pre></td>
<td><pre><code>    distill_model=str(teacher),</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>6</code></pre></td>
<td><pre><code>    dis=train_dis,</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>7</code></pre></td>
<td><pre><code>    epochs=int(training[&quot;epochs&quot;]),</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>8</code></pre></td>
<td><pre><code>    batch=int(training[&quot;batch&quot;]),</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>9</code></pre></td>
<td><pre><code>    workers=int(training[&quot;workers&quot;]),</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>10</code></pre></td>
<td><pre><code>    imgsz=int(training[&quot;imgsz&quot;]),</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>11</code></pre></td>
<td><pre><code>    device=training[&quot;device&quot;],</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>12</code></pre></td>
<td><pre><code>    seed=int(training[&quot;seed&quot;]),</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>13</code></pre></td>
<td><pre><code>    optimizer=str(training[&quot;optimizer&quot;]),</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>14</code></pre></td>
<td><pre><code>    lr0=float(training[&quot;lr0&quot;]),</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>15</code></pre></td>
<td><pre><code>    lrf=float(training[&quot;lrf&quot;]),</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>16</code></pre></td>
<td><pre><code>    warmup_epochs=float(training[&quot;warmup_epochs&quot;]),</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>17</code></pre></td>
<td><pre><code>    weight_decay=float(training[&quot;weight_decay&quot;]),</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>18</code></pre></td>
<td><pre><code>    close_mosaic=int(training[&quot;close_mosaic&quot;]),</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>19</code></pre></td>
<td><pre><code>    amp=bool(training[&quot;amp&quot;]),</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>20</code></pre></td>
<td><pre><code>    patience=int(training[&quot;patience&quot;]),</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>21</code></pre></td>
<td><pre><code>    pretrained=False,</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>22</code></pre></td>
<td><pre><code>    val=True,</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>23</code></pre></td>
<td><pre><code>    plots=False,</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>24</code></pre></td>
<td><pre><code>    save=True,</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>25</code></pre></td>
<td><pre><code>    project=str(run_dir.parent),</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>26</code></pre></td>
<td><pre><code>    name=run_dir.name,</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>27</code></pre></td>
<td><pre><code>    exist_ok=(data_yaml != source_data_yaml),</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>28</code></pre></td>
<td><pre><code>    compile=False,</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>29</code></pre></td>
<td><pre><code>)</code></pre></td>
</tr>
</tbody>
</table>

Baris 1 membentuk *student* dari berkas YAML skala t dengan bobot acak. Baris 5 dan 6 menetapkan *teacher* YOLO11n yang dibekukan serta bobot *loss* fitur. Baris 7 sampai 20 mengambil hiperparameter dari berkas konfigurasi pada Kode Program 5.2 dan Lampiran A. Baris 21 memastikan *student* tidak memakai bobot hasil pelatihan sebelumnya, sedangkan baris 22 menjalankan evaluasi pada VAL setiap *epoch* sebagai dasar pemilihan *checkpoint* terbaik.

### E.2 Pencatatan Data *Runtime* per *Frame*

Kode Program E.2 adalah lanjutan Kode Program 5.5 pada *callback* *node* deteksi. Bagian ini mengirim hasil deteksi, menampilkan *preview*, lalu mencatat satu baris data untuk setiap *frame* yang menjadi dasar pengujian pada Subbab 6.4 dan Subbab 6.5.

**Kode Program E.2** Pencatatan data *runtime* per *frame* pada *node* deteksi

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
<td><pre><code>self.publisher.publish(detections)</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>2</code></pre></td>
<td><pre><code>if self.debug_publisher is not None:</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>3</code></pre></td>
<td><pre><code>    annotated = result.plot()</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>4</code></pre></td>
<td><pre><code>    image_message = self.bridge.cv2_to_imgmsg(annotated,
        encoding=&quot;bgr8&quot;)</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>5</code></pre></td>
<td><pre><code>    image_message.header = message.header</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>6</code></pre></td>
<td><pre><code>    self.debug_publisher.publish(image_message)</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>7</code></pre></td>
<td><pre><code></code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>8</code></pre></td>
<td><pre><code>self.frame_count += 1</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>9</code></pre></td>
<td><pre><code>self.capture_timestamps_ns.append(stamp_ns)</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>10</code></pre></td>
<td><pre><code>effective_fps = effective_fps_after_warmup(
    self.capture_timestamps_ns, self.warmup_frames)</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>11</code></pre></td>
<td><pre><code>if self.detection_csv_stream is not None:</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>12</code></pre></td>
<td><pre><code>    self.detection_csv_stream.flush()</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>13</code></pre></td>
<td><pre><code>elapsed_ms = (time.perf_counter() - started) * 1000.0</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>14</code></pre></td>
<td><pre><code>uptime = max(time.monotonic() - self.started, 1e-9)</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>15</code></pre></td>
<td><pre><code>self.write_row({</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>16</code></pre></td>
<td><pre><code>    &quot;run_id&quot;: self.run_id, &quot;condition&quot;: self.condition,
        &quot;frame_index&quot;: self.frame_count,</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>17</code></pre></td>
<td><pre><code>    &quot;capture_stamp_ns&quot;: stamp_ns, &quot;receive_time_utc&quot;: now_utc,
        &quot;width&quot;: width, &quot;height&quot;: height,</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>18</code></pre></td>
<td><pre><code>    &quot;preprocess_ms&quot;: speed.get(&quot;preprocess&quot;, 0.0),
        &quot;inference_ms&quot;: speed.get(&quot;inference&quot;, 0.0),</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>19</code></pre></td>
<td><pre><code>    &quot;postprocess_ms&quot;: speed.get(&quot;postprocess&quot;, 0.0),
        &quot;end_to_end_ms&quot;: elapsed_ms,</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>20</code></pre></td>
<td><pre><code>    &quot;fps_running&quot;: self.frame_count / uptime,
        &quot;process_cpu_percent&quot;: self.process.cpu_percent(
        interval=None),</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>21</code></pre></td>
<td><pre><code>    &quot;process_rss_bytes&quot;: self.process.memory_info().rss,</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>22</code></pre></td>
<td><pre><code>    &quot;detection_count&quot;: len(detections.detections),
        &quot;tracked_count&quot;: tracked_count,</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>23</code></pre></td>
<td><pre><code>    &quot;n_ball&quot;: class_counts[&quot;ball&quot;],
        &quot;n_gawang&quot;: class_counts[&quot;gawang&quot;],</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>24</code></pre></td>
<td><pre><code>    &quot;n_robot&quot;: class_counts[&quot;robot&quot;], &quot;error&quot;: &quot;&quot;,
        &quot;is_warmup&quot;: is_warmup,</code></pre></td>
</tr>
<tr class="even">
<td><pre><code>25</code></pre></td>
<td><pre><code>    &quot;effective_fps_after_warmup&quot;: effective_fps,</code></pre></td>
</tr>
<tr class="odd">
<td><pre><code>26</code></pre></td>
<td><pre><code>})</code></pre></td>
</tr>
</tbody>
</table>

Baris 1 mengirim hasil deteksi ke *topic* /vision/detections, dan baris 2 sampai 6 mengirim citra beranotasi untuk *preview* bila fitur tersebut aktif. Baris 10 menghitung FPS efektif dari *timestamp* kamera sesudah masa *warm-up* (Persamaan 3.6). Baris 13 menghitung latensi, yaitu waktu sejak *callback* mulai memproses *frame* sampai hasil deteksi dan *preview* selesai dikirim. Baris 18 dan 19 mencatat waktu tiap tahap, baris 20 mencatat penggunaan CPU proses, dan baris 21 mencatat RSS. Baris 24 menandai *frame* *warm-up* agar tidak ikut dihitung pada analisis.

## LAMPIRAN F PERBANDINGAN JALUR EVALUASI DAN KEPEKAAN LABEL

Lampiran ini memuat rincian pemeriksaan pada Subbab 6.2, yaitu pengaruh jalur evaluasi terhadap mAP dan kepekaan mAP50-95 terhadap pelabelan.

### F.1 Jalur Evaluasi pada TEST

Evaluator TEST menghitung mAP melalui *validator path* Ultralytics, yang memakai tensor 672 × 672 piksel akibat penyusunan *batch* persegi panjang dengan *padding* 0,5 dan NMS *multi-label*. *Node* di robot memakai *predict path* dengan tensor 640 × 640 piksel untuk citra TEST dan NMS tanpa *multi-label*. Untuk memastikan angka TEST tidak bergantung pada perbedaan tersebut, sepuluh *checkpoint* dievaluasi ulang melalui *predict path* pada CPU. Hasilnya disajikan pada Tabel F.1. Selisih rata-rata kelompok paling besar 0,0035, dan urutan mAP50-95 keempat model tidak berubah.

**Tabel F.1** mAP50-95 pada TEST menurut jalur evaluasi

| **Kelompok**      | ***Validator path*** | ***Predict path*** | **Selisih** |
|-------------------|----------------------|--------------------|-------------|
| *Teacher* YOLO11n | 0,7800               | 0,7791             | -0,0009     |
| KD hibrida penuh  | 0,7469               | 0,7434             | -0,0035     |
| *Supervised*      | 0,7225               | 0,7248             | +0,0023     |
| KD murni          | 0,6630               | 0,6647             | +0,0017     |

### F.2 Jalur Evaluasi pada Citra Kamera OP3

Evaluasi ulang citra kamera OP3 melalui *predict path* didahului uji identitas 48 pemeriksaan, yaitu AP *validator path* dan hitungan per kelas *predict path* mereproduksi hasil sebelumnya. Pemisahan faktor pada *teacher* Set Kamera 2 menunjukkan bahwa bentuk *letterbox* jauh lebih berpengaruh daripada NMS *multi-label*. AP50 gawang *teacher* adalah 0,1112 pada bentuk 480 × 640 piksel dan 0,9946 pada bentuk 512 × 672 piksel, sedangkan NMS *multi-label* tidak mengubah angka tersebut. *Confidence sweep* pada *predict path* juga menunjukkan bahwa gawang yang dapat dicocokkan pada *confidence floor* 0,001 hanya 68 dari 200 untuk *teacher*, dibandingkan dengan 200 untuk KD hibrida, 200 untuk *supervised*, dan 191 untuk KD murni. Pada sebagian besar gawang parsial, *teacher* sama sekali tidak menghasilkan kotak di *predict path*. Pada tiga *student* di Set Kamera 1, pemisahan faktor *validator path* tidak mereproduksi AP *validator path* dalam batas toleransi, sehingga faktor pada bagian itu tidak ditafsirkan.

### F.3 Kepekaan terhadap Label

Kepekaan mAP50-95 terhadap pelabelan pada 52 *frame* sampel Set Kamera 2 disajikan pada Tabel F.2 dan Gambar F.1. Seperti grafik akurasi pada Bab 6, sumbu mendatar Gambar F.1 tidak dimulai dari nol. Peninjau kedua menghasilkan 40 dari 40 pasangan kotak pada IoU ≥ 0,5 untuk setiap kelas, dengan IoU rata-rata 0,6811 untuk bola, 0,6389 untuk gawang, dan 0,8882 untuk robot. Meskipun semua kotak berpasangan, mAP50-95 seluruh model turun sekitar 0,27 sampai 0,38 pada label peninjau kedua, dan urutan model berubah: *supervised* menjadi tertinggi, sedangkan KD hibrida turun ke urutan ketiga. Pada konvensi alternatif, yaitu seluruh rangka gawang dan seluruh tubuh robot, mAP50-95 seluruh model berada pada 0,26 sampai 0,31.

**Tabel F.2** Kepekaan mAP50-95 terhadap label pada 52 *frame* sampel Set Kamera 2

| **Model**         | **Label penulis** | **Label peninjau kedua** | **Konvensi alternatif** |
|-------------------|-------------------|--------------------------|-------------------------|
| *Teacher* YOLO11n | 0,7409            | 0,4625                   | 0,2900                  |
| KD hibrida        | 0,8134            | 0,4328                   | 0,2649                  |
| *Supervised*      | 0,7888            | 0,5230                   | 0,3094                  |
| KD murni          | 0,7056            | 0,3995                   | 0,2913                  |

**Gambar F.1** mAP50-95 pada tiga set label Set Kamera 2

## LAMPIRAN G PENGUJIAN TAMBAHAN

Lampiran ini memuat pengujian tambahan yang tidak menjawab rumusan masalah secara langsung, tetapi memeriksa dua hal yang dapat mengubah pilihan model KD.

### G.1 Tujuan Pengujian

Pengujian tambahan bertujuan memeriksa dua hal yang dapat mengubah pilihan model KD, yaitu ukuran *teacher* dan bentuk fungsi objektif KD hibrida. Pengujian ini tidak mengganti model utama yang diuji pada robot.

### G.2 Prosedur Pengujian

Langkah pengujian adalah sebagai berikut.

1.  Melatih ulang *teacher* YOLO11n dan YOLO11s dengan pengaturan yang sama, lalu melatih *student* KD hibrida penuh dari masing-masing *teacher* dengan tiga *seed*.

2.  Menguji delapan konfigurasi perbaikan fungsi objektif KD hibrida dengan *seed* 42, lalu mengulang konfigurasi terbaik dengan tiga *seed*.

3.  Membandingkan seluruh hasil pada VAL dengan aturan seleksi yang ditetapkan sebelum pelatihan. Konfigurasi hanya menggantikan KD hibrida penuh bila, pada rata-rata tiga *seed*, mAP50-95 tidak turun lebih dari 0,002, F1 pada *confidence* 0,25 naik minimal 0,005 atau mAP50-95 naik minimal 0,004, kenaikan itu terjadi pada minimal dua *seed*, dan mAP50-95-nya lebih tinggi daripada *supervised* pada setiap *seed*.

### G.3 Hasil Pengujian

Hasil ablasi ukuran *teacher* disajikan pada Tabel G.1, dan nilai setiap *seed* disajikan pada Gambar G.1. Garis titik-titik pada gambar tersebut adalah rata-rata tiga *seed* untuk setiap ukuran *teacher*, dan sumbu tegaknya tidak dimulai dari nol. *Teacher* YOLO11s lebih akurat daripada YOLO11n, tetapi *student* yang dilatih dari YOLO11s tidak lebih baik. Pada ketiga *seed*, *student* dari YOLO11s lebih rendah 0,0002 sampai 0,0014 daripada *student* dari YOLO11n dengan *seed* yang sama.

**Tabel G.1** Ablasi ukuran *teacher* pada VAL

| ***Teacher***           | **mAP50-95 *teacher*** | **mAP50-95 *student* (rata-rata ± SD)** |
|-------------------------|------------------------|-----------------------------------------|
| YOLO11n (dilatih ulang) | 0,7760                 | 0,7482 ± 0,0003                         |
| YOLO11s (dilatih ulang) | 0,7843                 | 0,7473 ± 0,0003                         |

Pada perbaikan fungsi objektif, konfigurasi terbaik adalah divergensi KL pada distribusi DFL tanpa pembobotan *anchor*. Dengan tiga *seed*, konfigurasi ini memberi mAP50-95 VAL 0,7475 ± 0,0013 dibandingkan dengan 0,7505 ± 0,0018 pada KD hibrida penuh, dengan F1 0,9251 berbanding 0,9205. Pada penyaringan yang sama dengan *seed* 42, temperatur kelas 1 dan 4 serta bobot distilasi kotak dan kelas 0,5 dan 2,0 diuji terhadap konfigurasi terbaik saat itu, yang memakai temperatur kelas 2 dan bobot 1. Keempatnya memberi mAP50-95 VAL 0,0010 sampai 0,0031 lebih rendah. Karena hanya memakai satu *seed* dan selisihnya sebanding dengan simpangan baku antar-*seed* KD hibrida penuh (0,0018), hasil ini menunjukkan bahwa nilai di sekitar pengaturan yang dipakai tidak memberi hasil lebih baik, bukan bahwa pengaturan tersebut optimal.

**Gambar G.1** mAP50-95 VAL *student* KD hibrida penuh per *seed* menurut ukuran *teacher*

### G.4 Analisis Hasil Pengujian

Selisih *student* dari kedua *teacher* jauh lebih kecil daripada selisih KD hibrida dan *supervised* pada VAL (0,0297), sehingga kedua *teacher* dapat dianggap memberi hasil yang setara. Dengan *teacher* YOLO11n yang dilatih ulang, mAP50-95 VAL *student* tetap lebih tinggi daripada *supervised* pada ketiga *seed*, yaitu +0,0225 sampai +0,0299, sehingga keunggulan KD hibrida tidak bergantung pada riwayat pelatihan *teacher* utama. *Teacher* yang lebih akurat tidak otomatis menghasilkan *student* yang lebih akurat, sejalan dengan temuan bahwa *teacher* yang lebih besar tidak selalu menjadi *teacher* yang lebih baik (Cho dan Hariharan, 2019). Perbaikan fungsi objektif menaikkan F1 sebesar 0,0046 tetapi menurunkan mAP50-95 sebesar 0,0030, melebihi batas penurunan 0,002 pada aturan seleksi (Subbab G.2), sehingga konfigurasi ini tidak dipilih. Karena itu, KD hibrida penuh dengan *teacher* YOLO11n tetap menjadi model KD utama.
