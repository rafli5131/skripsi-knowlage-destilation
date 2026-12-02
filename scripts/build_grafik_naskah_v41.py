"""Grafik dan tabel perbandingan teacher YOLO11n dan KD hibrida penuh untuk naskah v41 (Subbab 6.7).

Tidak ada pelatihan, evaluasi ulang, atau run robot. Nilai dibaca dari berkas yang sama dengan grafik v39
(dimuat melalui scripts/build_grafik_naskah_v39.py), lalu dicocokkan dengan angka tabel naskah sebelum digambar.

Keluaran ke ``dokumentasi/2026-12-02/grafik-naskah-v41/``:
- ``ringkasan_teacher_kd_hibrida.csv``: isi Tabel 6.23 (nilai teacher, nilai KD hibrida, rasio KD hibrida/teacher)
- ``g6_31_rasio_kd_teacher.png``: dot plot rasio KD hibrida terhadap teacher untuk setiap aspek
- ``g6_32_tradeoff_latensi_map.png``: latensi rata-rata di robot terhadap mAP50-95 TEST checkpoint yang dijalankan
- ``manifest_sha256.json``

Jumlah parameter dan GFLOPs berasal dari ringkasan model Ultralytics yang dilaporkan di Subbab 5 naskah
(student 810.649 parameter dan 2,43 GFLOPs; teacher 2.590.425 parameter dan 6,50 GFLOPs pada masukan 640).

Jalankan dari akar repo:  python scripts/build_grafik_naskah_v41.py
"""

from __future__ import annotations

import csv
import importlib.util
import json
import statistics as st
from decimal import ROUND_HALF_UP, Decimal
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("g39", ROOT / "scripts/build_grafik_naskah_v39.py")
g = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(g)
plt, np, koma, C = g.plt, g.np, g.koma, g.C
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.ticker import FuncFormatter, MultipleLocator  # noqa: E402

OUT = ROOT / "dokumentasi/2026-12-02/grafik-naskah-v41"
g.OUT = OUT
PARAM = {"t": 2_590_425, "h": 810_649}
GFLOPS = {"t": 6.50, "h": 2.43}


