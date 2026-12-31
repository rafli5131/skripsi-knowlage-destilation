# T53 — runtime OP3 per checkpoint setelah penggantian

Nilai adalah rata-rata ± simpangan baku sampel antar tiga ulangan; seluruh run lulus pemeriksaan data; perbandingan bersifat deskriptif.

| Kondisi | Checkpoint | n | Latensi ms | FPS | CPU % satu CPU | RSS MiB |
|---|---|---:|---:|---:|---:|---:|
| Diam | hyb42 | 3 | 69.30 ± 0.74 | 12.20 ± 0.10 | 1283.97 ± 1.19 | 355.04 ± 3.83 |
| Diam | hyb1337 | 3 | 72.32 ± 2.38 | 12.06 ± 0.26 | 1292.75 ± 9.35 | 353.99 ± 2.33 |
| Diam | hyb2025 | 3 | 70.07 ± 4.37 | 12.27 ± 0.40 | 1286.81 ± 3.86 | 357.92 ± 2.46 |
| Diam | sup42 | 3 | 76.59 ± 1.56 | 11.67 ± 0.10 | 1298.45 ± 4.50 | 354.90 ± 0.71 |
| Diam | sup1337 | 3 | 70.47 ± 0.29 | 12.30 ± 0.10 | 1284.85 ± 1.30 | 356.97 ± 1.79 |
| Diam | sup2025 | 3 | 72.39 ± 1.51 | 11.93 ± 0.31 | 1284.29 ± 4.50 | 358.29 ± 7.15 |
| Gait ditopang | hyb42 | 3 | 78.38 ± 1.37 | 11.48 ± 0.25 | 1300.24 ± 3.84 | 353.50 ± 0.89 |
| Gait ditopang | hyb1337 | 3 | 76.53 ± 0.88 | 11.63 ± 0.21 | 1298.91 ± 0.72 | 354.54 ± 2.73 |
| Gait ditopang | hyb2025 | 3 | 78.12 ± 2.05 | 11.58 ± 0.32 | 1303.42 ± 2.46 | 357.29 ± 2.66 |
| Gait ditopang | sup42 | 3 | 76.60 ± 3.72 | 11.88 ± 0.40 | 1304.72 ± 2.26 | 354.88 ± 4.29 |
| Gait ditopang | sup1337 | 3 | 77.23 ± 3.31 | 11.74 ± 0.32 | 1305.04 ± 2.56 | 355.46 ± 3.17 |
| Gait ditopang | sup2025 | 3 | 76.10 ± 1.45 | 11.74 ± 0.17 | 1305.07 ± 6.17 | 353.52 ± 1.66 |
