# Audit data runtime tambahan OP3

Package analisis baca-saja ini memeriksa 108 hash log dan menghitung ulang latensi, FPS efektif, CPU, serta RSS pada 36 jendela ukur yang tercatat. Ia juga memeriksa konfigurasi dan identitas checkpoint dari metadata. Tidak ada akses ke perangkat robot atau perintah gerak.

Dari akar repositori, jalankan:

```bash
PYTHONPATH="$PWD/ros2_packages/op3_additional_performance_audit" python3 -m op3_additional_performance_audit
```

Hasil pemeriksaan hanya dicetak ke terminal. FPS dihitung dari timestamp kamera; CPU adalah persen satu CPU logis dan dibagi 16 untuk persentase kapasitas. Audit ini tidak membuktikan beban proses di luar waktu snapshot dan tidak menggantikan pemeriksaan konteks eksperimen.