def kumpulkan() -> list[dict]:
    """Baris Tabel 6.23: (kelompok, aspek, teacher, KD hibrida, teks teacher, teks KD, arah: +1 makin besar makin baik)."""
    runs = g.muat_runtime()

    def rt(k, kond, kunci):
        v = [r[kunci] for r in runs if r["model"] == k and r["kond"] == kond]
        assert len(v) == 3
        return st.mean(v), st.stdev(v)

    baris = []

    def angka(teks):  # nilai yang tampil di tabel naskah (sebelum tanda ±)
        return Decimal(teks.split(" ± ")[0].replace(".", "").replace(",", "."))

    def tambah(kel, aspek, t, h, tt, th, arah, d=4):
        # rasio dihitung dari angka yang tampil di tabel agar pembaca dapat menghitung ulang
        r = (angka(th) / angka(tt) * 100).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
        baris.append(dict(kelompok=kel, aspek=aspek, teacher=t, kd=h, teks_t=tt, teks_h=th, arah=arah,
                          rasio=float(r), d=d))

    baris_ukuran = [("Jumlah parameter", PARAM, lambda x: f"{x:,}".replace(",", ".")),
                    ("GFLOPs (masukan 640)", GFLOPS, lambda x: koma(x, 2))]
    for aspek, v, f in baris_ukuran:
        tambah("Ukuran model", aspek, v["t"], v["h"], f(v["t"]), f(v["h"]), -1)
    for m, lab in [("mAP50", "mAP50 TEST"), ("mAP50-95", "mAP50-95 TEST"), ("F1", "F1 TEST")]:
        d = g.test_per_seed(m)
        ht, hs = st.mean(d["h"]), st.stdev(d["h"])
        tambah("Akurasi TEST", lab, d["t"][0], ht, koma(d["t"][0], 4), f"{koma(ht, 4)} ± {koma(hs, 4)}", +1)
    for s, ds in [("1", "t38_primary"), ("2", "t43_combined")]:
        t_, h_ = (float(g.t44(ds, k, "predict_protocol")["AP50_95"]) for k in ("t", "h"))
        tambah("Kamera OP3", f"mAP50-95 Set Kamera {s} (predict path)", t_, h_, koma(t_, 4), koma(h_, 4), +1)
    for s, ds in [("1", "t38_primary"), ("2", "t43_combined")]:
        t_, h_ = (float(g.t44(ds, k, "historical_valAP_predictPR")["F1_D11"]) for k in ("t", "h"))
        tambah("Kamera OP3", f"F1 Set Kamera {s}", t_, h_, koma(t_, 4), koma(h_, 4), +1)
    for kond in ("diam", "berjalan"):
        (tm, ts), (hm, hs) = rt("t", kond, "lat"), rt("h", kond, "lat")
        tambah("Runtime OP3", f"Latensi rata-rata {kond} (ms)", tm, hm, f"{koma(tm)} ± {koma(ts)}",
               f"{koma(hm)} ± {koma(hs)}", -1)
    for kond in ("diam", "berjalan"):
        (tm, ts), (hm, hs) = rt("t", kond, "fps"), rt("h", kond, "fps")
        tambah("Runtime OP3", f"FPS efektif {kond}", tm, hm, f"{koma(tm)} ± {koma(ts)}", f"{koma(hm)} ± {koma(hs)}", +1)
    for kond in ("diam", "berjalan"):
        (tm, ts), (hm, hs) = rt("t", kond, "cpu16"), rt("h", kond, "cpu16")
        tambah("Sumber daya OP3", f"CPU proses {kond} (% kapasitas 16 CPU logis)", tm, hm, f"{koma(tm)} ± {koma(ts)}",
               f"{koma(hm)} ± {koma(hs)}", -1)
    for kond in ("diam", "berjalan"):
        (tm, ts), (hm, hs) = rt("t", kond, "rss"), rt("h", kond, "rss")
        tambah("Sumber daya OP3", f"RSS {kond} (MiB)", tm, hm, f"{koma(tm)} ± {koma(ts)}", f"{koma(hm)} ± {koma(hs)}", -1)

    # angka yang sama sudah ada di tabel naskah (Tabel 6.3, 6.9, 6.10, 6.14, 6.15, 6.17, 6.20)
    harap = {"mAP50 TEST": ("0,9642", "0,9583 ± 0,0008"), "mAP50-95 TEST": ("0,7800", "0,7469 ± 0,0022"),
             "F1 TEST": ("0,9290", "0,9071 ± 0,0017"),
             "mAP50-95 Set Kamera 1 (predict path)": ("0,5041", "0,4307"),
             "mAP50-95 Set Kamera 2 (predict path)": ("0,5473", "0,8900"),
             "F1 Set Kamera 1": ("0,7651", "0,6146"), "F1 Set Kamera 2": ("0,6616", "0,9950"),
             "Latensi rata-rata diam (ms)": ("96,24 ± 3,60", "64,70 ± 1,92"),
             "Latensi rata-rata berjalan (ms)": ("95,85 ± 1,27", "71,47 ± 2,98"),
             "FPS efektif diam": ("9,88 ± 0,31", "13,60 ± 0,35"), "FPS efektif berjalan": ("9,87 ± 0,17", "12,54 ± 0,38"),
             "CPU proses diam (% kapasitas 16 CPU logis)": ("83,68 ± 0,60", "81,62 ± 0,31"),
             "CPU proses berjalan (% kapasitas 16 CPU logis)": ("83,35 ± 0,26", "81,49 ± 0,24"),
             "RSS diam (MiB)": ("370,58 ± 1,29", "358,87 ± 1,24"), "RSS berjalan (MiB)": ("372,42 ± 5,11", "356,31 ± 2,09")}
    for b in baris:
        if b["aspek"] in harap:
            assert (b["teks_t"], b["teks_h"]) == harap[b["aspek"]], (b["aspek"], b["teks_t"], b["teks_h"])
    assert sum(b["aspek"] in harap for b in baris) == len(harap)
    return baris, runs


def g31(baris) -> None:
    n = len(baris)
    fig, ax = plt.subplots(figsize=(g.LEBAR, 0.33 * n + 1.1))
    y = []
    pos, kel_lama, label_kel = 0.0, None, []
    for b in baris:
        if b["kelompok"] != kel_lama:
            if kel_lama is not None:
                pos += 0.6
            label_kel.append((pos, b["kelompok"]))
            kel_lama = b["kelompok"]
        y.append(pos)
        pos += 1
    ax.axvline(100, color="#555555", lw=1.0, zorder=1)
    for yi, b in zip(y, baris):
        untung = (b["rasio"] < 100) if b["arah"] < 0 else (b["rasio"] > 100)
        warna = C["h"] if untung else C["t"]
        ax.plot([100, b["rasio"]], [yi, yi], color=warna, lw=1.4, alpha=0.55, zorder=2)
        ax.scatter([b["rasio"]], [yi], s=46, color=warna, zorder=3, edgecolor="white", lw=0.7)
        ax.annotate(koma(b["rasio"], 1) + "%", (b["rasio"], yi), xytext=(7 if b["rasio"] >= 100 else -7, 0),
                    textcoords="offset points", ha="left" if b["rasio"] >= 100 else "right", va="center",
                    fontsize=8.5, color=warna, fontweight="bold")
    lab = [b["aspek"].replace(" (predict path)", ", predict path").replace(" (% kapasitas 16 CPU logis)", "")
           .replace(" (ms)", "").replace(" (MiB)", "").replace(" (masukan 640)", "") for b in baris]
    ax.set_yticks(y, lab, fontsize=8.5)
    for yk, k in label_kel:
        ax.text(0.01, yk - 0.62, k, transform=ax.get_yaxis_transform(), ha="left", va="bottom", fontsize=8.5,
                fontweight="bold", color="#333333")
    ax.invert_yaxis()
    ax.set_xlim(15, 185)
    ax.xaxis.set_major_locator(MultipleLocator(25))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: koma(v, 0) + "%"))
    ax.set_xlabel("Nilai KD hibrida penuh dibagi nilai teacher YOLO11n")
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    ax.grid(axis="y", visible=False)
    h = [Line2D([], [], marker="o", ls="", color=C["h"], label="Menguntungkan KD hibrida penuh"),
         Line2D([], [], marker="o", ls="", color=C["t"], label="Menguntungkan teacher")]
    fig.legend(handles=h, ncol=2, loc="upper center", bbox_to_anchor=(0.55, 1.0), frameon=False)
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    g.simpan(fig, "g6_31_rasio_kd_teacher.png")


