# Protokol audit laporan skripsi

Protokol ini dipakai untuk memeriksa naskah skripsi secara menyeluruh sebelum diserahkan: format, struktur, kata per kata, substansi, lalu tiga sudut pandang pembaca (dosen pembimbing, dosen penguji, dan pembaca awam). Untuk naskah jurnal yang diturunkan dari skripsi, ditambah sudut pandang keempat, yaitu reviewer jurnal (Subbab 3.6). Isinya hanya tata cara. Temuan setiap audit dicatat terpisah pada catatan sunting versi naskah yang bersangkutan.

## 1. Prinsip

1. **Laporkan dulu, perbaiki sesudah dikonfirmasi.** Hasil audit diserahkan sebagai daftar saran. Perubahan baru dikerjakan setelah penulis menyetujui butir mana yang diambil. Bila penulis hanya meminta pemeriksaan atau pendapat, naskah tidak diubah.
2. **Angka hasil tidak diubah.** Audit tidak melatih ulang model dan tidak mengganti data. Bila ada angka yang salah, yang diperbaiki adalah penulisannya, sesuai data sumber.
3. **Tidak melemahkan penelitian.** Keterbatasan disebut jujur, tetapi kelemahan tidak dibesar-besarkan. Setiap klaim ditulis setara dengan bukti yang ada.
4. **Tidak mengarang.** Sitasi, nama penulis, tahun, halaman, dan DOI hanya dari sumber yang benar-benar diperiksa. Bila sumbernya belum ada, saran ditandai `[BUTUH SITASI: ...]`. Bila asal suatu nilai tidak diketahui, penulis ditanya, lalu jawabannya ditulis apa adanya.
5. **Tidak berlebihan.** Saran yang hanya mempercantik tanpa menambah kejelasan atau ketepatan tidak diutamakan.
6. **Setiap perubahan menjadi versi baru.** Versi lama tidak ditimpa dan tidak dihapus.

## 2. Bahan yang disiapkan

- Naskah DOCX versi terbaru dan PDF hasil render Microsoft Word setelah semua *field* diperbarui. Daftar isi, nomor halaman, dan rujukan silang hanya dapat dipercaya pada render Word.
- Catatan sunting versi-versi sebelumnya, agar keputusan lama tidak dibatalkan tanpa sengaja.
- Data sumber angka: tabel analisis, log pengujian, dan konfigurasi pelatihan di repositori ini.
- Panduan Skripsi FILKOM UB beserta templatnya, EYD (Permendiknas 46/2009), dan KBBI.
- Berkas paper yang dirujuk, untuk mencocokkan isi sitasi dan nomor halaman.

## 3. Tahap audit

Audit dikerjakan berurutan dari yang mekanis ke yang substantif, karena perbaikan isi sering menggeser tata letak.

### 3.1 Format dan tata letak (per halaman)

| Yang diperiksa | Kriteria lulus |
|---|---|
| Jumlah halaman | Dicatat setiap versi; perubahan besar harus dapat dijelaskan |
| Kepala dan nomor halaman | Romawi kecil untuk halaman awal, Arab mulai Bab 1; tidak ada kepala yang salah atau ganda |
| Ruang kosong | Di tengah bab tidak ada ruang kosong berarti (sasaran di bawah sekitar 10% tinggi halaman). Di akhir bab boleh tersisa. Ruang yang tidak terhindarkan, misalnya sebelum gambar besar atau persamaan yang tidak boleh terpisah dari keterangannya, dicatat beserta alasannya |
| Tabel dan kode yang bersambung | Bagian lanjutan diawali judul "Tabel x.y (lanjutan)" atau "Kode Program x.y (lanjutan)" di awal halaman baru, dan baris judul kolom diulang. Potongan tidak boleh jatuh di halaman yang sama dengan bagian awalnya |
| Judul tabel dan gambar | Judul tabel di atas tabel, judul gambar di bawah gambar; tidak terpisah dari objeknya |
| Penomoran | Tabel, gambar, persamaan, dan kode bernomor urut per bab tanpa loncatan; daftar tabel, daftar gambar, dan daftar isi sinkron dengan isi |
| Rujukan objek | Setiap tabel, gambar, persamaan, dan kode dirujuk di teks (boleh lewat rentang, misalnya "Gambar 3.2 sampai Gambar 3.4"), sebaiknya sebelum objeknya muncul |
| Font | Satu keluarga font isi, font persamaan, dan font kode yang konsisten; tidak ada font asing yang tersisip dari salinan |
| Ukuran gambar | Teks di dalam gambar masih terbaca pada ukuran cetak; garis kisi grafik tipis; diagram alir bersudut siku dan panahnya jelas |
| Huruf miring | Istilah asing miring, kecuali nama produk, nama diri, dan singkatan; abstrak bahasa Inggris boleh tegak sesuai ketentuan |
| Halaman awal | Abstrak 200 sampai 300 kata, kata kunci ada, Prakata dan pernyataan orisinalitas lengkap |

