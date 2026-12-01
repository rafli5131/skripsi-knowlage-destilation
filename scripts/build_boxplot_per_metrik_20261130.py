"""Box plot satu metrik per gambar untuk slide RM1 dan RM2 deck progres (30 November 2026).

Hanya membaca tabel yang sudah ada di repo; tidak melatih, mengevaluasi ulang, atau menjalankan robot.
Lima gambar (mAP50, mAP50-95, precision, recall, F1 pada TEST), masing-masing untuk satu slide. Gambar hanya
memuat komponen grafik (sumbu, nama model, kotak, titik, angka rerata); judul, subjudul, dan keterangan cara
membaca ditulis sebagai teks Canva agar dapat disunting. Bingkai slide 1240 x 500 piksel (2728 x 1100 piksel).

Isi kotak adalah nilai per seed (42, 1337, 2025) dari validator path ("resmi"):
``analisis_performa/lab_server/verifikasi_jalur_test_20261113/ringkasan_per_model.csv`` untuk KD Hybrid,
supervised, dan KD murni. Teacher hanya satu model sehingga digambar sebagai satu belah ketupat dari
``analisis_performa/tabel/T05_akurasi_test_keseluruhan.csv``. Rerata tiga seed dicocokkan dengan T05 (dan
``ringkasan_per_kelompok.csv`` untuk KD Hybrid) sebelum digambar.

Kumis = minimum sampai maksimum, garis tebal = median, tepi kotak = kuartil 1 dan 3 hasil interpolasi linear
(dengan tiga nilai, bukan nilai pengamatan). Angka di kanan = rerata tiga seed, sama dengan tabel slide 8.
Sumbu mendatar tidak dimulai dari nol; lebar sumbu sama dalam satu rumusan masalah (0,16 untuk RM1, 0,20 untuk
RM2), sama dengan dot plot sebelumnya.

Keluaran ke ``dokumentasi/2026-11-30/grafik-slide-progres/``: ``boxplot_test_<metrik>_empat_model_id.png`` dan
``manifest_boxplot_per_metrik_sha256.json``. Berkas yang sudah ada tidak ditimpa.

Jalankan dari akar repo:  python scripts/build_boxplot_per_metrik_20261130.py
"""

from __future__ import annotations

import csv
import hashlib
import json
import statistics
from datetime import datetime, timezone
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FuncFormatter, MultipleLocator  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dokumentasi/2026-11-30/grafik-slide-progres"
MANIFEST = "manifest_boxplot_per_metrik_sha256.json"
SRC_SEED = ROOT / "analisis_performa/lab_server/verifikasi_jalur_test_20261113/ringkasan_per_model.csv"
SRC_HYB = ROOT / "analisis_performa/lab_server/verifikasi_jalur_test_20261113/ringkasan_per_kelompok.csv"
SRC_T05 = ROOT / "analisis_performa/tabel/T05_akurasi_test_keseluruhan.csv"

SURFACE, INK, INK2, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3de", "#b8b7b0"
FIGSIZE, DPI = (13.64, 5.5), 200  # 2728 x 1100 piksel, rasio bingkai 1240 x 500
HORIZONTAL = ({"orientation": "horizontal"} if tuple(int(x) for x in matplotlib.__version__.split(".")[:2]) >= (3, 10)
              else {"vert": False})

MODELS = [  # (kunci, label, warna, kelompok di ringkasan_per_model, metode di T05); urutan dari atas
    ("teacher", "Teacher", "#eda100", None, "Teacher"),
    ("hybrid", "KD Hybrid", "#1baf7a", "hybrid_full", None),
    ("supervised", "Supervised", "#2a78d6", "supervised", "Supervised student"),
    ("kd", "KD murni", "#eb6834", "kd", "Pure KD"),
]
FIGURES = [  # (nama berkas, kolom per seed, metrik T05, label sumbu, batas kiri, batas kanan, jarak tik)
    ("boxplot_test_map50_empat_model_id.png", "resmi_mAP50", "test_mAP50", "mAP50", 0.84, 1.00, 0.02),
    ("boxplot_test_map50_95_empat_model_id.png", "resmi_mAP50-95", "test_mAP50_95", "mAP50–95", 0.64, 0.80, 0.02),
    ("boxplot_test_precision_empat_model_id.png", "resmi_precision", "test_precision", "Precision", 0.72, 0.92, 0.02),
    ("boxplot_test_recall_empat_model_id.png", "resmi_recall", "test_recall", "Recall", 0.80, 1.00, 0.02),
    ("boxplot_test_f1_empat_model_id.png", "resmi_F1", "test_F1", "F1", 0.80, 1.00, 0.02),
]


