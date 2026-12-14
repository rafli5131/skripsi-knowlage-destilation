"""Seluruh grafik Bab 6 naskah skripsi v61 (turunan v39), 600 dpi, dibuat ulang dari data di repo.

Perubahan v60 atas masukan dosen pada v44: garis kisi tegak lebih tegas (abu-abu #8f8f8f, 0,95 pt) dan setiap
kotak pada grafik selisih berpasangan (mAP serta precision, recall, F1) memakai warna berbeda.
Perubahan v61: garis batas antarkategori digambar dengan gaya yang sama dengan garis kisi nilai pada box plot,
dot plot, dan grafik runtime, sehingga grafik terbagi menjadi petak-petak.

Tidak ada pelatihan, evaluasi ulang, atau run robot. Setiap grafik membaca berkas sumbernya di repo; nilai yang juga
tercantum di tabel naskah dicocokkan terlebih dahulu (assert) sehingga grafik dan tabel tidak mungkin berbeda.

Aturan desain v38 (masukan dosen: grafik batang sulit dibaca):
- Satu grafik per gambar untuk perbandingan model.
- Data tiga seed digambar sebagai box plot; data satu nilai per model digambar sebagai dot plot (titik bernilai).
- Sumbu mendatar diperbesar mengikuti sebaran nilai setiap gambar, tidak dimulai dari nol, dan setiap titik atau
  kotak diberi angka. Rentang sumbu berbeda antargambar, sehingga perbandingan antargambar dibaca dari angkanya.
- CPU tetap berskala 0 sampai 100% kapasitas 16 CPU logis sesuai masukan dosen (D29).
- Perubahan v39 dari v38: label model ditulis lengkap "KD hibrida penuh" seperti tabel naskah, dan grafik CPU
  serta RSS dipisah menjadi dua gambar (6.27 dan 6.28), sehingga replay dan ablasi menjadi Gambar 6.29 dan 6.30.
- Ukuran gambar sama dengan ukuran cetak (lebar 16 cm, disisipkan 14 sampai 15 cm), huruf Calibri atau Carlito,
  disimpan 600 dpi.

Keluaran ke ``dokumentasi/2026-12-02/grafik-naskah-v39/``: ``g6_NN_*.png`` (NN = nomor gambar Bab 6 v39) dan
``manifest_sha256.json``. Berkas yang sudah ada tidak ditimpa.

Jalankan dari akar repo:  python scripts/build_grafik_naskah_v39.py
"""

from __future__ import annotations

import csv
import hashlib
import json
import statistics as st
from datetime import datetime, timezone
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.ticker import FuncFormatter, MaxNLocator, MultipleLocator  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dokumentasi/2026-12-14/grafik-naskah-v61"
TAB = ROOT / "analisis_performa/tabel"
LAB = ROOT / "analisis_performa/lab_server"
SRC = {
    "per_model": LAB / "verifikasi_jalur_test_20261113/ringkasan_per_model.csv",
    "per_kelompok": LAB / "verifikasi_jalur_test_20261113/ringkasan_per_kelompok.csv",
    "teacher": LAB / "verifikasi_jalur_test_20261116_teacher/ringkasan_per_model.csv",
    "T06": TAB / "T06_akurasi_per_kelas.csv",
    "T11": TAB / "T11_sapuan_confidence.csv",
    "T15": TAB / "T15_lingkungan_uji_op3.csv",
    "T30": TAB / "T30_kd_hybrid_test_berpasangan.csv",
    "T31": TAB / "T31_kd_hybrid_test_per_kelas.csv",
    "T36": TAB / "T36_runtime_live_setara_per_run.csv",
    "T37": TAB / "T37_runtime_live_setara_ringkasan.csv",
    "T38": TAB / "T38_akurasi_op3_empat_model_260.csv",
    "T42": TAB / "T42_ablasi_teacher_yolo11s_val.csv",
    "T43": TAB / "T43_akurasi_op3_empat_model_260.csv",
    "T43s": TAB / "T43_sensitivitas_label_52.csv",
    "T44": TAB / "T44_jalur_tunggal_op3_t38_t43.csv",
    "T45": TAB / "T45_rincian_latensi_dan_cpu_op3.csv",
    "CM1": ROOT / "dokumentasi/model/gabungan/confusion_matrix_empat_model_jumlah.csv",
    "KF03": ROOT / "bukti_kebutuhan/KF-03_id_pelacakan/bukti_id_bola_per_frame.csv",
}
LOG24 = ROOT / "bukti_kebutuhan/log/run_live_24"
RUNS_VAL = {
    "h": ["kd_hybrid/yolo11_tiny_hybrid_full_seed42", "kd_hybrid/yolo11_tiny_hybrid_full_seed1337",
          "kd_hybrid/yolo11_tiny_hybrid_full_seed2025"],
    "s": ["supervised/yolo11_tiny_supervised_seed42_retry1", "supervised/yolo11_tiny_supervised_seed1337",
          "supervised/yolo11_tiny_supervised_seed2025"],
    "m": ["kd/yolo11_tiny_pure_kd_v4_locked_seed42", "kd/yolo11_tiny_pure_kd_v4_seed1337",
          "kd/yolo11_tiny_pure_kd_v4_seed2025"],
}
N_CPU = 16
DPI = 600
LEBAR = 6.3  # inci, sekitar 16 cm