Alat bantu: ekstraksi teks PDF per halaman untuk mendeteksi ruang kosong dan judul lanjutan, montase gambar halaman untuk pemeriksaan visual, serta daftar font yang tertanam di PDF.

### 3.2 Struktur dan alur

- Sistematika setiap bab mengikuti Panduan FILKOM.
- Rantai rumusan masalah → tujuan → rancangan pengujian → hasil → kesimpulan memakai nomor dan urutan yang sama. Subbab rancangan pengujian di Bab 3 berurutan sesuai rumusan masalah, dan setiap skenario punya tabel rancangan kosong yang kolomnya sama dengan tabel hasil di Bab 6.
- Setiap persamaan dijelaskan perannya dalam penelitian ini, bukan hanya definisinya.
- Setiap hiperparameter dan parameter sistem punya asal yang tertulis: nilai bawaan pustaka, mengikuti tim, hasil uji, atau dasar paper.
- Setiap angka di teks dapat ditelusuri ke tabel, log, atau perhitungan yang disebut.
- Tidak ada pembahasan yang diulang. Hal yang sudah diperkenalkan hanya dielaborasi di bagian berikutnya.
- Dasar teori memuat semua konsep yang dipakai di metode (arsitektur model, metode KD, metrik, kerangka kerja), lengkap dengan gambar bila perlu.

### 3.3 Kata per kata

- **Ejaan dan istilah baku** menurut EYD dan KBBI, misalnya "algoritme", "analisis", tanpa "rancang bangun". Judul pustaka asli dibiarkan.
- **Tanda baca:** tidak ada tanda pisah panjang (em dash) atau tanda pisah pendek (en dash) di dalam kalimat; kalimatnya disusun ulang. Desimal memakai koma di kalimat bahasa Indonesia. Spasi dan satuan konsisten.
- **Pola tulisan generik:** pembuka klise, "Selain itu" beruntun, kata penghubung yang menumpuk (misalnya "sehingga" berulang), kalimat penutup yang hanya mengulang, dan *hedging* di setiap kalimat.
- **Kalimat panjang:** kalimat lebih dari sekitar 45 kata diperiksa satu per satu dan dipecah bila memuat dua gagasan.
- **Konsistensi istilah:** satu istilah untuk satu konsep di seluruh naskah, dan semua singkatan ada di Daftar Istilah.
- **Sitasi** mengikuti gaya Harvard-Anglia pada panduan: format penulis, "et al.", tahun, dan nomor halaman (p. atau pp.) seragam. Setiap entri Daftar Referensi dirujuk di teks dan sebaliknya.
- **Isi naskah** tidak memuat catatan proses kerja internal, misalnya kode tugas repositori atau nilai *hash* berkas.

Alat bantu: skrip pemeriksa bahasa (tanda pisah, kata tidak baku, frasa generik, ritme kalimat, pola sitasi), lalu dibaca ulang manual. Temuan skrip hanya penyaring; positif palsu dicatat dan tidak diubah.

### 3.4 Substansi dan teori

- Klaim sesuai dengan data: kata seperti "setara", "lebih tinggi", atau "tidak berubah" dicocokkan dengan selisih angka dan sebaran *seed* atau *run*.
- Penjelasan sebab yang tidak diuji langsung ditulis sebagai dugaan.
- Rumus di naskah sesuai dengan kode yang benar-benar dijalankan.
- Hasil yang tampak janggal dijelaskan, misalnya model yang lebih kecil unggul pada satu set data.
- Ancaman validitas dan keterbatasan disebut, dan tidak bertentangan dengan klaim di kesimpulan.
- Angka tabel diverifikasi otomatis terhadap data sumber dengan `scripts/cek_angka_naskah.py` pada salinan Markdown naskah. Hasilnya harus 0 tidak cocok.

### 3.5 Audit tiga sudut pandang

Naskah dibaca ulang utuh tiga kali, masing-masing sebagai pembaca yang berbeda. Untuk naskah jurnal, ketiga sudut pandang ini tetap dipakai, ditambah reviewer jurnal pada Subbab 3.6.

