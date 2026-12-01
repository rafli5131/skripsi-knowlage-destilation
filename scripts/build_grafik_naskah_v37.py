"""Grafik naskah skripsi v37: box plot pengganti grafik batang dan grafik CPU berskala 0 sampai 100 persen.

Hanya membaca berkas yang sudah ada di repo; tidak melatih, mengevaluasi ulang, atau menjalankan robot.

Gambar yang dibuat (nomor mengikuti naskah v36/v37):

- Gambar 6.4, 6.5, 6.11, 6.12, 6.13 ``boxplot_test_<metrik>_naskah.png``: box plot satu metrik per gambar
  (mAP50, mAP50-95, precision, recall, F1 pada TEST). Desain, data, dan rentang sumbu sama dengan box plot deck
  progres 30 November (``scripts/build_boxplot_per_metrik_20261130.py``); fungsi gambarnya dipakai langsung.
  Perbedaannya hanya nama model mengikuti naskah ("KD hibrida") dan latar putih untuk cetak.
- Gambar 6.23 ``g620_cpu_rss_skala_100.png``: CPU proses dalam persen kapasitas 16 CPU logis (0 sampai 100%)
  dan RSS, dari 24 run live.
- Gambar 6.24 ``g621_replay_cpu_skala_100.png``: CPU replay offline dalam persen kapasitas 16 CPU logis.

Cara membaca box plot: setiap kotak berisi tiga nilai seed (42, 1337, 2025). Dengan tiga nilai, kumis adalah
nilai terendah sampai tertinggi, garis tebal adalah median (nilai seed tengah), dan tepi kotak adalah kuartil 1
dan 3 hasil interpolasi linear. Titik kecil di bawah kotak adalah nilai tiap seed, belah ketupat adalah teacher
(satu checkpoint), dan angka di kanan adalah rata-rata tiga seed (sama dengan tabel naskah).

Konversi CPU: psutil ``Process.cpu_percent()`` menjumlahkan pemakaian semua thread proses, sehingga 100% berarti
setara satu CPU logis penuh dan nilainya dapat melebihi 100% (dokumentasi psutil). Komputer onboard OP3 memiliki
16 CPU logis (``psutil.cpu_count(logical=True)``, tabel T15), sehingga batas atasnya 1.600%. Nilai dinormalkan
menjadi persen kapasitas total dengan membagi 16: 1.300% / 16 = 81,25%.

Keluaran ke ``dokumentasi/2026-12-01/grafik-naskah-v37/``: tujuh PNG, ``cpu_ternormalisasi_16_cpu_logis.csv``,
``cpu_ringkasan_16_cpu_logis.csv``, dan ``manifest_sha256.json``. Berkas yang sudah ada tidak ditimpa.

Jalankan dari akar repo:  python scripts/build_grafik_naskah_v37.py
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
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.ticker import FuncFormatter, MultipleLocator  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dokumentasi/2026-12-01/grafik-naskah-v37"
LAB = ROOT / "analisis_performa/lab_server"
TAB = ROOT / "analisis_performa/tabel"
SRC = {
    "per_model": LAB / "verifikasi_jalur_test_20261113/ringkasan_per_model.csv",
    "per_kelompok": LAB / "verifikasi_jalur_test_20261113/ringkasan_per_kelompok.csv",
    "T05": TAB / "T05_akurasi_test_keseluruhan.csv",
    "T15": TAB / "T15_lingkungan_uji_op3.csv",
    "T36": TAB / "T36_runtime_live_setara_per_run.csv",
    "T37": TAB / "T37_runtime_live_setara_ringkasan.csv",
    "T45": TAB / "T45_rincian_latensi_dan_cpu_op3.csv",
}
LOG24 = ROOT / "bukti_kebutuhan/log/run_live_24"
N_CPU_LOGIS = 16

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8, "axes.titlesize": 8.5, "axes.labelsize": 8,
    "legend.fontsize": 7.5, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
    "grid.color": "#dddddd", "grid.linewidth": 0.6, "axes.axisbelow": True,
    "savefig.dpi": 300, "savefig.bbox": "tight", "savefig.pad_inches": 0.08,
})
C = {"t": "#E69F00", "h": "#009E73", "s": "#0072B2", "m": "#D55E00"}
NAMA = {"t": "Teacher YOLO11n", "h": "KD hibrida penuh", "s": "Supervised", "m": "KD murni"}
PENDEK = {"t": "Teacher", "h": "KD hibrida", "s": "Supervised", "m": "KD murni"}
URUT = ["t", "h", "s", "m"]
HORIZONTAL = ({"orientation": "horizontal"} if tuple(int(x) for x in matplotlib.__version__.split(".")[:2]) >= (3, 10)
              else {"vert": False})


def koma(x: float, d: int = 2, tanda: bool = False) -> str:
    s = f"{x:,.{d}f}".replace(",", "_").replace(".", ",").replace("_", ".")
    return ("+" + s) if tanda and x > 0 else s


def fmt(d: int) -> FuncFormatter:
    return FuncFormatter(lambda v, _: koma(v, d))


def baca(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def simpan(fig, nama: str) -> Path:
    path = OUT / nama
    fig.savefig(path)
    plt.close(fig)
    print("ok", nama)
    return path


# ---------------------------------------------------------------- data runtime dan CPU
KODE = {"teacher": "t", "hybrid1337": "h", "sup1337": "s", "kd42": "m"}
KONDISI = {"servo_idle": "diam", "walking": "berjalan"}


def jumlah_cpu_logis() -> int:
    r = next(r for r in baca(SRC["T15"]) if r["field"] == "logical_cpu_threads")
    n = int(r["value"])
    assert n == N_CPU_LOGIS, n
    return n


def muat_runtime() -> list[dict]:
    """Rata-rata CPU dan RSS per run dari log per frame, dicocokkan dengan T36 sebelum dipakai."""
    t36 = {r["run_id"]: r for r in baca(SRC["T36"])}
    runs = []
    for d in sorted(p for p in LOG24.iterdir() if p.is_dir()):
        rows = [r for r in baca(d / "jendela_runtime.csv") if r["is_warmup"] == "False"]
        kunci = next(v for k, v in KODE.items() if f"eq_{k}_" in d.name)
        cpu = statistics.mean(float(r["process_cpu_percent"]) for r in rows)
        rss = statistics.mean(float(r["process_rss_bytes"]) for r in rows) / 2 ** 20
        ref = t36[d.name]
        assert abs(cpu - float(ref["cpu_percent_one_core"])) < 1e-6, d.name
        assert abs(cpu / N_CPU_LOGIS - float(ref["cpu_percent_16_cores"])) < 1e-6, d.name
        assert abs(rss - float(ref["rss_mib"])) < 1e-6, d.name
        runs.append(dict(run_id=d.name, model=kunci, kondisi=KONDISI[rows[0]["condition"]],
                         repetition=int(ref["ulangan"]), frames=len(rows), cpu_satu=cpu,
                         cpu_16=cpu / N_CPU_LOGIS, cpu_maks_frame=max(float(r["process_cpu_percent"]) for r in rows),
                         rss=rss))
    assert len(runs) == 24
    return runs


def tulis_csv_cpu(runs: list[dict]) -> list[Path]:
    p1 = OUT / "cpu_ternormalisasi_16_cpu_logis.csv"
    with p1.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["run_id", "model", "kondisi", "repetition", "frame", "cpu_persen_satu_cpu_logis",
                    "cpu_persen_kapasitas_16_cpu_logis", "setara_cpu_logis_penuh", "cpu_maks_per_frame_satu_cpu_logis",
                    "rss_mib"])
        for r in sorted(runs, key=lambda r: (URUT.index(r["model"]), r["kondisi"], r["repetition"])):
            w.writerow([r["run_id"], PENDEK[r["model"]], r["kondisi"], r["repetition"], r["frames"],
                        f"{r['cpu_satu']:.4f}", f"{r['cpu_16']:.4f}", f"{r['cpu_satu'] / 100:.4f}",
                        f"{r['cpu_maks_frame']:.1f}", f"{r['rss']:.4f}"])
    p2 = OUT / "cpu_ringkasan_16_cpu_logis.csv"
    t37 = {(r["model"], r["condition"]): r for r in baca(SRC["T37"])}
    balik = {v: k for k, v in KODE.items()}
    with p2.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["model", "kondisi", "n_run", "cpu_satu_cpu_logis_rata", "cpu_satu_cpu_logis_sd",
                    "cpu_16_cpu_logis_rata", "cpu_16_cpu_logis_sd", "setara_cpu_logis_penuh", "rss_mib_rata",
                    "rss_mib_sd"])
        for k in URUT:
            for kond, kode_t37 in (("diam", "idle"), ("berjalan", "walk")):
                v = [r for r in runs if r["model"] == k and r["kondisi"] == kond]
                c1 = [r["cpu_satu"] for r in v]
                c16 = [r["cpu_16"] for r in v]
                rs = [r["rss"] for r in v]
                ref = t37[(balik[k], kode_t37)]
                assert abs(statistics.mean(c1) - float(ref["cpu_percent_one_core_mean"])) < 1e-6
                assert abs(statistics.stdev(c1) - float(ref["cpu_percent_one_core_sd_sample"])) < 1e-6
                w.writerow([PENDEK[k], kond, len(v), f"{statistics.mean(c1):.4f}", f"{statistics.stdev(c1):.4f}",
                            f"{statistics.mean(c16):.4f}", f"{statistics.stdev(c16):.4f}",
                            f"{statistics.mean(c1) / 100:.2f}", f"{statistics.mean(rs):.4f}",
                            f"{statistics.stdev(rs):.4f}"])
    return [p1, p2]


def sumbu_kanan_satu_cpu(ax) -> None:
    """Sumbu kanan: nilai yang sama dalam persen satu CPU logis (0 sampai 1.600%)."""
    ax2 = ax.secondary_yaxis("right", functions=(lambda v: v * N_CPU_LOGIS, lambda v: v / N_CPU_LOGIS))
    ax2.set_ylabel("Setara % satu CPU logis", color="#666666")
    ax2.yaxis.set_major_locator(MultipleLocator(400))
    ax2.yaxis.set_major_formatter(fmt(0))
    ax2.tick_params(colors="#666666")


def g620(runs: list[dict]) -> Path:
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.9), gridspec_kw=dict(wspace=0.55))
    for ax, kunci, judul in [(axs[0], "cpu_16", "CPU proses (% kapasitas 16 CPU logis)"), (axs[1], "rss", "RSS (MiB)")]:
        for ci, kond in enumerate(["diam", "berjalan"]):
            for i, k in enumerate(URUT):
                v = [r[kunci] for r in runs if r["model"] == k and r["kondisi"] == kond]
                x = i + (ci - 0.5) * 0.32
                ax.errorbar(x, statistics.mean(v), yerr=statistics.stdev(v), fmt="o" if ci == 0 else "s", color=C[k],
                            ms=4.2, capsize=2.5, mfc=C[k] if ci == 0 else "white", mew=1.3)
                ax.scatter([x + 0.07] * 3, v, marker="x", s=8, color="#555555", lw=0.7, zorder=3)
        ax.set_xticks(range(4), ["Teacher", "KD\nhibrida", "Super-\nvised", "KD\nmurni"])
        ax.set_title(judul)
        ax.grid(axis="x", visible=False)
    for ci, kond in enumerate(["diam", "berjalan"]):  # angka rata-rata di atas setiap titik CPU
        for i, k in enumerate(URUT):
            v = statistics.mean(r["cpu_16"] for r in runs if r["model"] == k and r["kondisi"] == kond)
            axs[0].text(i + (ci - 0.5) * 0.32, v + 3.5, koma(v, 1), ha="center", va="bottom", rotation=90,
                        fontsize=6, color=C[k])
    axs[0].set_ylim(0, 100)
    axs[0].yaxis.set_major_locator(MultipleLocator(20))
    axs[0].yaxis.set_major_formatter(FuncFormatter(lambda v, _: koma(v, 0) + "%"))
    axs[0].axhline(100, color="#999999", ls="--", lw=0.8)
    sumbu_kanan_satu_cpu(axs[0])
    axs[1].yaxis.set_major_formatter(fmt(0))
    hl = [Line2D([], [], marker="o", ls="", color="#444444", label="Diam (rata-rata ± SD)"),
          Line2D([], [], marker="s", ls="", color="#444444", mfc="white", label="Berjalan (rata-rata ± SD)"),
          Line2D([], [], marker="x", ls="", color="#555555", label="Nilai tiap $\\it{repetition}$")]
    fig.legend(handles=hl, ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.04), frameon=False)
    fig.tight_layout()
    return simpan(fig, "g620_cpu_rss_skala_100.png")


def muat_replay() -> dict[str, dict[str, tuple[float, float, float]]]:
    out: dict[str, dict[str, tuple[float, float, float]]] = {"t": {}, "h": {}}
    kode = {"teacher_fp32": "t", "hybrid_full_seed1337": "h"}
    for r in baca(SRC["T45"]):
        if r["kind"] != "offline_replay":
            continue
        c1, c16 = float(r["cpu_percent_one_core"]), float(r["cpu_percent_16_cores"])
        assert abs(c1 / N_CPU_LOGIS - c16) < 1e-6
        out[kode[r["model"]]][r["variant"]] = (c1, c16, float(r["feed_fps"]))
    return out


def g621() -> Path:
    data = muat_replay()
    var = ["tracking", "no_tracking", "cv_one_thread", "no_gmc", "openblas_one"]
    lab = ["Pelacakan\n+ preview", "Tanpa\npelacakan", "OpenCV\n1 thread", "Tanpa\nGMC", "OpenBLAS\n1 thread"]
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.0), gridspec_kw=dict(wspace=0.5))
    w = 0.36
    for j, (ax, idx, judul, d) in enumerate([(axs[0], 1, "CPU proses (% kapasitas 16 CPU logis)", 1),
                                             (axs[1], 2, "Laju replay (frame/detik)", 2)]):
        for off, k in ((-w / 2, "t"), (w / 2, "h")):
            v = [data[k][x][idx] for x in var]
            b = ax.bar([i + off for i in range(5)], v, w, color=C[k], label=NAMA[k])
            for bb, vv in zip(b, v):
                ax.text(bb.get_x() + bb.get_width() / 2, vv + (1.2 if j == 0 else 0.6), koma(vv, d), ha="center",
                        va="bottom", rotation=90, fontsize=6)
        ax.set_xticks(range(5), lab, fontsize=5.7)
        ax.set_title(judul)
        ax.grid(axis="x", visible=False)
    axs[0].set_ylim(0, 100)
    axs[0].yaxis.set_major_locator(MultipleLocator(20))
    axs[0].yaxis.set_major_formatter(FuncFormatter(lambda v, _: koma(v, 0) + "%"))
    sumbu_kanan_satu_cpu(axs[0])
    axs[1].set_ylim(0, 66)
    axs[1].yaxis.set_major_formatter(fmt(0))
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, ncol=2, loc="upper center", bbox_to_anchor=(0.5, 1.05), frameon=False)
    fig.tight_layout()
    return simpan(fig, "g621_replay_cpu_skala_100.png")


def boxplot_slide() -> list[Path]:
    """Lima box plot satu metrik memakai fungsi gambar deck progres 30 November apa adanya."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("slide", ROOT / "scripts/build_boxplot_per_metrik_20261130.py")
    slide = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(slide)
    slide.OUT = OUT
    slide.SURFACE = "#ffffff"
    slide.MODELS = [(k, {"KD Hybrid": "KD hibrida"}.get(lab, lab), hue, g, m) for k, lab, hue, g, m in slide.MODELS]
    rc = dict(plt.rcParams)
    plt.rcParams["font.family"] = "DejaVu Sans"
    out = []
    for nama, *arg in slide.FIGURES:
        p = slide.draw(nama.replace("_empat_model_id.png", "_naskah.png"), *arg)
        out.append(p)
        print("ok", p.name)
    plt.rcParams.update(rc)
    return out


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    nama = ["boxplot_test_map50_naskah.png", "boxplot_test_map50_95_naskah.png", "boxplot_test_precision_naskah.png",
            "boxplot_test_recall_naskah.png", "boxplot_test_f1_naskah.png", "g620_cpu_rss_skala_100.png",
            "g621_replay_cpu_skala_100.png", "cpu_ternormalisasi_16_cpu_logis.csv", "cpu_ringkasan_16_cpu_logis.csv",
            "manifest_sha256.json"]
    ada = [n for n in nama if (OUT / n).exists()]
    if ada:
        raise FileExistsError(f"Tidak menimpa berkas yang sudah ada: {ada}")
    jumlah_cpu_logis()
    runs = muat_runtime()
    keluaran = boxplot_slide() + [g620(runs), g621()] + tulis_csv_cpu(runs)
    masukan = (list(SRC.values()) + [ROOT / "scripts/build_boxplot_per_metrik_20261130.py"]
               + sorted(LOG24.glob("*/jendela_runtime.csv")))
    manifest = {
        "dibuat_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "generator": "scripts/build_grafik_naskah_v37.py",
        "matplotlib": matplotlib.__version__,
        "n_cpu_logis": N_CPU_LOGIS,
        "masukan": {str(p.relative_to(ROOT)).replace("\\", "/"): sha(p) for p in masukan},
        "keluaran": {p.name: sha(p) for p in keluaran},
    }
    (OUT / "manifest_sha256.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
                                             encoding="utf-8")
    print("Selesai:", len(keluaran), "berkas")


if __name__ == "__main__":
    main()