C = {"t": "#E69F00", "h": "#009E73", "s": "#0072B2", "m": "#D55E00"}
NAMA = {"t": "Teacher", "h": "KD hibrida penuh", "s": "Supervised", "m": "KD murni"}
NAMA_PANJANG = {"t": "Teacher YOLO11n", "h": "KD hibrida penuh", "s": "Supervised", "m": "KD murni"}
URUT = ["t", "h", "s", "m"]
KEL = {"h": "hybrid_full", "s": "supervised", "m": "kd"}
KEL_RINGKAS = {"h": "KD Hybrid full", "s": "Supervised", "m": "KD murni"}
M44 = {"t": "teacher_fp32", "h": "hybrid_full_seed1337", "s": "supervised_seed1337", "m": "kd_seed42"}
HOR = ({"orientation": "horizontal"} if tuple(int(x) for x in matplotlib.__version__.split(".")[:2]) >= (3, 10)
       else {"vert": False})


def pilih_font() -> str:
    ada = {f.name for f in fm.fontManager.ttflist}
    for nama in ("Calibri", "Carlito", "DejaVu Sans"):
        if nama in ada:
            return nama
    return "DejaVu Sans"


FONT = pilih_font()
plt.rcParams.update({
    "font.family": FONT, "font.size": 9, "axes.titlesize": 9.5, "axes.labelsize": 9, "legend.fontsize": 8.5,
    "xtick.labelsize": 8.5, "ytick.labelsize": 9, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": "#8f8f8f", "grid.linewidth": 0.95, "axes.axisbelow": True,
    "savefig.dpi": DPI, "savefig.bbox": "tight", "savefig.pad_inches": 0.06, "axes.edgecolor": "#333333",
    "xtick.color": "#333333", "ytick.color": "#222222", "lines.solid_capstyle": "round",
})


def koma(x: float, d: int = 2, tanda: bool = False) -> str:
    s = f"{x:,.{d}f}".replace(",", "_").replace(".", ",").replace("_", ".")
    return "+" + s if tanda and not s.startswith("-") and round(x, d) != 0 else s


def baca(p: Path) -> list[dict[str, str]]:
    with p.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


KELUARAN: list[Path] = []


def simpan(fig, nama: str) -> None:
    p = OUT / nama
    fig.savefig(p)
    plt.close(fig)
    KELUARAN.append(p)
    print("ok", nama)


def rentang(nilai: list[float], minimal: float = 0.004, pad: float = 0.18) -> tuple[float, float]:
    lo, hi = min(nilai), max(nilai)
    r = max(hi - lo, minimal)
    return lo - pad * r, hi + pad * r * 2.2  # ruang kanan untuk angka


def desimal_sumbu(lo: float, hi: float) -> int:
    r = hi - lo
    return 3 if r < 0.06 else 2


# ================================================================ data akurasi
def test_per_seed(metrik: str) -> dict[str, list[float]]:
    rk = {r["kelompok"]: r for r in baca(SRC["per_kelompok"])}
    out = {"t": [float(baca(SRC["teacher"])[0]["resmi_" + metrik])]}
    for k, g in KEL.items():
        v = [float(r["resmi_" + metrik]) for r in baca(SRC["per_model"]) if r["kelompok"] == g]
        assert len(v) == 3 and abs(st.mean(v) - float(rk[KEL_RINGKAS[k]][f"resmi_{metrik}_mean"])) < 1e-9
        out[k] = v
    return out


def selisih(metrik: str) -> list[float]:
    v = [float(r["delta_hybrid_minus_supervised"]) for r in baca(SRC["T30"])
         if r["scope"] == "overall" and r["row_type"] == "seed" and r["metric"] == metrik]
    assert len(v) == 3
    return v


def kelas_per_seed(kelas: str) -> dict[str, list[float]]:
    r31 = [r for r in baca(SRC["T31"]) if r["scope"] == kelas and r["row_type"] == "seed" and r["metric"] == "mAP50-95"]
    t06 = next(r for r in baca(SRC["T06"]) if r["method"] == "Teacher" and r["class"] == kelas)
    return {"t": [float(t06["AP50-95 mean"])], "h": [float(r["hybrid_full"]) for r in r31],
            "s": [float(r["supervised"]) for r in r31]}


def t44(dataset: str, k: str, path: str) -> dict[str, str]:
    return next(r for r in baca(SRC["T44"]) if r["dataset"] == dataset and r["model"] == M44[k] and r["path"] == path)


# ================================================================ penggambar
def kisi_kategori(ax, n: int, sumbu: str = "y") -> None:
    """Garis batas antarkategori dengan gaya yang sama dengan garis kisi nilai, sehingga grafik terbagi menjadi
    petak-petak (masukan v60: garis mendatar setegas garis tegak)."""
    gaya = dict(color=plt.rcParams["grid.color"], lw=plt.rcParams["grid.linewidth"], zorder=0.5, clip_on=False)
    for b in np.arange(-0.5, n + 0.01, 1.0):
        (ax.axhline if sumbu == "y" else ax.axvline)(b, **gaya)
    ax.spines["left"].set_visible(True)


