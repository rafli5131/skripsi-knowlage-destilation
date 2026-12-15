"""Seluruh grafik Bab 6 naskah v70: sama dengan v61 dan v64, hanya garis kisi yang ditipiskan.

Masukan dosen pada v44 meminta garis kisi lebih tegas, sehingga v60 memakai abu-abu #8f8f8f setebal 0,95 pt.
Pada v70 penulis meminta garis kisi tidak terlalu tebal tetapi tetap jelas. Garis kisi dan garis pembatas
antarkategori kini abu-abu #a0a0a0 setebal 0,6 pt: lebih tipis daripada v60, tetapi tetap lebih gelap daripada
garis kisi v39 (#e3e3e3) yang dinilai terlalu samar. Garis acuan (ambang confidence, batas 8 FPS, garis nol)
tidak diubah sehingga tetap terbedakan dari garis kisi.

Data, cara hitung, dan tata letak sama persis dengan ``build_grafik_naskah_v61.py`` (Gambar 6.3 mengikuti
``build_grafik_naskah_v64.py``; Gambar 6.29 dan 6.30, yaitu g6_31 dan g6_32, mengikuti
``build_grafik_naskah_v41.py``). Tidak ada pelatihan, evaluasi ulang, atau run robot.

Keluaran: ``dokumentasi/2026-12-15/grafik-naskah-v70/g6_*.png`` dan ``manifest_sha256.json``.
Jalankan dari akar repo:  python scripts/build_grafik_naskah_v70.py
"""

from __future__ import annotations

import json
from datetime import datetime, timezone

import importlib.util

import build_grafik_naskah_v61 as g
import build_grafik_naskah_v64 as g64

_spec = importlib.util.spec_from_file_location("g41", g.ROOT / "scripts/build_grafik_naskah_v41.py")
g41 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(g41)

# modul v39 (dimuat oleh v41) menimpa rcParams; warna sumbu dikembalikan ke nilai asal setiap kelompok grafik
KISI = {"grid.color": "#a0a0a0", "grid.linewidth": 0.6}
g.plt.rcParams.update(KISI)
g.OUT = g.ROOT / "dokumentasi/2026-12-15/grafik-naskah-v70"
g.g03 = g64.g03  # Gambar 6.3 versi v64 (legenda di luar grafik)
g41.OUT = g41.g.OUT = g.OUT


def main() -> None:
    g.OUT.mkdir(parents=True, exist_ok=True)
    if any(g.OUT.glob("g6_*.png")):
        raise FileExistsError(f"Folder {g.OUT} sudah berisi grafik")
    assert next(int(r["value"]) for r in g.baca(g.SRC["T15"]) if r["field"] == "logical_cpu_threads") == g.N_CPU
    g.plt.rcParams.update({**KISI, "axes.edgecolor": "#333333"})  # sama dengan v61
    runs = g.muat_runtime()
    g.g02(); g.g03(); g.akurasi(); g.g18(); g.g21_22(); g.g24(runs); g.g25(runs); g.g26(); g.g27_28(runs)
    g.g28(); g.g29()
    g.plt.rcParams.update({**KISI, "axes.edgecolor": "#888888"})  # sama dengan v41
    baris, runs41 = g41.kumpulkan()
    g41.g31(baris); g41.g32(runs41)
    masukan = (list(g.SRC.values()) + sorted(g.LOG24.glob("*/jendela_runtime.csv"))
               + [g.ROOT / "runs" / r / "results.csv" for v in g.RUNS_VAL.values() for r in v])
    manifest = {"dibuat_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "generator": "scripts/build_grafik_naskah_v70.py", "matplotlib": g.matplotlib.__version__,
                "font": g.FONT, "dpi": g.DPI, "grid": {"color": "#a0a0a0", "linewidth_pt": 0.6},
                "masukan": {str(p.relative_to(g.ROOT)).replace("\\", "/"): g.sha(p) for p in masukan},
                "keluaran": {p.name: g.sha(p) for p in g.KELUARAN + g41.g.KELUARAN}}
    (g.OUT / "manifest_sha256.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
                                                encoding="utf-8")
    print("Selesai:", len(g.KELUARAN), "grafik, font", g.FONT)


if __name__ == "__main__":
    main()