**Dosen pembimbing**
- Apakah arahan bimbingan sebelumnya sudah dikerjakan dan tidak terbatalkan oleh revisi baru?
- Apakah naskah mengikuti panduan dan templat fakultas?
- Apakah tata letaknya rapi, tanpa ruang kosong di tengah bab?
- Apakah rantai rumusan masalah sampai kesimpulan utuh, dan judul "Implementasi" didukung bukti sistem berjalan?
- Bagian mana yang berubah sejak versi terakhir yang beliau tinjau dan perlu ditunjukkan?

**Dosen penguji**
- Pertanyaan "mengapa" yang mungkin muncul di sidang: alasan memilih model, metode, hiperparameter, metrik, dan jumlah *seed*.
- Hasil yang berlawanan dengan dugaan umum dan apakah naskah sudah menjelaskannya.
- Validitas: kebocoran data, pemilihan model dengan data uji, ukuran sampel kecil, satu lokasi pengujian.
- Klaim yang lebih kuat daripada datanya.
- Untuk setiap celah, siapkan dua hal: perbaikan di naskah bila perlu, dan jawaban lisan bila cukup dijelaskan di sidang.

**Pembaca awam**
- Apakah abstrak dan kesimpulan dapat dipahami tanpa membaca badan naskah?
- Apakah istilah teknis didefinisikan saat pertama muncul?
- Apakah setiap subbab hasil dibuka dengan kalimat inti sebelum rincian angka?
- Apakah gambar membantu memahami, bukan hanya menghias?
- Apakah manfaat penelitian bagi tim dan robot tersampaikan?

### 3.6 Audit reviewer jurnal (khusus naskah jurnal)

Bagian ini hanya dipakai bila yang diaudit adalah naskah jurnal yang disusun dari skripsi. Naskah dibaca sebagai reviewer yang belum pernah melihat skripsinya dan menilai apakah makalah layak terbit.

**Kesesuaian dengan jurnal tujuan**
- Templat, urutan bagian, gaya sitasi, dan batas jumlah halaman sesuai pedoman penulis jurnal.
- Abstrak bahasa Indonesia dan bahasa Inggris memenuhi batas kata dan isinya sama.
- Gambar dan tabel dibuat ulang untuk format jurnal, dengan nomor dan rujukan yang berdiri sendiri, bukan nomor bab dari skripsi.
- Daftar pustaka memakai DOI bila tersedia; DOI dicocokkan judul dan tahunnya.

**Kebaruan dan posisi terhadap penelitian lain**
- Kontribusi dinyatakan eksplisit di akhir Pendahuluan, dan dibedakan dari penelitian terdahulu yang dirujuk.
- Ada atau tidaknya pembanding metode lain yang sejenis disebut terang. Bila tidak ada, hal itu masuk keterbatasan atau saran.

**Metode dan validitas**
- Prosedur dapat diulang dari makalah saja: data, pembagian data, hiperparameter, perangkat, dan jumlah ulangan.
- Semua prosedur dijelaskan di Metode. Hasil atau prosedur baru tidak boleh pertama kali muncul di Pembahasan.
- Risiko kebocoran data, pemilihan model dengan data uji, ukuran sampel kecil, dan pengujian di satu lokasi dibahas.
- Hasil eksploratif diberi label eksploratif dan tidak dipakai untuk memilih model.

**Hasil dan klaim**
- Klaim di abstrak dan kesimpulan tidak lebih luas daripada hasil, misalnya "menaikkan akurasi" padahal hanya satu metrik yang naik.
- Hasil disusun berurutan sesuai rumusan masalah.
- Setiap angka di makalah cocok dengan versi skripsi yang menjadi sumbernya. Angka yang dihitung ulang, misalnya rasio, disebut asal perhitungannya.
- Keterbatasan dan ancaman validitas ditulis di makalah, tidak hanya di skripsi.

**Etika dan administrasi**
- Pernyataan ketersediaan data dan kode, bila jurnal memintanya.
- Semua penulis sudah menyetujui isi makalah. Bila makalah disusun dari versi skripsi yang belum ditinjau pembimbing, hal ini dicatat sebagai butir yang harus diselesaikan penulis.
- Formulir yang diminta jurnal, misalnya pengalihan hak cipta dan pernyataan etika publikasi, dicatat sebagai pekerjaan di luar naskah.

Pada ringkasan per sudut pandang (Bagian 4 butir 3), reviewer jurnal ditulis sebagai sudut pandang keempat. Pemisahannya: apa yang dapat ditutup lewat tulisan, dan apa yang merupakan sifat data sehingga cukup diakui di keterbatasan.

## 4. Cara menyampaikan saran