def box_plot(nama: str, data: dict[str, list[float]], label_x: str, d: int = 4) -> None:
    kunci = [k for k in URUT if k in data]
    semua = [x for k in kunci for x in data[k]]
    lo, hi = rentang(semua)
    n = len(kunci)
    fig, ax = plt.subplots(figsize=(LEBAR, 0.62 * n + 0.75))
    for i, k in enumerate(kunci):
        y = n - 1 - i
        v = data[k]
        if len(v) == 1:
            ax.scatter(v, [y], s=70, marker="D", color=C[k], edgecolor="white", lw=0.9, zorder=3)
        else:
            ax.boxplot([v], positions=[y], **HOR, widths=0.42, whis=(0, 100), patch_artist=True, manage_ticks=False,
                       showfliers=False, boxprops=dict(facecolor=C[k] + "40", edgecolor=C[k], lw=1.4),
                       medianprops=dict(color=C[k], lw=2.6), whiskerprops=dict(color=C[k], lw=1.4),
                       capprops=dict(color=C[k], lw=1.4), zorder=2)
            ax.scatter(v, [y - 0.31] * len(v), s=12, color=C[k], zorder=3)
        ax.annotate(koma(st.mean(v), d), (max(v), y), xytext=(8, 0), textcoords="offset points", ha="left",
                    va="center", fontsize=9.5, fontweight="bold", color=C[k])
    ax.set_xlim(lo, hi)
    ax.set_ylim(-0.5, n - 0.5)
    kisi_kategori(ax, n)
    ax.xaxis.set_major_locator(MaxNLocator(7))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: koma(v, desimal_sumbu(lo, hi))))
    ax.set_yticks(range(n), [NAMA[k] for k in reversed(kunci)])
    for t, k in zip(ax.get_yticklabels(), list(reversed(kunci))):
        t.set_color(C[k]); t.set_fontweight("bold")
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel(label_x)
    simpan(fig, nama)


WARNA_SELISIH = {"mAP50": "#0072B2", "mAP50-95": "#009E73", "Precision": "#0072B2", "Recall": "#D55E00",
                 "F1": "#009E73"}


def box_selisih(nama: str, data: dict[str, list[float]]) -> None:
    met = list(data)
    semua = [x for m in met for x in data[m]] + [0.0]
    lo, hi = rentang(semua)
    n = len(met)
    fig, ax = plt.subplots(figsize=(LEBAR, 0.62 * n + 0.95))
    ax.axvline(0, color="#444444", lw=1.0, zorder=1)
    for i, m in enumerate(met):
        y = n - 1 - i
        v = data[m]
        cw = WARNA_SELISIH.get(m, C["h"])
        ax.boxplot([v], positions=[y], **HOR, widths=0.42, whis=(0, 100), patch_artist=True, manage_ticks=False,
                   showfliers=False, boxprops=dict(facecolor=cw + "40", edgecolor=cw, lw=1.4),
                   medianprops=dict(color=cw, lw=2.6), whiskerprops=dict(color=cw, lw=1.4),
                   capprops=dict(color=cw, lw=1.4), zorder=2)
        ax.scatter(v, [y - 0.31] * 3, s=12, color=cw, zorder=3)
        ax.annotate("rata-rata " + koma(st.mean(v), 4, True), (max(v), y), xytext=(8, 0), textcoords="offset points",
                    ha="left", va="center", fontsize=9, fontweight="bold", color=cw)
    ax.set_xlim(lo, hi)
    ax.set_ylim(-0.5, n - 0.5)
    kisi_kategori(ax, n)
    ax.xaxis.set_major_locator(MaxNLocator(8))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: koma(v, 3 if hi - lo < 0.06 else 2, True)))
    ax.set_yticks(range(n), list(reversed(met)))
    for t, m in zip(ax.get_yticklabels(), list(reversed(met))):
        t.set_color(WARNA_SELISIH.get(m, C["h"])); t.set_fontweight("bold")
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("Selisih KD hibrida penuh dikurangi supervised pada seed yang sama")
    ax.annotate(" KD hibrida penuh lebih tinggi →", (0, n - 0.5), xytext=(0, 2), textcoords="offset points",
                fontsize=8, color="#555555", ha="left", va="bottom", annotation_clip=False)
    ax.annotate("← supervised lebih tinggi ", (0, n - 0.5), xytext=(0, 2), textcoords="offset points", fontsize=8,
                color="#555555", ha="right", va="bottom", annotation_clip=False)
    simpan(fig, nama)


def dot_plot(nama: str, baris: list[tuple[str, dict[str, float]]], label_x: str, d: int = 4,
             kunci: list[str] | None = None) -> None:
    """Satu baris per kategori; titik setiap model diberi sedikit geseran tegak dan angka."""
    kunci = kunci or URUT
    semua = [v[k] for _, v in baris for k in kunci]
    lo, hi = rentang(semua, minimal=0.02, pad=0.1)
    n = len(baris)
    tinggi = 0.95 * n + 0.8
    fig, ax = plt.subplots(figsize=(LEBAR, tinggi))
    geser = np.linspace(0.3, -0.3, len(kunci))
    for i, (lab, v) in enumerate(baris):
        y = n - 1 - i
        xs = [v[k] for k in kunci]
        ax.plot([min(xs), max(xs)], [y, y], color="#cfcfcf", lw=1.0, zorder=1)
        for k, g in zip(kunci, geser):
            ax.plot([v[k]], [y + g], "o", ms=6.5, color=C[k], mec="white", mew=0.8, zorder=3)
            ax.annotate(koma(v[k], d), (v[k], y + g), xytext=(6, 0), textcoords="offset points", ha="left",
                        va="center", fontsize=8, color=C[k], fontweight="bold")
    ax.set_xlim(lo, hi)
    ax.set_ylim(-0.5, n - 0.5)
    kisi_kategori(ax, n)
    tik = [t for t in MaxNLocator(8).tick_values(lo, hi) if lo <= t <= min(hi, 1.0) + 1e-9]
    ax.set_xticks(tik)  # metrik berada pada 0 sampai 1; tidak ada tik di atas 1
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: koma(x, desimal_sumbu(lo, hi))))
    ax.set_yticks(range(n), [b[0] for b in reversed(baris)])
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel(label_x)
    h = [Line2D([], [], marker="o", ls="", color=C[k], ms=6, label=NAMA_PANJANG[k]) for k in kunci]
    fig.legend(handles=h, ncol=len(kunci), loc="lower center", bbox_to_anchor=(0.55, 0.985), frameon=False)
    simpan(fig, nama)


