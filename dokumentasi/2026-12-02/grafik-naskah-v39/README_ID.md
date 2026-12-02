# Grafik naskah v39 (2 Desember 2026)

Folder ini berisi 29 grafik Bab 6 naskah `Skripsi_KD_OP3_v39` (Gambar 6.2 sampai 6.30; Gambar 6.1 adalah foto *preview*), dibuat oleh [`scripts/build_grafik_naskah_v39.py`](../../../scripts/build_grafik_naskah_v39.py). Aturan desainnya sama dengan [v38](../grafik-naskah-v38/README_ID.md): 600 dpi, sumbu diperbesar, *box plot* untuk tiga *seed*, *dot plot* untuk satu nilai per model, satu grafik per gambar.

## Perubahan dari v38

- Label model ditulis "KD hibrida penuh", sama dengan tabel dan teks naskah (v38 masih "KD hibrida" pada *box plot*).
- Grafik CPU dan RSS dipisah: `g6_27_cpu.png` (Gambar 6.27) dan `g6_28_rss.png` (Gambar 6.28). Akibatnya replay menjadi `g6_29_replay_cpu.png` dan ablasi *teacher* menjadi `g6_30_ablasi_teacher.png`.
- Grafik replay disusun atas-bawah agar hurufnya tetap terbaca setelah disisipkan selebar 14 cm.

Berkas lain bernama dan bersumber sama dengan v38. *Hash* masukan dan keluaran ada di `manifest_sha256.json`.

```
python scripts/build_grafik_naskah_v39.py
```