1. Saran ditulis sebagai daftar bernomor dan dikelompokkan per kategori: format, struktur, bahasa, substansi.
2. Setiap butir memuat:
   - **Prioritas:** `[W]` wajib (salah atau melanggar panduan), `[S]` sebaiknya (memperkuat naskah atau mengantisipasi pertanyaan), `[O]` opsional (gaya atau kejelasan tambahan).
   - **Lokasi:** bab, subbab, nomor halaman cetak, dan nomor objek bila ada.
   - **Masalah:** apa yang salah atau kurang.
   - **Dasar:** panduan, data, sumber, atau alasan logis.
   - **Usulan:** kalimat pengganti yang konkret, bukan hanya "perbaiki".
   - **Dampak:** perkiraan perubahan jumlah halaman atau tata letak bila signifikan.
3. Setelah daftar, tulis ringkasan per sudut pandang: apa yang sudah kuat, dan pertanyaan yang kemungkinan muncul beserta nomor saran yang menjawabnya.
4. Hal yang membutuhkan keputusan atau keterangan penulis diajukan sebagai pertanyaan dengan pilihan jawaban. Contohnya asal suatu nilai, atau kalimat Prakata.
5. Saran yang menyentuh kalimat penting, misalnya alasan hasil yang janggal atau ucapan di Prakata, diberikan dalam bentuk usulan kalimat untuk disetujui dulu.
6. Laporan akhir menyebut juga yang sudah diperiksa dan dinyatakan baik, supaya pemeriksaan tidak diulang.

## 5. Cara memperbaiki

1. **Ubah lewat skrip pembangun, bukan suntingan manual di Word.** Setiap versi menambah satu modul tambalan yang dijalankan berurutan setelah tambalan sebelumnya, sehingga semua perubahan dapat dilacak dan diulang.
2. **Penggantian teks** memakai frasa yang unik dan diperiksa jumlah kecocokannya. Penggantian dianggap gagal bila frasa tidak ditemukan tepat satu kali.
3. **Nomor objek baru** memakai penanda yang dinomori ulang otomatis, sehingga rujukan silang tidak perlu disunting manual.
4. **Render ulang di Word** setelah setiap pembangunan, perbarui semua *field*, lalu jalankan lagi pemeriksaan mekanis 3.1.
5. **Memperbaiki ruang kosong.** Langkah dicoba berurutan dari yang paling tidak mengubah isi:
   1. atur lebar kolom tabel agar baris lebih pendek;
   2. pecah tabel panjang dengan baris lanjutan, atau tahan tabel pendek tetap utuh;
   3. pindahkan paragraf ke posisi lain yang tetap logis, misalnya paragraf penjelas ditaruh sesudah gambar yang dirujuknya;
   4. ubah skala gambar dalam batas teks gambar masih terbaca;
   5. ringkas kalimat tanpa menghilangkan isi.

   Ukuran huruf, spasi, dan margin isi tidak dikecilkan.
6. **Verifikasi setelah perbaikan:** jumlah halaman, judul lanjutan, kepala halaman, ruang kosong, pemeriksaan bahasa, dan pemeriksaan angka diulang sampai lulus.
7. **Dokumentasi:**
   - Tulis catatan sunting versi baru: perubahan isi, perubahan tata letak, ruang kosong yang tersisa beserta alasannya, dan hasil pemeriksaan.
   - Bangun versi cetak dari sumber yang sama.
   - Perbarui salinan Markdown naskah di `laporan/draf-7-bab/` tanpa data pribadi.

## 6. Kriteria selesai

- [ ] PDF render Word: jumlah halaman tercatat, kepala halaman bersih, semua judul lanjutan berada di awal halaman baru.
- [ ] Tidak ada ruang kosong berarti di tengah bab, atau sisanya tercatat beserta alasannya.
- [ ] Penomoran dan rujukan semua tabel, gambar, persamaan, dan kode lengkap.
- [ ] Tidak ada tanda pisah, kata tidak baku, atau font asing.
- [ ] Semua referensi dirujuk dan semua rujukan ada di Daftar Referensi.
- [ ] Pemeriksaan angka: 0 sel dan 0 angka turunan yang tidak cocok.
- [ ] Setiap saran `[W]` dikerjakan; saran `[S]` dan `[O]` dikerjakan atau dicatat alasan tidak dikerjakan.
- [ ] Catatan sunting, versi cetak, dan salinan Markdown diperbarui.
- [ ] Khusus naskah jurnal: batas halaman dan batas kata abstrak terpenuhi, semua angka cocok dengan skripsi sumber, dan butir di luar naskah (persetujuan penulis, formulir) tercatat.