# ================================================================ grafik per gambar
def g02() -> None:
    rows = [r for r in baca(SRC["KF03"]) if r["id_utama_2_ada"] == "1"]
    assert len(rows) == 382
    f = np.array([int(r["frame_index"]) for r in rows])
    x = np.array([float(r["pusat_x_id_utama_px"]) for r in rows])
    y = np.array([float(r["pusat_y_id_utama_px"]) for r in rows])
    fig, ax = plt.subplots(figsize=(5.2, 3.6))
    ax.plot(x, y, color="#b8c4cc", lw=0.6, zorder=1)
    sc = ax.scatter(x, y, c=f - f[0], cmap="viridis", s=9, zorder=2)
    ax.scatter([x[0]], [y[0]], s=70, color="#0f766e", zorder=3, label="Awal")
    ax.scatter([x[-1]], [y[-1]], s=80, marker="X", color="#d1603d", zorder=3, label="Akhir")
    ax.invert_yaxis()
    # rentang pergeseran pusat bola (nilai terbesar dikurangi terkecil) yang disebut pada Subbab 6.1.4
    x0, x1, y0, y1 = x.min(), x.max(), y.min(), y.max()
    yb = y1 + 0.16 * (y1 - y0)
    xb = x0 - 0.10 * (x1 - x0)
    ax.annotate("", (x0, yb), (x1, yb), arrowprops=dict(arrowstyle="<->", lw=1.0, color="#222222"))
    ax.text((x0 + x1) / 2, yb + 0.02 * (y1 - y0), f"rentang X = {koma(x1 - x0 + 1e-9, 1)} piksel", ha="center", va="top",
            fontsize=8.5, color="#222222", bbox=dict(fc="white", ec="none", pad=0.5))
    ax.annotate("", (xb, y0), (xb, y1), arrowprops=dict(arrowstyle="<->", lw=1.0, color="#222222"))
    ax.text(xb - 0.015 * (x1 - x0), (y0 + y1) / 2, f"rentang Y = {koma(y1 - y0 + 1e-9, 1)} piksel", ha="right",
            va="center", rotation=90, fontsize=8.5, color="#222222")
    for xx in (x0, x1):
        ax.plot([xx, xx], [yb, y1], color="#777777", lw=0.6, ls=":")
    for yy in (y0, y1):
        ax.plot([xb, x0], [yy, yy], color="#777777", lw=0.6, ls=":")
    ax.set_xlim(xb - 0.12 * (x1 - x0), x1 + 0.08 * (x1 - x0))
    ax.set_ylim(yb + 0.12 * (y1 - y0), y0 - 0.12 * (y1 - y0))
    ax.set_xlabel("Pusat bola X (piksel)")
    ax.set_ylabel("Pusat bola Y (piksel)")
    ax.legend(loc="upper right", frameon=True, framealpha=0.9)
    cb = fig.colorbar(sc, ax=ax, pad=0.02)
    cb.set_label("Urutan frame sejak frame pertama")
    simpan(fig, "g6_02_lintasan_bola.png")


def g03() -> None:
    met = [("metrics/mAP50(B)", "mAP50"), ("metrics/mAP50-95(B)", "mAP50-95"), ("F1", "F1")]
    fig, axs = plt.subplots(1, 3, figsize=(LEBAR, 2.4))
    for k, lst in RUNS_VAL.items():
        dfs = []
        for r in lst:
            rows = baca(ROOT / "runs" / r / "results.csv")
            rows = [{kk.strip(): vv for kk, vv in x.items()} for x in rows]
            for x in rows:
                p, rc = float(x["metrics/precision(B)"]), float(x["metrics/recall(B)"])
                x["F1"] = 2 * p * rc / (p + rc)
            dfs.append(rows)
        for ax, (col, judul) in zip(axs, met):
            arr = np.array([[float(x[col]) for x in d] for d in dfs])
            ep = np.array([int(float(x["epoch"])) for x in dfs[0]])
            ax.plot(ep, arr.mean(0), color=C[k], lw=1.3, label=NAMA_PANJANG[k])
            ax.fill_between(ep, arr.min(0), arr.max(0), color=C[k], alpha=0.18, lw=0)
    for ax, (_, judul) in zip(axs, met):
        ax.set_title(judul + " VAL")
        ax.set_xlabel("Epoch")
        ax.set_xlim(1, 100)
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: koma(v, 1)))
    axs[0].set_ylabel("Nilai (0 sampai 1)")
    axs[1].set_ylim(0.0, 0.8)
    axs[0].legend(loc="lower right", frameon=False, fontsize=7.5)
    fig.tight_layout()
    simpan(fig, "g6_03_val_per_epoch.png")


