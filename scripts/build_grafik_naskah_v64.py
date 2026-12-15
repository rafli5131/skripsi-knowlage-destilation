"""Gambar 6.3 naskah v64: kurva mAP50, mAP50-95, dan F1 VAL per epoch tiga metode student.

Perubahan dari v61 (masukan penulis): legenda dipindah ke luar area grafik (satu baris di atas ketiga panel),
gambar sedikit lebih tinggi, garis lebih tebal, dan berkas 600 dpi disisipkan ke naskah tanpa diperkecil.
Data dan cara hitung sama dengan ``build_grafik_naskah_v61.py`` (rerata tiga seed, pita = rentang min-maks).

Keluaran: ``dokumentasi/2026-12-15/grafik-naskah-v64/g6_03_val_per_epoch.png`` dan ``manifest_sha256.json``.
Jalankan dari akar repo:  python scripts/build_grafik_naskah_v64.py
"""

from __future__ import annotations

import json
from datetime import datetime, timezone

import numpy as np

import build_grafik_naskah_v61 as g

g.OUT = g.ROOT / "dokumentasi/2026-12-15/grafik-naskah-v64"


def g03() -> None:
    met = [("metrics/mAP50(B)", "mAP50"), ("metrics/mAP50-95(B)", "mAP50-95"), ("F1", "F1")]
    fig, axs = g.plt.subplots(1, 3, figsize=(g.LEBAR, 2.45))
    for k, lst in g.RUNS_VAL.items():
        dfs = []
        for r in lst:
            rows = [{kk.strip(): vv for kk, vv in x.items()} for x in g.baca(g.ROOT / "runs" / r / "results.csv")]
            for x in rows:
                p, rc = float(x["metrics/precision(B)"]), float(x["metrics/recall(B)"])
                x["F1"] = 2 * p * rc / (p + rc)
            dfs.append(rows)
        for ax, (col, _) in zip(axs, met):
            arr = np.array([[float(x[col]) for x in d] for d in dfs])
            ep = np.array([int(float(x["epoch"])) for x in dfs[0]])
            ax.plot(ep, arr.mean(0), color=g.C[k], lw=1.5, label=g.NAMA_PANJANG[k])
            ax.fill_between(ep, arr.min(0), arr.max(0), color=g.C[k], alpha=0.18, lw=0)
    for ax, (_, judul) in zip(axs, met):
        ax.set_title(judul + " VAL")
        ax.set_xlabel("Epoch")
        ax.set_xlim(1, 100)
        ax.set_ylim(0.0, 1.0)
        ax.yaxis.set_major_formatter(g.FuncFormatter(lambda v, _: g.koma(v, 1)))
    axs[0].set_ylabel("Nilai (0 sampai 1)")
    garis, label = axs[0].get_legend_handles_labels()
    fig.legend(garis, label, loc="upper center", ncol=3, frameon=False, bbox_to_anchor=(0.5, 1.0),
               handlelength=2.2, columnspacing=2.0)
    fig.tight_layout(rect=(0, 0, 1, 0.89))
    g.simpan(fig, "g6_03_val_per_epoch.png")


def main() -> None:
    g.OUT.mkdir(parents=True, exist_ok=True)
    if any(g.OUT.glob("g6_*.png")):
        raise FileExistsError(f"Folder {g.OUT} sudah berisi grafik")
    g03()
    masukan = [g.ROOT / "runs" / r / "results.csv" for v in g.RUNS_VAL.values() for r in v]
    manifest = {"dibuat_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "generator": "scripts/build_grafik_naskah_v64.py", "matplotlib": g.matplotlib.__version__,
                "font": g.FONT, "dpi": g.DPI,
                "masukan": {str(p.relative_to(g.ROOT)).replace("\\", "/"): g.sha(p) for p in masukan},
                "keluaran": {p.name: g.sha(p) for p in g.KELUARAN}}
    (g.OUT / "manifest_sha256.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
                                                encoding="utf-8")


if __name__ == "__main__":
    main()
