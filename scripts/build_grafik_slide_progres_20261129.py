"""Grafik untuk deck progres Canva (versi singkat, 36 slide), dibuat 29 November 2026.

Hanya membaca tabel yang sudah ada di repo; tidak melatih, mengevaluasi ulang, atau menjalankan robot.
Gambar dirancang untuk bingkai slide 1600 x 594 piksel (rasio 2800 x 1040) tanpa judul dan tanpa baris
sumber di dalam gambar, karena judul dan catatan ditulis di slide.

Keluaran (bahasa Indonesia) ke ``dokumentasi/2026-11-29/grafik-slide-progres/``:

- Kurva VAL per epoch tiga metode student, satu metrik per gambar (slide 10 sampai 14), dari
  ``dokumentasi/model/gabungan/data_garis_akurasi_val_per_epoch_tiga_metode.csv``.
- Sapuan ambang confidence VAL empat model, tiga panel precision, recall, F1 (slide 17), dari
  ``analisis_performa/tabel/T11_sapuan_confidence.csv``.
- Confusion matrix persen Set Kamera 1 (T38, 260 frame) empat model dalam satu baris (slide 19), dari
  ``dokumentasi/model/gabungan/confusion_matrix_empat_model_persen.csv``.

Berkas yang sudah ada tidak ditimpa. Hash masukan dan keluaran ditulis ke ``manifest_sha256.json``.
Font utama Inter; bila tidak terpasang, matplotlib memakai DejaVu Sans (data sama, tampilan huruf berbeda).

Jalankan dari akar repo:  python scripts/build_grafik_slide_progres_20261129.py
"""

from __future__ import annotations

import csv
import hashlib
import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dokumentasi/2026-11-29/grafik-slide-progres"
SRC_EPOCH = ROOT / "dokumentasi/model/gabungan/data_garis_akurasi_val_per_epoch_tiga_metode.csv"
SRC_T11 = ROOT / "analisis_performa/tabel/T11_sapuan_confidence.csv"
SRC_CM = ROOT / "dokumentasi/model/gabungan/confusion_matrix_empat_model_persen.csv"

SURFACE, INK, INK2, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3de", "#b8b7b0"
FIGSIZE, DPI = (14, 5.2), 200  # 2800 x 1040 piksel

# Warna dan nama mengikuti scripts/build_grafik_garis_model_20261111.py; nama tampilan diseragamkan "KD Hybrid".
STUDENT = {  # kunci metode pada CSV per epoch
    "kd_hybrid": {"hue": "#1baf7a", "label": "KD Hybrid"},
    "supervised": {"hue": "#2a78d6", "label": "Supervised"},
    "kd_murni": {"hue": "#eb6834", "label": "KD murni"},
}
EPOCH_METRICS = {  # kunci metrik: (nama berkas, label sumbu y, batas atas sumbu y)
    "map50": ("map50", "mAP50 VAL", 1.02),
    "map": ("map50_95", "mAP50–95 VAL", 0.82),
    "p": ("precision", "Precision VAL", 1.02),
    "r": ("recall", "Recall VAL", 1.02),
    "f1": ("f1", "F1 VAL", 1.02),
}
SWEEP = [  # (model T11, warna, label legenda); urutan legenda
    ("teacher_fp32", "#eda100", "Teacher"),
    ("hybrid_full_seed42", "#1baf7a", "KD Hybrid (seed 42)"),
    ("supervised_seed1337", "#2a78d6", "Supervised (seed 1337)"),
    ("kd_seed42", "#eb6834", "KD murni (seed 42)"),
]
CM_MODELS = [  # (model pada CSV confusion matrix, judul panel)
    ("teacher_fp32", "Teacher YOLO11n"),
    ("hybrid_full_seed1337", "KD Hybrid seed 1337"),
    ("supervised_seed1337", "Supervised seed 1337"),
    ("kd_seed42", "KD murni seed 42"),
]
CM_ROWS = [("ball", "Bola"), ("gawang", "Gawang"), ("robot", "Robot")]
CM_COLS = [("ball", "Bola"), ("gawang", "Gawang"), ("robot", "Robot"), ("terlewat_FN", "Terlewat\n(FN)")]