def akurasi() -> None:
    box_plot("g6_04_box_map50_test.png", test_per_seed("mAP50"), "mAP50 pada TEST")
    box_plot("g6_05_box_map50_95_test.png", test_per_seed("mAP50-95"), "mAP50-95 pada TEST")
    box_selisih("g6_06_box_selisih_map.png", {"mAP50": selisih("mAP50"), "mAP50-95": selisih("mAP50-95")})
    for no, kelas, nm in [("07", "ball", "bola"), ("08", "gawang", "gawang"), ("09", "robot", "robot")]:
        box_plot(f"g6_{no}_box_map50_95_{nm}.png", kelas_per_seed(kelas), f"mAP50-95 kelas {nm} pada TEST")
    for no, col, lab in [("10", "AP50", "mAP50"), ("11", "AP50_95", "mAP50-95")]:
        dot_plot(f"g6_{no}_dot_kamera_{lab.lower().replace('-', '_')}.png",
                 [(s, {k: float(t44(ds, k, "historical_valAP_predictPR")[col]) for k in URUT})
                  for s, ds in [("Set Kamera 1", "t38_primary"), ("Set Kamera 2", "t43_combined")]],
                 f"{lab} pada citra kamera OP3")
    rs = [r for r in baca(SRC["T43s"]) if r["class"] == "macro"]
    lab_set = [("Label penulis", "bhre"), ("Label peninjau kedua", "dipo"), ("Konvensi alternatif", "alternative")]
    for no, col, lab in [("12", "mAP50_95", "mAP50-95"), ("23", "F1", "F1")]:
        dot_plot(f"g6_{no}_dot_kepekaan_{lab.lower().replace('-', '_')}.png",
                 [(n, {k: float(next(r for r in rs if r["model"] == M44[k] and r["label_set"] == ls)[col]) for k in URUT})
                  for n, ls in lab_set], f"{lab} pada 52 frame sampel Set Kamera 2")
    dot_plot("g6_13_dot_jalur_map50_95.png",
             [(f"{s}\nvalidator path" if p == "historical_valAP_predictPR" else f"{s}\npredict path",
               {k: float(t44(ds, k, p)["AP50_95"]) for k in URUT})
              for s, ds in [("Set Kamera 1", "t38_primary"), ("Set Kamera 2", "t43_combined")]
              for p in ("historical_valAP_predictPR", "predict_protocol")],
             "mAP50-95 pada citra kamera OP3")
    box_plot("g6_14_box_precision_test.png", test_per_seed("precision"), "Precision pada TEST")
    box_plot("g6_15_box_recall_test.png", test_per_seed("recall"), "Recall pada TEST")
    box_plot("g6_16_box_f1_test.png", test_per_seed("F1"), "F1 pada TEST")
    box_selisih("g6_17_box_selisih_prf.png", {"Precision": selisih("precision"), "Recall": selisih("recall"),
                                              "F1": selisih("F1")})
    for no, s, ds in [("19", "1", "t38_primary"), ("20", "2", "t43_combined")]:
        dot_plot(f"g6_{no}_dot_prf_set{s}.png",
                 [(n, {k: float(t44(ds, k, "historical_valAP_predictPR")[c]) for k in URUT})
                  for n, c in [("Precision", "precision"), ("Recall", "recall"), ("F1", "F1_D11")]],
                 f"Nilai pada Set Kamera {s}")


def g18() -> None:
    rows = baca(SRC["T11"])
    pilih = {"t": "teacher_fp32", "h": "hybrid_full_seed42", "s": "supervised_seed1337", "m": "kd_seed42"}
    lab = {"t": "Teacher YOLO11n", "h": "KD hibrida penuh (seed 42)", "s": "Supervised (seed 1337)",
           "m": "KD murni (seed 42)"}
    fig, axs = plt.subplots(1, 3, figsize=(LEBAR, 2.4))
    for k in URUT:
        d = sorted((r for r in rows if r["model"] == pilih[k] and float(r["confidence_threshold"]) <= 0.851),
                   key=lambda r: float(r["confidence_threshold"]))
        xs = [float(r["confidence_threshold"]) for r in d]
        for ax, col in zip(axs, ["precision", "recall", "F1"]):
            ax.plot(xs, [float(r[col]) for r in d], "-o", ms=2.2, lw=1.2, color=C[k], label=lab[k])
    for ax, j in zip(axs, ["Precision", "Recall", "F1"]):
        ax.axvline(0.25, ls="--", color="#555555", lw=0.9)
        ax.set_title(j + " VAL")
        ax.set_xlabel("Ambang confidence")
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: koma(v, 1)))
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: koma(v, 2)))
    axs[0].set_ylabel("Nilai (0 sampai 1)")
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, ncol=2, loc="upper center", bbox_to_anchor=(0.5, 1.13), frameon=False, fontsize=8)
    fig.tight_layout()
    simpan(fig, "g6_18_sapuan_confidence.png")


def matriks(nama: str, data: dict[str, list[list[int]]], vmax: int) -> None:
    kol = ["Bola", "Gawang", "Robot", "Terlewat\n(FN)"]
    bar = ["Bola", "Gawang", "Robot", "Latar\n(FP)"]
    fig, axs = plt.subplots(2, 2, figsize=(LEBAR, 5.6))
    for ax, k in zip(axs.flat, URUT):
        m = np.array(data[k], dtype=float)
        tampil = m.copy(); tampil[3, 3] = np.nan
        ax.imshow(tampil, cmap="Blues", vmin=0, vmax=vmax)
        for i in range(4):
            for j in range(4):
                if i == 3 and j == 3:
                    ax.text(j, i, "-", ha="center", va="center", color="#777777")
                    continue
                v = int(m[i, j])
                ax.text(j, i, str(v), ha="center", va="center", fontsize=10, fontweight="bold",
                        color="white" if v > vmax * 0.55 else "#1a1a1a")
        ax.set_xticks(range(4), kol, fontsize=8)
        ax.set_yticks(range(4), bar, fontsize=8)
        ax.set_xlabel("Prediksi model"); ax.set_ylabel("Label acuan")
        ax.set_title(NAMA_PANJANG[k]); ax.grid(False)
        for s in ax.spines.values():
            s.set_visible(True)
    fig.tight_layout()
    simpan(fig, nama)


