"""Grafik revisi deck progres Canva (versi singkat), dibuat 30 November 2026.

Hanya membaca tabel yang sudah ada di repo; tidak melatih, mengevaluasi ulang, atau menjalankan robot.
Gambar dirancang untuk bingkai slide 1240 x 565 piksel (2728 x 1243 piksel) tanpa judul dan tanpa
baris sumber di dalam gambar, karena judul dan catatan ditulis di slide.

Keluaran (bahasa Indonesia) ke ``dokumentasi/2026-11-30/grafik-slide-progres/``:

- Dot plot mAP50 dan mAP50-95 empat model pada TEST (pengganti grafik batang slide 9), dan dot plot
  precision, recall, F1 (pengganti grafik batang slide 18). Sumbu mendatar diperbesar dan tidak
  dimulai dari nol; semua panel dalam satu gambar memakai rentang sumbu yang sama agar jarak antarpanel
  dapat dibandingkan. Sumber: ``analisis_performa/tabel/T05_akurasi_test_keseluruhan.csv`` (teacher,
  supervised, KD murni) dan ``analisis_performa/lab_server/verifikasi_jalur_test_20261113/
  ringkasan_per_kelompok.csv`` (KD Hybrid, kolom resmi = validator path).
- Garis waktu KD Hybrid seed 1337 dan teacher untuk latensi, FPS, CPU proses, dan RSS, masing-masing
  untuk robot diam dan berjalan (8 gambar). Sumber garis dan pita:
  ``dokumentasi/model/gabungan/data_garis_runtime_op3_empat_model.csv`` (bin 2 detik, rerata dan
  rentang min-maks tiga ulangan). Garis putus-putus dan angka di kanan adalah rerata per run dari
  ``analisis_performa/tabel/T37_runtime_live_setara_ringkasan.csv``, sama dengan tabel slide.

Berkas yang sudah ada tidak ditimpa. Hash masukan dan keluaran ditulis ke ``manifest_sha256.json``.
Font utama Inter; bila tidak terpasang, matplotlib memakai DejaVu Sans (data sama, tampilan huruf berbeda).

Jalankan dari akar repo:  python scripts/build_grafik_slide_progres_20261130.py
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
from matplotlib.ticker import FuncFormatter, MultipleLocator  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dokumentasi/2026-11-30/grafik-slide-progres"
SRC_T05 = ROOT / "analisis_performa/tabel/T05_akurasi_test_keseluruhan.csv"
SRC_HYB = ROOT / "analisis_performa/lab_server/verifikasi_jalur_test_20261113/ringkasan_per_kelompok.csv"
SRC_BIN = ROOT / "dokumentasi/model/gabungan/data_garis_runtime_op3_empat_model.csv"
SRC_T37 = ROOT / "analisis_performa/tabel/T37_runtime_live_setara_ringkasan.csv"

SURFACE, INK, INK2, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3de", "#b8b7b0"
FIGSIZE, DPI = (13.64, 6.215), 200  # 2728 x 1243 piksel, rasio bingkai 1240 x 565

MODELS = [  # (kunci, label, warna); urutan dari atas ke bawah pada dot plot
    ("teacher", "Teacher", "#eda100"),
    ("hybrid", "KD Hybrid", "#1baf7a"),
    ("supervised", "Supervised", "#2a78d6"),
    ("kd", "KD murni", "#eb6834"),
]
T05_NAME = {"Teacher": "teacher", "Supervised student": "supervised", "Pure KD": "kd"}
T05_METRIC = {"test_mAP50": "map50", "test_mAP50_95": "map", "test_precision": "p",
              "test_recall": "r", "test_F1": "f1"}
HYB_COL = {"map50": "resmi_mAP50", "map": "resmi_mAP50-95", "p": "resmi_precision",
           "r": "resmi_recall", "f1": "resmi_F1"}

DOT_FIGS = [  # (nama berkas, [(metrik, judul panel, batas kiri, batas kanan)])
    ("dotplot_map_test_empat_model_id.png",
     [("map50", "mAP50", 0.84, 1.00), ("map", "mAP50–95", 0.64, 0.80)]),
    ("dotplot_precision_recall_f1_test_empat_model_id.png",
     [("p", "Precision", 0.72, 0.92), ("r", "Recall", 0.80, 1.00), ("f1", "F1", 0.80, 1.00)]),
]

RUN_MODELS = [("hybrid1337", "KD Hybrid (seed 1337)", "#1baf7a"), ("teacher", "Teacher", "#eda100")]
RUN_METRICS = {  # metrik bin: (kolom T37, label sumbu, satuan label, ymin, ymax, desimal, sumbu terpotong)
    "lat": ("latency_mean_ms_mean", "Latensi per frame (ms)", "ms", 0, 140, 2, False),
    "fps": ("fps_mean", "Frame per detik (FPS)", "FPS", 0, 18, 2, False),
    "cpu": ("cpu_percent_one_core_mean", "CPU proses (% satu CPU logis)", "%", 1200, 1420, 2, True),
    "rss": ("rss_mib_mean", "Memori proses, RSS (MiB)", "MiB", 340, 385, 2, True),
}
RUN_NAMES = {"lat": "latensi", "fps": "fps", "cpu": "cpu", "rss": "ram"}
CONDITIONS = {"idle": "diam", "walk": "berjalan"}

OUTPUTS: list[Path] = []


def setup_font() -> str:
    names = {f.name for f in fm.fontManager.ttflist}
    family = "Inter" if "Inter" in names else "DejaVu Sans"
    plt.rcParams["font.family"] = family
    return family


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def idnum(value: float, digits: int) -> str:
    """Format angka Indonesia: titik ribuan, koma desimal."""
    text = f"{value:,.{digits}f}"
    return text.replace(",", "_").replace(".", ",").replace("_", ".")


def comma(digits: int):
    return FuncFormatter(lambda v, _: idnum(v, digits))


def style(ax, grid_axis: str) -> None:
    ax.set_facecolor(SURFACE)
    ax.grid(axis=grid_axis, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(AXIS)
    ax.tick_params(colors=INK2, labelsize=14)


def save(fig, name: str) -> None:
    path = OUT / name
    if path.exists():
        raise FileExistsError(f"Tidak menimpa berkas yang sudah ada: {path}")
    fig.savefig(path, facecolor=SURFACE, dpi=DPI)
    plt.close(fig)
    OUTPUTS.append(path)


def load_test() -> dict[str, dict[str, tuple[float, float | None]]]:
    """Kembalikan {model: {metrik: (rerata, simpangan baku atau None)}}."""
    values: dict[str, dict[str, tuple[float, float | None]]] = defaultdict(dict)
    with SRC_T05.open(encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            model, metric = T05_NAME[row["method"]], T05_METRIC[row["metric"]]
            sd = row["sample_SD"]
            values[model][metric] = (float(row["mean"]), None if sd.startswith("[") else float(sd))
    with SRC_HYB.open(encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            if row["kelompok"] == "KD Hybrid full":
                for metric, col in HYB_COL.items():
                    values["hybrid"][metric] = (float(row[f"{col}_mean"]), float(row[f"{col}_sd"]))
    return values


def dot_charts() -> None:
    values = load_test()
    for fname, panels in DOT_FIGS:
        fig, axes = plt.subplots(1, len(panels), figsize=FIGSIZE, sharey=True)
        fig.patch.set_facecolor(SURFACE)
        spans = {round(hi - lo, 6) for _, _, lo, hi in panels}
        assert len(spans) == 1, "rentang sumbu semua panel harus sama"
        for ax, (metric, title, lo, hi) in zip(axes, panels):
            style(ax, "x")
            for idx, (key, _, hue) in enumerate(MODELS):
                y = len(MODELS) - 1 - idx
                mean, sd = values[key][metric]
                ax.axhline(y, color=GRID, linewidth=1.2, zorder=0)
                if sd is not None:
                    ax.errorbar(mean, y, xerr=sd, fmt="none", ecolor=hue, elinewidth=2.4, capsize=7,
                                capthick=2.4, zorder=2)
                ax.scatter(mean, y, s=330, color=hue, edgecolor="white", linewidth=2, zorder=3)
                ax.annotate(idnum(mean, 4), (mean, y), xytext=(0, 17), textcoords="offset points",
                            ha="center", va="bottom", fontsize=15, weight="bold", color=hue)
            ax.set_xlim(lo, hi)
            ax.set_ylim(-0.6, len(MODELS) - 0.35)
            ax.xaxis.set_major_locator(MultipleLocator(0.04))
            ax.xaxis.set_major_formatter(comma(2))
            ax.set_title(title, fontsize=18, color=INK, weight="bold", loc="left", pad=12)
            ax.spines["left"].set_visible(False)
            ax.tick_params(axis="y", length=0)
        axes[0].set_yticks(range(len(MODELS)), [label for _, label, _ in reversed(MODELS)], fontsize=16)
        for tick, (_, _, hue) in zip(axes[0].get_yticklabels(), list(reversed(MODELS))):
            tick.set_color(hue)
            tick.set_fontweight("bold")
        span = idnum(next(iter(spans)), 2)
        fig.text(0.012, 0.03, f"Makin ke kanan makin baik. Sumbu mendatar tidak dimulai dari nol; setiap panel "
                 f"selebar {span}. Garis bertopi: simpangan baku tiga seed (teacher satu model).",
                 fontsize=13, color=INK2, ha="left")
        fig.subplots_adjust(left=0.115, right=0.985, top=0.9, bottom=0.17, wspace=0.17)
        save(fig, fname)


def load_runtime():
    bins: dict[tuple[str, str, str], list[tuple[float, float, float, float]]] = defaultdict(list)
    with SRC_BIN.open(encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            bins[(row["model"], row["kondisi"], row["metrik"])].append(
                (float(row["t_tengah_bin_s"]), float(row["rerata_3_ulangan"]), float(row["min"]),
                 float(row["maks"])))
    means: dict[tuple[str, str], dict[str, str]] = {}
    with SRC_T37.open(encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            means[(row["model"], row["condition"])] = row
    return bins, means


def runtime_charts() -> None:
    bins, means = load_runtime()
    for metric, (col, ylabel, unit, ymin, ymax, digits, cut) in RUN_METRICS.items():
        for cond, cond_id in CONDITIONS.items():
            fig, ax = plt.subplots(figsize=FIGSIZE)
            fig.patch.set_facecolor(SURFACE)
            style(ax, "y")
            labels = []
            for model, label, hue in RUN_MODELS:
                rows = sorted(bins[(model, cond, metric)])
                t = [r[0] for r in rows]
                ax.fill_between(t, [r[2] for r in rows], [r[3] for r in rows], color=hue, alpha=0.17,
                                linewidth=0)
                ax.plot(t, [r[1] for r in rows], color=hue, linewidth=2.8, label=label)
                mean = float(means[(model, cond)][col])
                ax.axhline(mean, color=hue, linewidth=1.6, linestyle=(0, (6, 4)))
                labels.append((mean, hue))
            # Label rerata di kanan, dijaga agar tidak saling menimpa.
            gap = (ymax - ymin) * 0.08
            placed: list[float] = []
            for mean, hue in sorted(labels, reverse=True):
                y = mean if not placed else min(mean, placed[-1] - gap)
                placed.append(y)
                ax.annotate(f"rerata {idnum(mean, digits)} {unit}", (60, mean), xytext=(61, y),
                            textcoords="data", ha="left", va="center", fontsize=15, weight="bold",
                            color=hue, annotation_clip=False)
            ax.set_xlim(0, 60)
            ax.set_ylim(ymin, ymax)
            ax.xaxis.set_major_locator(MultipleLocator(10))
            ax.yaxis.set_major_formatter(comma(0))
            ax.set_xlabel("Waktu dalam jendela ukur (detik)", fontsize=15, color=INK2)
            ax.set_ylabel(ylabel, fontsize=15, color=INK2)
            handles = [Line2D([0], [0], color=hue, linewidth=3.5) for _, _, hue in RUN_MODELS]
            ax.legend(handles, [label for _, label, _ in RUN_MODELS], loc="upper left", ncol=2,
                      frameon=False, fontsize=16, bbox_to_anchor=(0, 1.12))
            note = (f"Robot {cond_id}. Garis: rerata tiga ulangan per 2 detik; pita: rentang min sampai maks; "
                    "garis putus-putus: rerata run.")
            if cut:
                note += " Sumbu tegak tidak dimulai dari nol."
            fig.text(0.012, 0.025, note, fontsize=13, color=INK2, ha="left")
            fig.subplots_adjust(left=0.085, right=0.8, top=0.88, bottom=0.2)
            save(fig, f"garis_{RUN_NAMES[metric]}_{cond_id}_kd_hybrid_teacher_id.png")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    family = setup_font()
    dot_charts()
    runtime_charts()
    manifest = {
        "dibuat_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "generator": "scripts/build_grafik_slide_progres_20261130.py",
        "font": family,
        "matplotlib": matplotlib.__version__,
        "masukan": {str(p.relative_to(ROOT)).replace("\\", "/"): sha(p)
                    for p in (SRC_T05, SRC_HYB, SRC_BIN, SRC_T37)},
        "keluaran": {p.name: sha(p) for p in OUTPUTS},
    }
    (OUT / "manifest_sha256.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
                                              encoding="utf-8")
    print(f"{len(OUTPUTS)} gambar ditulis ke {OUT} (font {family})")


if __name__ == "__main__":
    main()