OUTPUTS: list[Path] = []


def setup_font() -> str:
    names = {f.name for f in fm.fontManager.ttflist}
    family = "Inter" if "Inter" in names else "DejaVu Sans"
    plt.rcParams["font.family"] = family
    return family


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def comma(digits: int):
    return FuncFormatter(lambda v, _: f"{v:.{digits}f}".replace(".", ","))


def style(ax) -> None:
    ax.set_facecolor(SURFACE)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(AXIS)
    ax.tick_params(colors=INK2, labelsize=13)


def save(fig, name: str) -> None:
    path = OUT / name
    if path.exists():
        raise FileExistsError(f"Tidak menimpa berkas yang sudah ada: {path}")
    fig.savefig(path, facecolor=SURFACE, dpi=DPI)
    plt.close(fig)
    OUTPUTS.append(path)


def epoch_charts() -> None:
    data: dict[str, dict[str, list[tuple[int, float, float, float]]]] = defaultdict(lambda: defaultdict(list))
    with SRC_EPOCH.open(encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            data[row["metrik"]][row["metode"]].append(
                (int(row["epoch"]), float(row["rerata_3_seed"]), float(row["min"]), float(row["maks"])))
    for key, (fname, ylabel, ymax) in EPOCH_METRICS.items():
        fig, ax = plt.subplots(figsize=FIGSIZE)
        fig.patch.set_facecolor(SURFACE)
        style(ax)
        finals = []
        for method, m in STUDENT.items():
            rows = sorted(data[key][method])
            ep = [r[0] for r in rows]
            ax.fill_between(ep, [r[2] for r in rows], [r[3] for r in rows], color=m["hue"], alpha=0.16, linewidth=0)
            ax.plot(ep, [r[1] for r in rows], color=m["hue"], linewidth=2.6, label=m["label"])
            finals.append((rows[-1][1], m["hue"]))
        ax.set_xlim(1, 100)
        ax.set_ylim(0, ymax)
        ax.yaxis.set_major_formatter(comma(2))
        ax.set_xlabel("Epoch", fontsize=15, color=INK2)
        ax.set_ylabel(ylabel, fontsize=15, color=INK2)
        # Label nilai akhir di kanan garis, disusun dari atas agar tidak saling menimpa.
        gap = ymax * 0.055
        placed: list[float] = []
        for value, hue in sorted(finals, reverse=True):
            y = value if not placed else min(value, placed[-1] - gap)
            y = min(y, ymax - gap * 0.3)
            placed.append(y)
            ax.annotate(f"{value:.3f}".replace(".", ","), (100, value), xytext=(101.2, y), textcoords="data",
                        ha="left", va="center", fontsize=15, color=hue, weight="bold", annotation_clip=False)
        legend = ax.legend(loc="lower right", frameon=False, fontsize=16,
                           title="Garis: rerata 3 seed; pita: rentang min–maks", title_fontsize=13)
        legend.get_title().set_color(INK)
        fig.subplots_adjust(left=0.075, right=0.93, top=0.95, bottom=0.15)
        save(fig, f"kurva_val_per_epoch_{fname}_id.png")


def sweep_chart() -> None:
    rows: dict[str, list[tuple[float, float, float, float]]] = defaultdict(list)
    with SRC_T11.open(encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            rows[row["model"]].append((float(row["confidence_threshold"]), float(row["precision"]),
                                       float(row["recall"]), float(row["F1"])))
    fig, axes = plt.subplots(1, 3, figsize=FIGSIZE, sharey=True)
    fig.patch.set_facecolor(SURFACE)
    for idx, (ax, title) in enumerate(zip(axes, ("Precision VAL", "Recall VAL", "F1 VAL"))):
        style(ax)
        for model, hue, _ in SWEEP:
            pts = sorted(rows[model])
            ax.plot([p[0] for p in pts], [p[idx + 1] for p in pts], color=hue, linewidth=2.4,
                    marker="o", markersize=4)
        ax.axvline(0.25, color=INK2, linewidth=1.2, linestyle="--")
        ax.set_title(title, fontsize=16, color=INK, weight="bold", loc="left")
        ax.set_xlim(0.03, 0.92)
        ax.set_ylim(0, 1.02)
        ax.set_xticks([0.1, 0.25, 0.4, 0.55, 0.7, 0.85])
        ax.xaxis.set_major_formatter(comma(2))
        ax.yaxis.set_major_formatter(comma(1))
        ax.set_xlabel("Ambang confidence", fontsize=14, color=INK2)
    axes[0].text(0.262, 0.04, "ambang operasi 0,25", transform=axes[0].get_xaxis_transform(),
                 fontsize=12, color=INK2)
    handles = [Line2D([0], [0], color=hue, linewidth=3, marker="o", markersize=5) for _, hue, _ in SWEEP]
    fig.legend(handles, [label for _, _, label in SWEEP], loc="lower center", ncol=4, frameon=False,
               fontsize=14, bbox_to_anchor=(0.5, 0.0))
    fig.subplots_adjust(left=0.05, right=0.99, top=0.91, bottom=0.25, wspace=0.08)
    save(fig, "sapuan_confidence_val_empat_model_id.png")


def confusion_chart() -> None:
    cm: dict[str, dict[str, dict[str, float]]] = defaultdict(dict)
    with SRC_CM.open(encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            label = row["label_acuan\\prediksi"]
            if label == "latar_FP":
                continue  # baris latar tidak dinormalisasi pada versi persen; lihat CSV jumlah
            cm[row["model"]][label] = {k: float(row[k]) for k, _ in CM_COLS}
    fig, axes = plt.subplots(1, 4, figsize=FIGSIZE)
    fig.patch.set_facecolor(SURFACE)
    cmap = plt.get_cmap("Blues")
    for i, (ax, (model, title)) in enumerate(zip(axes, CM_MODELS)):
        grid = [[cm[model][r][c] for c, _ in CM_COLS] for r, _ in CM_ROWS]
        ax.imshow(grid, cmap=cmap, vmin=0, vmax=100, aspect="auto")
        for y, row in enumerate(grid):
            for x, value in enumerate(row):
                ax.text(x, y, f"{value:.1f}%".replace(".", ","), ha="center", va="center", fontsize=13.5,
                        weight="bold", color="white" if value >= 55 else INK)
        ax.set_xticks(range(len(CM_COLS)), [c for _, c in CM_COLS], fontsize=12, color=INK2)
        ax.set_yticks(range(len(CM_ROWS)), [r for _, r in CM_ROWS] if i == 0 else [], fontsize=13, color=INK2)
        ax.set_xticks([x - 0.5 for x in range(1, len(CM_COLS))], minor=True)
        ax.set_yticks([y - 0.5 for y in range(1, len(CM_ROWS))], minor=True)
        ax.grid(which="minor", color="white", linewidth=2.5)
        ax.tick_params(which="both", length=0)
        for spine in ax.spines.values():
            spine.set_color(AXIS)
        ax.set_title(title, fontsize=16, color=INK, weight="bold", pad=10)
        ax.set_xlabel("Prediksi model", fontsize=13, color=INK2)
    axes[0].set_ylabel("Label acuan", fontsize=14, color=INK2)
    fig.subplots_adjust(left=0.085, right=0.995, top=0.9, bottom=0.2, wspace=0.06)
    save(fig, "confusion_matrix_set_kamera_1_empat_model_persen_id.png")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    family = setup_font()
    epoch_charts()
    sweep_chart()
    confusion_chart()
    manifest = OUT / "manifest_sha256.json"
    if manifest.exists():
        raise FileExistsError(f"Tidak menimpa berkas yang sudah ada: {manifest}")
    manifest.write_text(json.dumps({
        "generator": Path(__file__).resolve().relative_to(ROOT).as_posix(),
        "generator_sha256": sha(Path(__file__).resolve()),
        "dibuat_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "font": family,
        "matplotlib": matplotlib.__version__,
        "sources_sha256": {p.relative_to(ROOT).as_posix(): sha(p) for p in (SRC_EPOCH, SRC_T11, SRC_CM)},
        "files_sha256": {p.relative_to(ROOT).as_posix(): sha(p) for p in OUTPUTS},
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for p in OUTPUTS + [manifest]:
        print(p.relative_to(ROOT).as_posix())


if __name__ == "__main__":
    main()