def g21_22() -> None:
    kode = {"teacher_fp32": "t", "hybrid_full_seed1337": "h", "supervised_seed1337": "s", "kd_seed42": "m"}
    cm1 = {k: [[0] * 4 for _ in range(4)] for k in URUT}
    kls = ["ball", "gawang", "robot", "latar_FP"]
    for r in baca(SRC["CM1"]):
        k = kode[r["model"]]; i = kls.index(r["label_acuan\\prediksi"])
        cm1[k][i] = [int(r["ball"]), int(r["gawang"]), int(r["robot"]), int(r["terlewat_FN"] or 0)]
    matriks("g6_21_confusion_set1.png", cm1, 160)
    cm2 = {k: [[0] * 4 for _ in range(4)] for k in URUT}
    for r in baca(SRC["T43"]):
        if r["split"] != "combined" or r["class"] == "macro":
            continue
        k = kode[r["model"]]; i = kls.index(r["class"])
        assert int(r["TP"]) + int(r["FN"]) == int(r["ground_truth"])  # tidak ada salah kelas
        cm2[k][i][i] = int(r["TP"]); cm2[k][i][3] = int(r["FN"]); cm2[k][3][i] = int(r["FP"])
    matriks("g6_22_confusion_set2.png", cm2, 200)


KODE = {"teacher": "t", "hybrid1337": "h", "sup1337": "s", "kd42": "m"}


def muat_runtime() -> list[dict]:
    t36 = {r["run_id"]: r for r in baca(SRC["T36"])}
    runs = []
    for d in sorted(p for p in LOG24.iterdir() if p.is_dir()):
        rows = [r for r in baca(d / "jendela_runtime.csv") if r["is_warmup"] == "False"]
        t = np.array([int(r["capture_stamp_ns"]) for r in rows])
        lat = np.array([float(r["end_to_end_ms"]) for r in rows])
        cpu = st.mean(float(r["process_cpu_percent"]) for r in rows)
        rss = st.mean(float(r["process_rss_bytes"]) for r in rows) / 2 ** 20
        fps = (len(t) - 1) / ((t[-1] - t[0]) / 1e9)
        ref = t36[d.name]
        for a, b in [(lat.mean(), "latency_mean_ms"), (fps, "fps"), (cpu, "cpu_percent_one_core"), (rss, "rss_mib")]:
            assert abs(a - float(ref[b])) < 1e-6, (d.name, b)
        runs.append(dict(model=next(v for kk, v in KODE.items() if f"eq_{kk}_" in d.name),
                         kond="diam" if rows[0]["condition"] == "servo_idle" else "berjalan",
                         t=(t - t[0]) / 1e9, latf=lat, lat=lat.mean(), fps=fps, cpu16=cpu / N_CPU, rss=rss))
    assert len(runs) == 24
    return runs


def panel_runtime(ax, runs, kunci, judul) -> None:
    for ci, kond in enumerate(["diam", "berjalan"]):
        for i, k in enumerate(URUT):
            v = [r[kunci] for r in runs if r["model"] == k and r["kond"] == kond]
            x = i + (ci - 0.5) * 0.32
            ax.errorbar(x, st.mean(v), yerr=st.stdev(v), fmt="o" if ci == 0 else "s", color=C[k], ms=4.6,
                        capsize=2.6, mfc=C[k] if ci == 0 else "white", mew=1.3)
            ax.scatter([x + 0.08] * 3, v, marker="x", s=10, color="#555555", lw=0.7, zorder=3)
    ax.set_xticks(range(4), ["Teacher", "KD hibrida\npenuh", "Super-\nvised", "KD\nmurni"])
    ax.set_title(judul)
    ax.grid(axis="x", visible=False)
    ax.set_xlim(-0.5, 3.5)
    kisi_kategori(ax, 4, "x")


def legenda_runtime(fig, y=1.05) -> None:
    h = [Line2D([], [], marker="o", ls="", color="#444444", label="Diam (rata-rata ± SD)"),
         Line2D([], [], marker="s", ls="", color="#444444", mfc="white", label="Berjalan (rata-rata ± SD)"),
         Line2D([], [], marker="x", ls="", color="#555555", label="Nilai tiap repetition")]
    fig.legend(handles=h, ncol=3, loc="upper center", bbox_to_anchor=(0.5, y), frameon=False)


def g24(runs) -> None:
    fig, axs = plt.subplots(1, 2, figsize=(LEBAR, 2.9))
    panel_runtime(axs[0], runs, "lat", "Latensi rata-rata (ms)")
    panel_runtime(axs[1], runs, "fps", "FPS efektif (frame/detik)")
    axs[1].axhline(8, ls="--", color="#999999", lw=0.9)
    axs[1].text(3.45, 8.1, "batas KNF-01", ha="right", va="bottom", fontsize=7.5, color="#666666")
    axs[1].set_ylim(7.5, 14.5)
    axs[1].yaxis.set_major_formatter(FuncFormatter(lambda v, _: koma(v, 0)))
    legenda_runtime(fig)
    fig.tight_layout()
    simpan(fig, "g6_24_latensi_fps.png")