def g32(runs) -> None:
    # mAP50-95 TEST checkpoint yang dijalankan di robot (Tabel D.1)
    per_model = g.baca(g.SRC["per_model"])
    ck = {"h": ("hybrid_full", "1337"), "s": ("supervised", "1337"), "m": ("kd", "42")}
    y = {"t": float(g.baca(g.SRC["teacher"])[0]["resmi_mAP50-95"])}
    for k, (kel, seed) in ck.items():
        y[k] = float(next(r for r in per_model if r["kelompok"] == kel and r["model"].endswith("seed" + seed))["resmi_mAP50-95"])
    assert (koma(y["t"], 4), koma(y["h"], 4), koma(y["s"], 4), koma(y["m"], 4)) == ("0,7800", "0,7468", "0,7265", "0,6744"), y
    fig, ax = plt.subplots(figsize=(g.LEBAR, 3.6))
    for k in g.URUT:
        utama = k in ("t", "h")
        for kond, mk in (("diam", "o"), ("berjalan", "s")):
            v = [r["lat"] for r in runs if r["model"] == k and r["kond"] == kond]
            ax.errorbar(st.mean(v), y[k], xerr=st.stdev(v), fmt=mk, color=C[k], ms=8 if utama else 5.5,
                        mfc=C[k] if kond == "diam" else "white", mew=1.5, capsize=3, alpha=1 if utama else 0.45,
                        zorder=3 if utama else 2)
        xs = [st.mean([r["lat"] for r in runs if r["model"] == k and r["kond"] == kd]) for kd in ("diam", "berjalan")]
        ax.plot(xs, [y[k]] * 2, color=C[k], lw=1.2 if utama else 0.8, alpha=0.8 if utama else 0.35, zorder=1)
        ax.annotate(g.NAMA_PANJANG[k] + (" (seed 1337)" if k == "h" else ""), (st.mean(xs), y[k]), xytext=(0, 9),
                    textcoords="offset points", ha="center", va="bottom", fontsize=9 if utama else 8, color=C[k],
                    fontweight="bold" if utama else "normal", alpha=1 if utama else 0.7)
    ax.set_xlim(58, 128)
    ax.set_ylim(0.66, 0.80)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: koma(v, 2)))
    ax.set_xlabel("Latensi rata-rata di OP3 (ms), rata-rata ± SD tiga repetition")
    ax.set_ylabel("mAP50-95 pada TEST")
    h = [Line2D([], [], marker="o", ls="", color="#444444", label="Diam"),
         Line2D([], [], marker="s", ls="", color="#444444", mfc="white", label="Berjalan")]
    ax.legend(handles=h, loc="lower right", frameon=False, title="Kondisi robot", title_fontsize=8.5)
    ax.text(59, 0.797, "↑ lebih akurat", fontsize=8, color="#666666", va="top")
    ax.text(59, 0.663, "← lebih cepat", fontsize=8, color="#666666", ha="left", va="bottom")
    g.simpan(fig, "g6_32_tradeoff_latensi_map.png")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    if any(OUT.glob("g6_*.png")):
        raise FileExistsError(f"Folder {OUT} sudah berisi grafik; pindahkan terlebih dahulu bila ingin membuat ulang")
    baris, runs = kumpulkan()
    with (OUT / "ringkasan_teacher_kd_hibrida.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["kelompok", "aspek", "teacher", "kd_hibrida_penuh", "rasio_kd_terhadap_teacher_persen",
                    "arah_lebih_baik"])
        for b in baris:
            w.writerow([b["kelompok"], b["aspek"], b["teks_t"], b["teks_h"], f"{b['rasio']:.1f}",
                        "lebih besar" if b["arah"] > 0 else "lebih kecil"])
    g31(baris)
    g32(runs)
    masukan = list(g.SRC.values()) + sorted(g.LOG24.glob("*/jendela_runtime.csv"))
    manifest = {"dibuat_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "generator": "scripts/build_grafik_naskah_v41.py", "dpi": g.DPI, "font": g.FONT,
                "masukan": {str(p.relative_to(ROOT)).replace("\\", "/"): g.sha(p) for p in masukan},
                "keluaran": {p.name: g.sha(p) for p in g.KELUARAN + [OUT / "ringkasan_teacher_kd_hibrida.csv"]}}
    (OUT / "manifest_sha256.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for b in baris:
        print(f"{b['aspek']:<48} {b['teks_t']:>16} {b['teks_h']:>18} {b['rasio']:7.1f}%")


if __name__ == "__main__":
    main()
