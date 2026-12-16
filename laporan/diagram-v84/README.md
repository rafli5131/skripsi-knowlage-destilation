# Diagram naskah v84 (hitam putih)

Sembilan diagram naskah digambar ulang hitam putih agar seragam dengan teks isi (font Carlito, setara Calibri) dan lebar 14 cm sesuai area teks.

| Gambar | Berkas |
|---|---|
| 2.3 Susunan umum arsitektur YOLO11 | `g2_3` |
| 2.4 Kerangka umum KD *teacher-student* | `g2_4` |
| 3.1 Diagram alir penelitian | `g3_1` |
| 5.1 Diagram blok sistem deteksi objek pada OP3 | `g5_1` |
| 5.10 Susunan *backbone*, *neck*, dan *head* | `g5_10` |
| 5.11 Diagram blok satu langkah pelatihan KD hibrida | `g5_11` |
| 5.12 Diagram alir pelatihan dan seleksi model | `g5_12` |
| 5.13 Diagram alir *node* deteksi | `g5_13` |
| 5.14 Komunikasi *topic* ROS 2 pada sistem | `g5_14` |

Setiap gambar tersedia sebagai `.png` (600 dpi, dipakai di naskah), `.svg`, dan `.drawio` (dapat disunting di draw.io). `Daftar_tautan_drawio_v84.html` memuat tautan buka-langsung ke draw.io.

Membuat ulang: `python3 v84_gambar.py` (butuh `rsvg-convert` dan font Carlito); hasil ditulis ke `/tmp/v84/`. Satu spesifikasi di `v84_gambar.py` menghasilkan ketiga format melalui `v84_diagram.py`.

Tidak digambar ulang: Gambar 5.9 (tata letak lapangan), Gambar 2.5, foto, skema, dan diagram dari vendor.
