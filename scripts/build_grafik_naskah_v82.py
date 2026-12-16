"""Seluruh grafik Bab 6 naskah v82: sama dengan v70, hanya label model "KD hibrida penuh" menjadi "KD hibrida".

Subbab 1.5 naskah menetapkan bahwa student KD hibrida penuh selanjutnya disebut "KD hibrida". Grafik v70 masih
memakai nama panjang, sehingga v82 menyamakannya dengan teks. Data, cara hitung, warna, garis kisi, dan tata
letak sama persis dengan ``build_grafik_naskah_v70.py``. Tidak ada pelatihan, evaluasi ulang, atau run robot.

Caranya: sumber modul v39, v41, v61, dan v64 dibaca, teks "KD hibrida penuh" diganti "KD hibrida", lalu modul
dijalankan dari memori. Berkas sumber lama tidak diubah.

Keluaran: ``dokumentasi/2026-12-16/grafik-naskah-v82/g6_*.png`` dan ``manifest_sha256.json``.
Jalankan dari akar repo:  python scripts/build_grafik_naskah_v82.py [--timpa]
"""

from __future__ import annotations

import json
import sys
import types
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
GANTI = ("KD hibrida penuh", "KD hibrida")
GANTI_TICK = ("KD hibrida\\npenuh", "KD hibrida")  # label sumbu x dua baris pada grafik latensi, CPU, dan RSS


def muat(nama: str, berkas: str, ubah=None) -> types.ModuleType:
    path = SCRIPTS / berkas
    src = path.read_text(encoding="utf-8").replace(*GANTI).replace(*GANTI_TICK)
    if ubah:
        src = ubah(src)
    mod = types.ModuleType(nama)
    mod.__file__ = str(path)
    sys.modules[nama] = mod
    exec(compile(src, str(path), "exec"), mod.__dict__)
    return mod


g = muat("build_grafik_naskah_v61", "build_grafik_naskah_v61.py")
g64 = muat("build_grafik_naskah_v64", "build_grafik_naskah_v64.py")
muat("g39", "build_grafik_naskah_v39.py")


def _v41(src: str) -> str:
    awal = src.index("_spec = importlib.util.spec_from_file_location(\"g39\"")
    akhir = src.index("_spec.loader.exec_module(g)") + len("_spec.loader.exec_module(g)")
    return src[:awal] + "import sys as _sys\ng = _sys.modules[\"g39\"]" + src[akhir:]


g41 = muat("g41", "build_grafik_naskah_v41.py", _v41)

KISI = {"grid.color": "#a0a0a0", "grid.linewidth": 0.6}
g.plt.rcParams.update(KISI)
g.OUT = ROOT / "dokumentasi/2026-12-16/grafik-naskah-v82"
g.g03 = g64.g03
g41.OUT = g41.g.OUT = g.OUT


def main() -> None:
    g.OUT.mkdir(parents=True, exist_ok=True)
    if any(g.OUT.glob("g6_*.png")) and "--timpa" not in sys.argv:
        raise FileExistsError(f"Folder {g.OUT} sudah berisi grafik; tambahkan --timpa untuk menulis ulang")
    assert next(int(r["value"]) for r in g.baca(g.SRC["T15"]) if r["field"] == "logical_cpu_threads") == g.N_CPU
    g.plt.rcParams.update({**KISI, "axes.edgecolor": "#333333"})
    runs = g.muat_runtime()
    g.g02(); g.g03(); g.akurasi(); g.g18(); g.g21_22(); g.g24(runs); g.g25(runs); g.g26(); g.g27_28(runs)
    g.g28(); g.g29()
    g.plt.rcParams.update({**KISI, "axes.edgecolor": "#888888"})
    baris, runs41 = g41.kumpulkan()
    g41.g31(baris); g41.g32(runs41)
    masukan = (list(g.SRC.values()) + sorted(g.LOG24.glob("*/jendela_runtime.csv"))
               + [g.ROOT / "runs" / r / "results.csv" for v in g.RUNS_VAL.values() for r in v])
    manifest = {"dibuat_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "generator": "scripts/build_grafik_naskah_v82.py", "matplotlib": g.matplotlib.__version__,
                "font": g.FONT, "dpi": g.DPI, "grid": {"color": "#a0a0a0", "linewidth_pt": 0.6},
                "label": {"KD hibrida penuh": "KD hibrida", "KD hibrida\\npenuh": "KD hibrida"},
                "masukan": {str(p.relative_to(g.ROOT)).replace("\\", "/"): g.sha(p) for p in masukan},
                "keluaran": {p.name: g.sha(p) for p in g.KELUARAN + g41.g.KELUARAN}}
    (g.OUT / "manifest_sha256.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
                                                encoding="utf-8")
    print("Selesai:", len(g.KELUARAN) + len(g41.g.KELUARAN), "grafik, font", g.FONT)


if __name__ == "__main__":
    main()