def g25(runs) -> None:
    fig, axs = plt.subplots(2, 2, figsize=(LEBAR, 3.4), sharex=True)  # v61: lebih pendek agar muat di halaman
    tepi = np.arange(0, 62, 2)
    for ci, kond in enumerate(["diam", "berjalan"]):
        for k in URUT:
            lat, fps = [], []
            for r in runs:
                if r["model"] != k or r["kond"] != kond:
                    continue
                b = np.digitize(r["t"], tepi) - 1
                lat.append([r["latf"][b == i].mean() if (b == i).any() else np.nan for i in range(30)])
                fps.append([(b == i).sum() / 2.0 for i in range(30)])
            tc = tepi[:-1] + 1
            for ax, arr in zip([axs[0, ci], axs[1, ci]], [np.array(lat), np.array(fps)]):
                ax.plot(tc, np.nanmean(arr, 0), color=C[k], lw=1.1, label=NAMA_PANJANG[k])
                ax.fill_between(tc, np.nanmin(arr, 0), np.nanmax(arr, 0), color=C[k], alpha=0.13, lw=0)
        axs[0, ci].set_title("Robot " + kond)
        axs[1, ci].axhline(8, ls="--", color="#777777", lw=0.9)
        axs[1, ci].text(1, 8.15, "batas KNF-01: 8 FPS", fontsize=7.5, color="#555555")
        axs[1, ci].set_xlabel("Detik sejak frame pertama measurement window")
        axs[1, ci].set_ylim(5, 17)
        axs[0, ci].set_ylim(45, 125)
    axs[0, 0].set_ylabel("Latensi end-to-end (ms)")
    axs[1, 0].set_ylabel("FPS efektif per 2 detik")
    for ax in axs.flat:
        ax.set_xlim(0, 60)
    h, l = axs[0, 0].get_legend_handles_labels()
    fig.legend(h, l, ncol=4, loc="upper center", bbox_to_anchor=(0.5, 1.04), frameon=False)
    fig.tight_layout()
    simpan(fig, "g6_25_runtime_per_waktu.png")


def g26() -> None:
    p = {(r["model"], r["condition"], r["stage"]): float(r["mean_ms"])
         for r in baca(SRC["T45"]) if r["kind"] == "stage_model_condition_pooled"}
    urut = [("teacher", "t"), ("hybrid1337", "h"), ("sup1337", "s"), ("kd42", "m")]
    tahap = [("preprocess_ms", "Prapemrosesan", "#999999"), ("inference_ms", "Inferensi", "#0072B2"),
             ("postprocess_ms", "Pascapemrosesan", "#E69F00"), ("residual_ms", "Sisa", "#CC79A7")]
    lab, y, data = [], [], []
    pos = 0.0
    for kond, nk in (("idle", "diam"), ("walk", "berjalan")):
        for m, k in urut:
            lab.append(f"{NAMA[k]} ({nk})"); y.append(pos); data.append([p[(m, kond, s)] for s, _, _ in tahap])
            pos += 1
        pos += 0.6
    fig, ax = plt.subplots(figsize=(LEBAR, 3.4))
    kiri = np.zeros(len(y))
    for j, (_, nm, w) in enumerate(tahap):
        v = np.array([d[j] for d in data])
        ax.barh(y, v, left=kiri, color=w, label=nm, height=0.7)
        if nm in ("Inferensi", "Sisa"):
            for yi, l, vv in zip(y, kiri, v):
                ax.text(l + vv / 2, yi, koma(vv, 1), ha="center", va="center", fontsize=7.5, color="white")
        kiri += v
    tot = {(m, kond): p[(m, kond, "end_to_end_ms")] for m, _ in urut for kond in ("idle", "walk")}
    for yi, (kond, m) in zip(y, [(c, m) for c in ("idle", "walk") for m, _ in urut]):
        ax.text(kiri[y.index(yi)] + 0.8, yi, koma(tot[(m, kond)], 2) + " ms", va="center", fontsize=8)
    ax.set_yticks(y, lab)
    ax.invert_yaxis()
    ax.set_xlabel("Latensi rata-rata (ms)")
    ax.set_xlim(0, 112)
    ax.grid(axis="y", visible=False)
    ax.legend(ncol=4, loc="upper center", bbox_to_anchor=(0.5, 1.12), frameon=False)
    simpan(fig, "g6_26_latensi_per_tahap.png")


def sumbu_satu_cpu(ax) -> None:
    ax2 = ax.secondary_yaxis("right", functions=(lambda v: v * N_CPU, lambda v: v / N_CPU))
    ax2.set_ylabel("Setara % satu CPU logis", color="#666666")
    ax2.yaxis.set_major_locator(MultipleLocator(400))
    ax2.yaxis.set_major_formatter(FuncFormatter(lambda v, _: koma(v, 0)))
    ax2.tick_params(colors="#666666")


def g27_28(runs) -> None:
    """CPU dan RSS dipisah menjadi dua gambar (satu metrik per gambar)."""
    fig, ax = plt.subplots(figsize=(LEBAR * 0.78, 3.0))
    panel_runtime(ax, runs, "cpu16", "")
    for ci, kond in enumerate(["diam", "berjalan"]):
        for i, k in enumerate(URUT):
            v = st.mean(r["cpu16"] for r in runs if r["model"] == k and r["kond"] == kond)
            ax.text(i + (ci - 0.5) * 0.32, v + 3.5, koma(v, 1), ha="center", va="bottom", rotation=90,
                    fontsize=7.5, color=C[k])
    ax.set_ylim(0, 100)
    ax.yaxis.set_major_locator(MultipleLocator(20))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: koma(v, 0) + "%"))
    ax.set_ylabel("CPU proses (% kapasitas 16 CPU logis)")
    ax.axhline(100, color="#999999", ls="--", lw=0.8)
    sumbu_satu_cpu(ax)
    legenda_runtime(fig, 1.02)
    simpan(fig, "g6_27_cpu.png")

    fig, ax = plt.subplots(figsize=(LEBAR * 0.78, 3.0))
    panel_runtime(ax, runs, "rss", "")
    for ci, kond in enumerate(["diam", "berjalan"]):
        for i, k in enumerate(URUT):
            v = [r["rss"] for r in runs if r["model"] == k and r["kond"] == kond]
            ax.text(i + (ci - 0.5) * 0.32, st.mean(v) + st.stdev(v) + 0.8, koma(st.mean(v), 1), ha="center", va="bottom",
                    rotation=90, fontsize=7.5, color=C[k])
    ax.set_ylabel("RSS (MiB)")
    lo = min(r["rss"] for r in runs); hi = max(r["rss"] for r in runs)
    ax.set_ylim(lo - 4, hi + 9)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: koma(v, 0)))
    legenda_runtime(fig, 1.02)
    simpan(fig, "g6_28_rss.png")