def idnum(value: float, digits: int) -> str:
    text = f"{value:,.{digits}f}"
    return text.replace(",", "_").replace(".", ",").replace("_", ".")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def load(col: str, t05_metric: str) -> dict[str, list[float]]:
    seeds = read(SRC_SEED)
    t05 = {(r["method"], r["metric"]): float(r["mean"]) for r in read(SRC_T05)}
    hyb = next(r for r in read(SRC_HYB) if r["kelompok"] == "KD Hybrid full")
    data: dict[str, list[float]] = {}
    for key, _, _, group, method in MODELS:
        if group is None:
            data[key] = [t05[(method, t05_metric)]]
            continue
        values = [float(r[col]) for r in seeds if r["kelompok"] == group]
        assert len(values) == 3, (key, col, values)
        reference = float(hyb[f"{col}_mean"]) if method is None else t05[(method, t05_metric)]
        assert abs(statistics.mean(values) - reference) < 1e-9, (key, col)
        data[key] = values
    return data


def draw(name: str, col: str, t05_metric: str, label: str, lo: float, hi: float, step: float) -> Path:
    data = load(col, t05_metric)
    fig, ax = plt.subplots(figsize=FIGSIZE)
    fig.patch.set_facecolor(SURFACE)
    ax.set_facecolor(SURFACE)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(AXIS)
    ax.tick_params(colors=INK2, labelsize=16)
    ax.tick_params(axis="y", length=0)
    for idx, (key, _, hue, group, _) in enumerate(MODELS):
        y = len(MODELS) - 1 - idx
        values = data[key]
        ax.axhline(y, color=GRID, linewidth=1.2, zorder=0)
        if group is None:
            ax.scatter(values, [y], s=420, marker="D", color=hue, edgecolor="white", linewidth=2, zorder=3)
        else:
            ax.boxplot([values], positions=[y], **HORIZONTAL, widths=0.5, whis=(0, 100),
                       patch_artist=True, manage_ticks=False, showfliers=False,
                       boxprops=dict(facecolor=hue + "40", edgecolor=hue, linewidth=2.6),
                       medianprops=dict(color=hue, linewidth=4),
                       whiskerprops=dict(color=hue, linewidth=2.6),
                       capprops=dict(color=hue, linewidth=2.6), zorder=2)
            ax.scatter(values, [y - 0.38] * len(values), s=60, color=hue, edgecolor="white", linewidth=1,
                       zorder=3)
        ax.annotate(idnum(statistics.mean(values), 4), (max(values), y), xytext=(18, 0),
                    textcoords="offset points", ha="left", va="center", fontsize=19, weight="bold", color=hue)
    ax.set_xlim(lo, hi)
    ax.set_ylim(-0.65, len(MODELS) - 0.45)
    ax.xaxis.set_major_locator(MultipleLocator(step))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: idnum(v, 2)))
    ax.set_xlabel(label, fontsize=17, color=INK2, labelpad=8)
    ax.set_yticks(range(len(MODELS)), [m[1] for m in reversed(MODELS)], fontsize=19)
    for tick, model in zip(ax.get_yticklabels(), list(reversed(MODELS))):
        tick.set_color(model[2])
        tick.set_fontweight("bold")
    fig.subplots_adjust(left=0.12, right=0.97, top=0.97, bottom=0.15)
    path = OUT / name
    fig.savefig(path, facecolor=SURFACE, dpi=DPI)
    plt.close(fig)
    return path


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    targets = [OUT / f[0] for f in FIGURES] + [OUT / MANIFEST]
    existing = [p for p in targets if p.exists()]
    if existing:
        raise FileExistsError(f"Tidak menimpa berkas yang sudah ada: {existing}")
    family = "Inter" if "Inter" in {f.name for f in fm.fontManager.ttflist} else "DejaVu Sans"
    plt.rcParams["font.family"] = family
    outputs = [draw(*spec) for spec in FIGURES]
    manifest = {
        "dibuat_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "generator": "scripts/build_boxplot_per_metrik_20261130.py",
        "matplotlib": matplotlib.__version__,
        "font": family,
        "masukan": {str(p.relative_to(ROOT)).replace("\\", "/"): sha(p) for p in (SRC_SEED, SRC_HYB, SRC_T05)},
        "keluaran": {p.name: sha(p) for p in outputs},
    }
    (OUT / MANIFEST).write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Selesai:", ", ".join(p.name for p in outputs))


if __name__ == "__main__":
    main()
