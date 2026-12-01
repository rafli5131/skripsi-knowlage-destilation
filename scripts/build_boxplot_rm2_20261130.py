"""Box plot precision, recall, dan F1 empat model pada TEST untuk slide RM2 deck progres (30 November 2026).

Hanya membaca tabel yang sudah ada di repo; tidak melatih, mengevaluasi ulang, atau menjalankan robot.
Pengganti dot plot slide 18. Gambar dirancang untuk bingkai slide 1240 x 565 piksel (2728 x 1243 piksel)
tanpa judul dan tanpa baris sumber, karena keduanya ditulis di slide.

Isi kotak adalah nilai per seed (42, 1337, 2025) dari validator path ("resmi"):
``analisis_performa/lab_server/verifikasi_jalur_test_20261113/ringkasan_per_model.csv`` untuk KD Hybrid,
supervised, dan KD murni. Teacher hanya satu model sehingga digambar sebagai satu titik belah ketupat dari
``analisis_performa/tabel/T05_akurasi_test_keseluruhan.csv``. Rerata tiga seed dicocokkan dengan T05 (dan
ringkasan_per_kelompok.csv untuk KD Hybrid) sebelum digambar.

Dengan tiga nilai, kumis = minimum sampai maksimum, garis tebal di dalam kotak = median, dan tepi kotak =
kuartil 1 dan 3 hasil interpolasi linear (bukan nilai pengamatan). Ketiga nilai seed digambar sebagai titik.

Keluaran: ``dokumentasi/2026-11-30/grafik-slide-progres/boxplot_precision_recall_f1_test_empat_model_id.png``
dan ``manifest_boxplot_rm2_sha256.json``. Berkas yang sudah ada tidak ditimpa.

Jalankan dari akar repo:  python scripts/build_boxplot_rm2_20261130.py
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
NAME = "boxplot_precision_recall_f1_test_empat_model_id.png"
MANIFEST = "manifest_boxplot_rm2_sha256.json"
SRC_SEED = ROOT / "analisis_performa/lab_server/verifikasi_jalur_test_20261113/ringkasan_per_model.csv"
SRC_HYB = ROOT / "analisis_performa/lab_server/verifikasi_jalur_test_20261113/ringkasan_per_kelompok.csv"
SRC_T05 = ROOT / "analisis_performa/tabel/T05_akurasi_test_keseluruhan.csv"

SURFACE, INK, INK2, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3de", "#b8b7b0"
FIGSIZE, DPI = (13.64, 6.215), 200
# matplotlib >= 3.10 memakai orientation; versi lebih lama memakai vert.
HORIZONTAL = ({"orientation": "horizontal"} if tuple(int(x) for x in matplotlib.__version__.split(".")[:2]) >= (3, 10)
              else {"vert": False})

MODELS = [  # (kunci, label, warna, kelompok di ringkasan_per_model, metode di T05); urutan dari atas
    ("teacher", "Teacher", "#eda100", None, "Teacher"),
    ("hybrid", "KD Hybrid", "#1baf7a", "hybrid_full", None),
    ("supervised", "Supervised", "#2a78d6", "supervised", "Supervised student"),
    ("kd", "KD murni", "#eb6834", "kd", "Pure KD"),
]
PANELS = [  # (kolom per seed, metrik T05, kolom ringkasan KD Hybrid, judul, batas kiri, batas kanan)
    ("resmi_precision", "test_precision", "resmi_precision", "Precision", 0.72, 0.92),
    ("resmi_recall", "test_recall", "resmi_recall", "Recall", 0.80, 1.00),
    ("resmi_F1", "test_F1", "resmi_F1", "F1", 0.80, 1.00),
]


def idnum(value: float, digits: int) -> str:
    text = f"{value:,.{digits}f}"
    return text.replace(",", "_").replace(".", ",").replace("_", ".")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def load():
    seeds = read(SRC_SEED)
    t05 = {(r["method"], r["metric"]): float(r["mean"]) for r in read(SRC_T05)}
    hyb = next(r for r in read(SRC_HYB) if r["kelompok"] == "KD Hybrid full")
    data: dict[str, dict[str, list[float]]] = {}
    for key, _, _, group, method in MODELS:
        data[key] = {}
        for col, t05_metric, hyb_col, *_ in PANELS:
            if group is None:
                data[key][col] = [t05[(method, t05_metric)]]
                continue
            values = [float(r[col]) for r in seeds if r["kelompok"] == group]
            assert len(values) == 3, (key, col, values)
            reference = float(hyb[f"{hyb_col}_mean"]) if method is None else t05[(method, t05_metric)]
            assert abs(statistics.mean(values) - reference) < 1e-9, (key, col)
            data[key][col] = values
    return data


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    target = OUT / NAME
    if target.exists() or (OUT / MANIFEST).exists():
        raise FileExistsError(f"Tidak menimpa berkas yang sudah ada di {OUT}")
    family = "Inter" if "Inter" in {f.name for f in fm.fontManager.ttflist} else "DejaVu Sans"
    plt.rcParams["font.family"] = family
    data = load()

    spans = {round(hi - lo, 6) for *_, lo, hi in PANELS}
    assert len(spans) == 1, "rentang sumbu semua panel harus sama"
    fig, axes = plt.subplots(1, len(PANELS), figsize=FIGSIZE, sharey=True)
    fig.patch.set_facecolor(SURFACE)
    for ax, (col, _, _, title, lo, hi) in zip(axes, PANELS):
        ax.set_facecolor(SURFACE)
        ax.grid(axis="x", color=GRID, linewidth=0.8)
        ax.set_axisbelow(True)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.spines["bottom"].set_color(AXIS)
        ax.tick_params(colors=INK2, labelsize=14)
        ax.tick_params(axis="y", length=0)
        for idx, (key, _, hue, group, _) in enumerate(MODELS):
            y = len(MODELS) - 1 - idx
            values = data[key][col]
            mean = statistics.mean(values)
            ax.axhline(y, color=GRID, linewidth=1.2, zorder=0)
            if group is None:
                ax.scatter(mean, y, s=300, marker="D", color=hue, edgecolor="white", linewidth=2, zorder=3)
            else:
                ax.boxplot([values], positions=[y], **HORIZONTAL, widths=0.5, whis=(0, 100),
                           patch_artist=True, manage_ticks=False, showfliers=False,
                           boxprops=dict(facecolor=hue + "40", edgecolor=hue, linewidth=2.2),
                           medianprops=dict(color=hue, linewidth=3.2),
                           whiskerprops=dict(color=hue, linewidth=2.2),
                           capprops=dict(color=hue, linewidth=2.2), zorder=2)
                ax.scatter(values, [y - 0.36] * len(values), s=34, color=hue, edgecolor="white",
                           linewidth=0.8, zorder=3)
            ax.annotate(idnum(mean, 4), (max(values), y), xytext=(14, 0), textcoords="offset points",
                        ha="left", va="center", fontsize=15, weight="bold", color=hue)
        ax.set_xlim(lo, hi)
        ax.set_ylim(-0.6, len(MODELS) - 0.4)
        ax.xaxis.set_major_locator(MultipleLocator(0.04))
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: idnum(v, 2)))
        ax.set_title(title, fontsize=18, color=INK, weight="bold", loc="left", pad=12)
    axes[0].set_yticks(range(len(MODELS)), [m[1] for m in reversed(MODELS)], fontsize=16)
    for tick, model in zip(axes[0].get_yticklabels(), list(reversed(MODELS))):
        tick.set_color(model[2])
        tick.set_fontweight("bold")
    span = idnum(next(iter(spans)), 2)
    fig.text(0.012, 0.075, "Kotak: sebaran tiga seed (kumis dari nilai terendah sampai tertinggi, garis tebal median, "
             "titik kecil tiap seed). Teacher hanya satu model.", fontsize=13, color=INK2)
    fig.text(0.012, 0.025, f"Angka di kanan: rerata tiga seed, sama dengan tabel. Makin ke kanan makin baik; "
             f"sumbu tidak dimulai dari nol dan setiap panel selebar {span}.", fontsize=13, color=INK2)
    fig.subplots_adjust(left=0.115, right=0.975, top=0.9, bottom=0.2, wspace=0.2)
    fig.savefig(target, facecolor=SURFACE, dpi=DPI)
    plt.close(fig)

    manifest = {
        "dibuat_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "generator": "scripts/build_boxplot_rm2_20261130.py",
        "matplotlib": matplotlib.__version__,
        "font": family,
        "masukan": {str(p.relative_to(ROOT)).replace("\\", "/"): sha(p) for p in (SRC_SEED, SRC_HYB, SRC_T05)},
        "keluaran": {NAME: sha(target)},
    }
    (OUT / MANIFEST).write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Selesai: {target}")


if __name__ == "__main__":
    main()
