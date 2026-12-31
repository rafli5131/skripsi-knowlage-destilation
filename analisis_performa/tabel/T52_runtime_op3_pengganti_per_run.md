# T52 — runtime OP3 per run setelah penggantian

Jendela idle `t_w + 5` hingga `t_w + 65`; gait saat ditopang. Seluruh 36 run lulus pemeriksaan data; status merujuk pada audit log dan tidak menyatakan signifikansi statistik.

| Kondisi | Checkpoint | Ulangan | Latensi (ms) | P95 (ms) | FPS | CPU % satu CPU | RSS MiB | Status |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Diam | hyb42 | 1 | 69.25 | 160.59 | 12.31 | 1283.57 | 358.39 | lulus_pemeriksaan_data |
| Diam | hyb42 | 2 | 68.58 | 159.57 | 12.19 | 1283.04 | 350.87 | lulus_pemeriksaan_data |
| Diam | hyb42 | 3 | 70.07 | 160.71 | 12.11 | 1285.32 | 355.87 | lulus_pemeriksaan_data |
| Diam | hyb1337 | 1 | 73.80 | 162.79 | 11.79 | 1287.31 | 352.45 | lulus_pemeriksaan_data |
| Diam | hyb1337 | 2 | 69.57 | 161.52 | 12.32 | 1287.39 | 356.66 | lulus_pemeriksaan_data |
| Diam | hyb1337 | 3 | 73.58 | 163.09 | 12.06 | 1303.54 | 352.85 | lulus_pemeriksaan_data |
| Diam | hyb2025 | 1 | 65.29 | 158.94 | 12.68 | 1283.68 | 355.38 | lulus_pemeriksaan_data |
| Diam | hyb2025 | 2 | 73.86 | 161.34 | 11.88 | 1291.12 | 358.08 | lulus_pemeriksaan_data |
| Diam | hyb2025 | 3 | 71.08 | 160.55 | 12.26 | 1285.62 | 360.30 | lulus_pemeriksaan_data |
| Diam | sup42 | 1 | 78.20 | 161.79 | 11.56 | 1303.62 | 354.87 | lulus_pemeriksaan_data |
| Diam | sup42 | 2 | 76.47 | 161.95 | 11.73 | 1296.34 | 355.62 | lulus_pemeriksaan_data |
| Diam | sup42 | 3 | 75.10 | 160.95 | 11.73 | 1295.40 | 354.21 | lulus_pemeriksaan_data |
| Diam | sup1337 | 1 | 70.70 | 160.76 | 12.40 | 1283.84 | 358.72 | lulus_pemeriksaan_data |
| Diam | sup1337 | 2 | 70.14 | 160.97 | 12.29 | 1284.39 | 357.05 | lulus_pemeriksaan_data |
| Diam | sup1337 | 3 | 70.56 | 161.24 | 12.21 | 1286.32 | 355.14 | lulus_pemeriksaan_data |
| Diam | sup2025 | 1 | 73.12 | 161.47 | 11.71 | 1281.83 | 354.99 | lulus_pemeriksaan_data |
| Diam | sup2025 | 2 | 70.66 | 161.19 | 12.29 | 1289.49 | 353.38 | lulus_pemeriksaan_data |
| Diam | sup2025 | 3 | 73.40 | 160.51 | 11.80 | 1281.55 | 366.50 | lulus_pemeriksaan_data |
| Gait ditopang | hyb42 | 1 | 79.59 | 163.26 | 11.22 | 1304.56 | 352.56 | lulus_pemeriksaan_data |
| Gait ditopang | hyb42 | 2 | 78.66 | 163.09 | 11.53 | 1297.19 | 353.62 | lulus_pemeriksaan_data |
| Gait ditopang | hyb42 | 3 | 76.90 | 161.73 | 11.71 | 1298.98 | 354.32 | lulus_pemeriksaan_data |
| Gait ditopang | hyb1337 | 1 | 75.83 | 161.59 | 11.80 | 1298.11 | 357.69 | lulus_pemeriksaan_data |
| Gait ditopang | hyb1337 | 2 | 76.24 | 162.74 | 11.69 | 1299.51 | 352.79 | lulus_pemeriksaan_data |
| Gait ditopang | hyb1337 | 3 | 77.53 | 162.10 | 11.39 | 1299.10 | 353.14 | lulus_pemeriksaan_data |
| Gait ditopang | hyb2025 | 1 | 75.80 | 161.08 | 11.95 | 1306.22 | 358.32 | lulus_pemeriksaan_data |
| Gait ditopang | hyb2025 | 2 | 78.88 | 161.90 | 11.41 | 1302.45 | 359.28 | lulus_pemeriksaan_data |
| Gait ditopang | hyb2025 | 3 | 79.68 | 162.39 | 11.38 | 1301.60 | 354.27 | lulus_pemeriksaan_data |
| Gait ditopang | sup42 | 1 | 74.78 | 161.43 | 12.12 | 1302.11 | 359.82 | lulus_pemeriksaan_data |
| Gait ditopang | sup42 | 2 | 80.88 | 162.43 | 11.41 | 1306.18 | 352.48 | lulus_pemeriksaan_data |
| Gait ditopang | sup42 | 3 | 74.14 | 161.63 | 12.10 | 1305.87 | 352.32 | lulus_pemeriksaan_data |
| Gait ditopang | sup1337 | 1 | 73.99 | 161.15 | 12.06 | 1303.47 | 357.27 | lulus_pemeriksaan_data |
| Gait ditopang | sup1337 | 2 | 80.61 | 162.69 | 11.42 | 1307.99 | 351.80 | lulus_pemeriksaan_data |
| Gait ditopang | sup1337 | 3 | 77.10 | 161.15 | 11.73 | 1303.66 | 357.31 | lulus_pemeriksaan_data |
| Gait ditopang | sup2025 | 1 | 75.42 | 161.68 | 11.57 | 1298.44 | 352.40 | lulus_pemeriksaan_data |
| Gait ditopang | sup2025 | 2 | 77.77 | 162.22 | 11.74 | 1310.65 | 352.73 | lulus_pemeriksaan_data |
| Gait ditopang | sup2025 | 3 | 75.11 | 162.00 | 11.91 | 1306.13 | 355.42 | lulus_pemeriksaan_data |