def g28() -> None:
    rp = {(r["model"], r["variant"]): r for r in baca(SRC["T45"]) if r["kind"] == "offline_replay"}
    var = ["tracking", "no_tracking", "cv_one_thread", "no_gmc", "openblas_one"]
    lab = ["Pelacakan\n+ preview", "Tanpa\npelacakan", "OpenCV\n1 thread", "Tanpa\nGMC", "OpenBLAS\n1 thread"]
    fig, axs = plt.subplots(2, 1, figsize=(LEBAR, 5.6), gridspec_kw=dict(hspace=0.55))  # atas-bawah agar huruf tetap besar
    w = 0.36
    for j, (ax, col, judul, d) in enumerate([(axs[0], "cpu_percent_16_cores", "CPU proses (% kapasitas 16 CPU logis)", 1),
                                             (axs[1], "feed_fps", "Laju replay (frame/detik)", 2)]):
        for off, k, m in ((-w / 2, "t", "teacher_fp32"), (w / 2, "h", "hybrid_full_seed1337")):
            v = [float(rp[(m, x)][col]) for x in var]
            b = ax.bar([i + off for i in range(5)], v, w, color=C[k], label=NAMA_PANJANG[k])
            for bb, vv in zip(b, v):
                ax.text(bb.get_x() + bb.get_width() / 2, vv + (1.2 if j == 0 else 0.6), koma(vv, d), ha="center",
                        va="bottom", fontsize=8)
        ax.set_xticks(range(5), [x.replace("\n", " ") for x in lab], fontsize=8.5)
        ax.set_title(judul)
        ax.grid(axis="x", visible=False)
    axs[0].set_ylim(0, 100)
    axs[0].yaxis.set_major_locator(MultipleLocator(20))
    axs[0].yaxis.set_major_formatter(FuncFormatter(lambda v, _: koma(v, 0) + "%"))
    sumbu_satu_cpu(axs[0])
    axs[1].set_ylim(0, 66)
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, ncol=2, loc="upper center", bbox_to_anchor=(0.5, 0.97), frameon=False)
    simpan(fig, "g6_29_replay_cpu.png")


def g29() -> None:
    rows = baca(SRC["T42"])
    n = [float(r["student_map50_95"]) for r in rows if r["teacher_variant"] == "yolo11n"]
    s = [float(r["student_map50_95"]) for r in rows if r["teacher_variant"] == "yolo11s"]
    x = np.arange(3)
    fig, ax = plt.subplots(figsize=(5.4, 2.7))
    for v, col, lab, dx, va in [(n, "#0072B2", "Student dari teacher YOLO11n", -0.05, "bottom"),
                               (s, "#CC79A7", "Student dari teacher YOLO11s", 0.05, "top")]:
        ax.plot(x + dx, v, "o", ms=6.5, color=col, label=lab)
        ax.axhline(np.mean(v), color=col, ls=":", lw=1)
        for xi, vi in zip(x + dx, v):
            ax.text(xi, vi + (0.00007 if va == "bottom" else -0.00007), koma(vi, 4), ha="center", va=va, fontsize=8)
    ax.set_xticks(x, ["Seed 42", "Seed 1337", "Seed 2025"])
    ax.set_xlim(-0.5, 2.5)
    ax.set_ylim(0.7462, 0.7492)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: koma(v, 4)))
    ax.set_ylabel("mAP50-95 VAL student")
    ax.legend(ncol=2, loc="upper center", bbox_to_anchor=(0.5, 1.15), frameon=False)
    ax.grid(axis="x", visible=False)
    simpan(fig, "g6_30_ablasi_teacher.png")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    if any(OUT.glob("g6_*.png")):
        raise FileExistsError(f"Folder {OUT} sudah berisi grafik; hapus terlebih dahulu bila ingin membuat ulang")
    assert next(int(r["value"]) for r in baca(SRC["T15"]) if r["field"] == "logical_cpu_threads") == N_CPU
    runs = muat_runtime()
    g02(); g03(); akurasi(); g18(); g21_22(); g24(runs); g25(runs); g26(); g27_28(runs); g28(); g29()
    masukan = (list(SRC.values()) + sorted(LOG24.glob("*/jendela_runtime.csv"))
               + [ROOT / "runs" / r / "results.csv" for v in RUNS_VAL.values() for r in v])
    manifest = {"dibuat_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "generator": "scripts/build_grafik_naskah_v39.py", "matplotlib": matplotlib.__version__,
                "font": FONT, "dpi": DPI,
                "masukan": {str(p.relative_to(ROOT)).replace("\\", "/"): sha(p) for p in masukan},
                "keluaran": {p.name: sha(p) for p in KELUARAN}}
    (OUT / "manifest_sha256.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Selesai:", len(KELUARAN), "grafik, font", FONT)


if __name__ == "__main__":
    main()
