"""Periksa ulang setiap angka pada tabel hasil naskah skripsi terhadap berkas data di repo.

Skrip ini membaca salinan Markdown naskah di ``laporan/draf-7-bab`` (Bab 6 dan Lampiran), lalu menghitung ulang
nilai setiap sel angka dari berkas sumbernya di repo dengan pembulatan yang sama seperti naskah. Hasilnya adalah
daftar sel beserta nilai naskah, nilai hasil hitung ulang, berkas, kolom, dan status cocok atau tidak cocok.
Selain tabel, skrip juga menghitung ulang angka turunan pada teks (rasio, persentase, selisih) dan mencocokkan
log per frame 24 run dengan tabel T36.

Tidak ada pelatihan, evaluasi ulang model, atau run robot. Hanya membaca CSV dan JSON yang sudah ada.

Keluaran ke ``dokumentasi/2026-12-01/jejak-angka-naskah/``:
``hasil_cek_tabel.csv`` (per sel), ``hasil_cek_turunan.csv`` (angka turunan pada teks), dan ``RINGKASAN.md``.
Berkas lama di folder itu ditimpa karena isinya selalu dapat dibuat ulang dari naskah dan data.

Jalankan dari akar repo:  python scripts/cek_angka_naskah.py
Kode keluar 1 bila ada sel yang tidak cocok.
"""

from __future__ import annotations

import csv
import re
import statistics
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NASKAH = ROOT / "laporan/draf-7-bab"
OUT = ROOT / "dokumentasi/2026-12-01/jejak-angka-naskah"
TAB = "analisis_performa/tabel/"
LAB = "analisis_performa/lab_server/"
PER_MODEL = LAB + "verifikasi_jalur_test_20261113/ringkasan_per_model.csv"
PER_KELOMPOK = LAB + "verifikasi_jalur_test_20261113/ringkasan_per_kelompok.csv"
TEACHER = LAB + "verifikasi_jalur_test_20261116_teacher/ringkasan_per_model.csv"
LOG24 = "bukti_kebutuhan/log/run_live_24/"
CM_SET1 = "dokumentasi/model/gabungan/confusion_matrix_empat_model_jumlah.csv"
N_CPU_LOGIS = 16


# ---------------------------------------------------------------- utilitas
def baca(rel: str) -> list[dict[str, str]]:
    with (ROOT / rel).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def f(x: float, d: int, tanda: bool = False) -> str:
    s = f"{x:,.{d}f}".replace(",", "_").replace(".", ",").replace("_", ".")
    if s.startswith("-") and not any(c in "123456789" for c in s):
        s = s[1:]  # nol negatif hasil pembulatan ditulis tanpa tanda (naskah v51)
    nol = not any(c in "123456789" for c in s)
    return ("+" + s) if tanda and not s.startswith("-") and not nol else s


def pm(v: list[float], d: int, tanda: bool = False) -> str:
    return f"{f(statistics.mean(v), d, tanda)} ± {f(statistics.stdev(v), d)}"


def bersih(s: str) -> str:
    s = re.sub(r"<[^>]+>", " ", s)
    s = s.replace("**", "").replace("*", "").replace("\\-", "-").replace("\\", "")
    return re.sub(r"\s+", " ", s).strip()


class _Html(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows, self.cur, self.cell, self.in_cell = [], None, [], False

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.cur = []
        elif tag in ("td", "th"):
            self.in_cell, self.cell = True, []

    def handle_endtag(self, tag):
        if tag in ("td", "th"):
            self.cur.append(bersih(" ".join(self.cell)))
            self.in_cell = False
        elif tag == "tr":
            self.rows.append(self.cur)

    def handle_data(self, data):
        if self.in_cell:
            self.cell.append(data)


def nomor_kini(nomor: str) -> str:
    """Nomor tabel di skrip ini mengikuti naskah v37 sampai v45. Sejak v46, Tabel 6.6 dan 6.8 pindah ke Lampiran F
    (Tabel F.1 dan F.2), Tabel 6.7 menjadi 6.6, dan Tabel 6.9 sampai 6.23 bergeser dua nomor. Sejak v50, Tabel 6.3
    baru (epoch terbaik) disisipkan sehingga Tabel 6.3 ke atas versi v46 bergeser satu nomor. Sejak v60, subbab
    pengujian tambahan pindah ke Lampiran G, sehingga Tabel 6.21 versi v58 menjadi Tabel G.1 dan Tabel 6.22 menjadi 6.21.
    Nomor berawalan "=" sudah memakai penomoran naskah terkini dan tidak dipetakan."""
    if nomor.startswith("="):
        return nomor[1:]
    return {"6.21": "G.1", "6.22": "6.21"}.get(_nomor_v58(nomor), _nomor_v58(nomor))


def _nomor_v58(nomor: str) -> str:
    """Pemetaan dari penomoran v37 sampai v45 ke penomoran v50 sampai v58."""
    if nomor.startswith("="):
        return nomor[1:]
    if not nomor.startswith("6."):
        return nomor
    n = int(nomor.split(".")[1])
    v46 = {6: "F.1", 7: "6.6", 8: "F.2"}.get(n, f"6.{n - 2}" if n >= 9 else nomor)
    if v46.startswith("6.") and int(v46.split(".")[1]) >= 3:
        return f"6.{int(v46.split('.')[1]) + 1}"
    return v46


def tabel_naskah(nomor: str) -> list[list[str]]:
    """Baris isi (tanpa judul kolom) tabel bernomor `nomor` (penomoran v45) dari salinan Markdown naskah."""
    nomor = nomor_kini(nomor)
    for berkas in sorted(NASKAH.glob("*.md")):
        L = berkas.read_text(encoding="utf-8").split("\n")
        idx = [i for i, l in enumerate(L) if l.startswith(f"**Tabel {nomor}**")]
        if not idx:
            continue
        i = idx[0] + 1
        while i < len(L) and not L[i].strip():
            i += 1
        if L[i].startswith("|"):
            rows = []
            while i < len(L) and L[i].startswith("|"):
                if not re.match(r"^\|[-| :]+\|$", L[i].strip()):
                    rows.append([bersih(c) for c in L[i].strip().strip("|").split("|")])
                i += 1
            return rows[1:]
        if L[i].startswith("<table"):
            j = i
            while "</table>" not in L[j]:
                j += 1
            p = _Html()
            p.feed("\n".join(L[i:j + 1]))
            return p.rows[1:]
    raise KeyError(f"Tabel {nomor} tidak ditemukan di {NASKAH}")


HASIL: list[dict] = []


def cocokkan(nomor: str, harapan: list[tuple[str, list[str], str, str]], kolom_label: int = 1) -> None:
    """harapan: (label baris, nilai sel berurutan, berkas sumber, kolom sumber)."""
    naskah = tabel_naskah(nomor)
    assert len(naskah) == len(harapan), (nomor, len(naskah), len(harapan))
    for baris, (label, nilai, berkas, kolom) in zip(naskah, harapan):
        sel = baris[kolom_label:]
        assert len(sel) == len(nilai), (nomor, baris, nilai)
        for j, (a, b) in enumerate(zip(sel, nilai)):
            HASIL.append(dict(tabel=nomor_kini(nomor), baris=label, kolom=j + 1, nilai_naskah=a, nilai_hitung=b,
                              berkas=berkas, kolom_sumber=kolom, status="cocok" if a == b else "TIDAK COCOK"))


# ---------------------------------------------------------------- data akurasi
NAMA_KEL = {"KD Hybrid full": "KD hibrida penuh", "Supervised": "Supervised", "KD murni": "KD murni"}


def kelompok() -> dict[str, dict[str, str]]:
    return {r["kelompok"]: r for r in baca(PER_KELOMPOK)}


def teacher() -> dict[str, str]:
    return baca(TEACHER)[0]


def t_62():
    t04 = {r["model"]: r for r in baca(TAB + "T04_ablasi_kd_val.csv")}
    t28 = {(r["seed"], r["metric"]): float(r["supervised_student"]) for r in baca(TAB + "T28_selisih_kd_hybrid_val.csv")
           if r["seed"].isdigit()}
    kol = ["val_mAP50", "val_mAP50_95", "val_precision_conf025", "val_recall_conf025", "val_F1_conf025"]
    h = [(lab, [f(float(t04[m][k]), 4) for k in kol], TAB + "T04_ablasi_kd_val.csv", "model=" + m)
         for lab, m in [("KD murni", "kd_seed42"), ("KD murni berbobot lokasi teacher", "pure_weighted_seed42"),
                        ("KD hibrida fitur", "hybrid_feature_seed42"), ("KD hibrida penuh", "hybrid_full_seed42")]]
    h.append(("Supervised", [f(t28[("42", m)], 4) for m in ["mAP50", "mAP50-95", "precision@0.25", "recall@0.25", "F1@0.25"]],
              TAB + "T28_selisih_kd_hybrid_val.csv", "seed=42, supervised_student"))
    cocokkan("6.2", h)


def t_test(nomor: str, metrik: list[str]):
    kel, t = kelompok(), teacher()
    h = [("Teacher YOLO11n", [f(float(t["resmi_" + m]), 4) for m in metrik], TEACHER, "resmi_*")]
    for k, lab in NAMA_KEL.items():
        h.append((lab, [f"{f(float(kel[k][f'resmi_{m}_mean']), 4)} ± {f(float(kel[k][f'resmi_{m}_sd']), 4)}" for m in metrik],
                  PER_KELOMPOK, "resmi_*_mean, resmi_*_sd"))
    cocokkan(nomor, h)


def t_selisih(nomor: str, metrik: list[str]):
    rows = [r for r in baca(TAB + "T30_kd_hybrid_test_berpasangan.csv") if r["scope"] == "overall"]
    h = []
    for seed in ["42", "1337", "2025"]:
        d = {r["metric"]: float(r["delta_hybrid_minus_supervised"]) for r in rows if r["seed"] == seed}
        h.append((seed, [f(d[m], 4, True) for m in metrik], TAB + "T30_kd_hybrid_test_berpasangan.csv",
                  "seed=" + seed + ", delta_hybrid_minus_supervised"))
    ms = {r["metric"]: r for r in rows if r["row_type"] == "mean_sd"}
    h.append(("Rata-rata ± SD", [f"{f(float(ms[m]['delta_hybrid_minus_supervised']), 4, True)} ± "
                                 f"{f(float(ms[m]['delta_sd']), 4)}" for m in metrik],
              TAB + "T30_kd_hybrid_test_berpasangan.csv", "mean_sd_n3, delta ± delta_sd"))
    cocokkan(nomor, h)


def t_65():
    t31 = [r for r in baca(TAB + "T31_kd_hybrid_test_per_kelas.csv") if r["row_type"] == "mean_sd" and r["metric"] == "mAP50-95"]
    t06 = {(r["method"], r["class"]): r for r in baca(TAB + "T06_akurasi_per_kelas.csv")}
    h = []
    for kelas, lab in [("ball", "Bola"), ("gawang", "Gawang"), ("robot", "Robot")]:
        r = next(x for x in t31 if x["scope"] == kelas)
        h.append((lab, [f(float(t06[("Teacher", kelas)]["AP50-95 mean"]), 4),
                        f"{f(float(r['hybrid_full']), 4)} ± {f(float(r['hybrid_sd']), 4)}",
                        f"{f(float(r['supervised']), 4)} ± {f(float(r['supervised_sd']), 4)}"],
                  TAB + "T31_kd_hybrid_test_per_kelas.csv; " + TAB + "T06_akurasi_per_kelas.csv", "mAP50-95 per kelas"))
    cocokkan("6.5", h)


def t_66():
    kel, t = kelompok(), teacher()
    def baris(lab, v, p, berkas):  # selisih dihitung dari dua nilai yang ditampilkan (empat desimal)
        return (lab, [f(v, 4), f(p, 4), f(round(p, 4) - round(v, 4), 4, True)], berkas,
                "resmi_mAP50-95, predict_mAP50-95; selisih = nilai predict - nilai validator yang ditampilkan")
    h = [baris("Teacher YOLO11n", float(t["resmi_mAP50-95"]), float(t["predict_mAP50-95"]), TEACHER)]
    for k, lab in NAMA_KEL.items():
        h.append(baris(lab, float(kel[k]["resmi_mAP50-95_mean"]), float(kel[k]["predict_mAP50-95_mean"]), PER_KELOMPOK))
    cocokkan("6.6", h)


T44_MODEL = [("Teacher YOLO11n", "teacher_fp32"), ("KD hibrida seed 1337", "hybrid_full_seed1337"),
             ("Supervised seed 1337", "supervised_seed1337"), ("KD murni seed 42", "kd_seed42")]


def t44(dataset: str, model: str, path: str) -> dict[str, str]:
    return next(r for r in baca(TAB + "T44_jalur_tunggal_op3_t38_t43.csv")
                if r["dataset"] == dataset and r["model"] == model and r["path"] == path)


def t_67_69():
    h7, h9 = [], []
    for lab, m in T44_MODEL:
        a, b = t44("t38_primary", m, "historical_valAP_predictPR"), t44("t43_combined", m, "historical_valAP_predictPR")
        h7.append((lab, [f(float(a["AP50"]), 4), f(float(a["AP50_95"]), 4), f(float(b["AP50"]), 4), f(float(b["AP50_95"]), 4)],
                   TAB + "T44_jalur_tunggal_op3_t38_t43.csv", "path=historical_valAP_predictPR; t38_primary, t43_combined"))
        pa, pb = t44("t38_primary", m, "predict_protocol"), t44("t43_combined", m, "predict_protocol")
        h9.append((lab, [f(float(a["AP50_95"]), 4), f(float(pa["AP50_95"]), 4), f(float(b["AP50_95"]), 4), f(float(pb["AP50_95"]), 4)],
                   TAB + "T44_jalur_tunggal_op3_t38_t43.csv", "AP50_95; historical_valAP_predictPR vs predict_protocol"))
    cocokkan("6.7", h7)
    cocokkan("6.9", h9)


def t_sensitivitas(nomor: str, kolom: str):
    rows = [r for r in baca(TAB + "T43_sensitivitas_label_52.csv") if r["class"] == "macro"]
    h = []
    for lab, m in [("Teacher YOLO11n", "teacher_fp32"), ("KD hibrida", "hybrid_full_seed1337"),
                   ("Supervised", "supervised_seed1337"), ("KD murni", "kd_seed42")]:
        v = {r["label_set"]: float(r[kolom]) for r in rows if r["model"] == m}
        h.append((lab, [f(v[s], 4) for s in ["bhre", "dipo", "alternative"]], TAB + "T43_sensitivitas_label_52.csv",
                  f"class=macro, {kolom}; label_set penulis, peninjau kedua, alternatif"))
    cocokkan(nomor, h)


def t_612():
    t06 = {(r["method"], r["class"]): r for r in baca(TAB + "T06_akurasi_per_kelas.csv")}
    t31 = {(r["scope"], r["metric"]): r for r in baca(TAB + "T31_kd_hybrid_test_per_kelas.csv") if r["row_type"] == "mean_sd"}
    h = []
    for kelas, lab in [("ball", "Bola"), ("gawang", "Gawang"), ("robot", "Robot")]:
        t = t06[("Teacher", kelas)]
        h.append((lab + " / Teacher", [f(float(t[k + " mean"]), 4) for k in ("precision", "recall", "F1")],
                  TAB + "T06_akurasi_per_kelas.csv", "Teacher"))
        h.append((lab + " / KD hibrida", [f"{f(float(t31[(kelas, m)]['hybrid_full']), 4)} ± {f(float(t31[(kelas, m)]['hybrid_sd']), 4)}"
                                          for m in ("precision", "recall", "F1")],
                  TAB + "T31_kd_hybrid_test_per_kelas.csv", "mean_sd_n3 hybrid_full ± hybrid_sd"))
        for meth, nama in (("Supervised student", "Supervised"), ("Pure KD", "KD murni")):
            r = t06[(meth, kelas)]
            h.append((lab + " / " + nama, [f"{f(float(r[k + ' mean']), 4)} ± {f(float(r[k + ' SD']), 4)}"
                                           for k in ("precision", "recall", "F1")],
                      TAB + "T06_akurasi_per_kelas.csv", meth))
    cocokkan("6.12", h, kolom_label=2)


def t_613():
    kel, t = kelompok(), teacher()
    h = [("Teacher YOLO11n", [f(float(t[k]), 4) for k in ("resmi_F1", "predict_F1", "robot_F1")], TEACHER,
          "resmi_F1, predict_F1, robot_F1")]
    for k, lab in NAMA_KEL.items():
        h.append((lab, [f(float(kel[k][c]), 4) for c in ("resmi_F1_mean", "predict_F1_mean", "robot_F1_mean")],
                  PER_KELOMPOK, "resmi_F1_mean, predict_F1_mean, robot_F1_mean"))
    cocokkan("6.13", h)


def t_614_615():
    h14, h15 = [], []
    t38 = {r["model"]: r for r in baca(TAB + "T38_akurasi_op3_empat_model_260.csv") if r["class"] == "macro"}
    for lab, m in T44_MODEL:
        a, ar = t44("t38_primary", m, "historical_valAP_predictPR"), t44("t38_primary", m, "predict_runtime")
        neg = t44("t38_primary", m, "predict_protocol")["negative_frames_FP"]
        h14.append((lab, [f(float(a["precision"]), 4), f(float(a["recall"]), 4), f(float(a["F1_D11"]), 4),
                          f(float(ar["F1_D11"]), 4), f"{int(float(neg))}/{int(float(t38[m]['negative_frames']))}"],
                    TAB + "T44_jalur_tunggal_op3_t38_t43.csv; " + TAB + "T38_akurasi_op3_empat_model_260.csv",
                    "t38_primary: precision, recall, F1_D11, F1 predict_runtime, negative_frames_FP"))
        b, br = t44("t43_combined", m, "historical_valAP_predictPR"), t44("t43_combined", m, "predict_runtime")
        h15.append((lab, [f(float(b["precision"]), 4), f(float(b["recall"]), 4), f(float(b["F1_D11"]), 4),
                          f(float(br["F1_D11"]), 4), f"{int(float(b['goal_TP']))}/200"],
                    TAB + "T44_jalur_tunggal_op3_t38_t43.csv", "t43_combined: precision, recall, F1_D11, goal_TP"))
    cocokkan("6.14", h14)
    cocokkan("6.15", h15)


# ---------------------------------------------------------------- data runtime
KODE = [("teacher", "Teacher"), ("hybrid1337", "KD hibrida"), ("sup1337", "Supervised"), ("kd42", "KD murni")]
KOND = [("idle", "Diam"), ("walk", "Berjalan")]


def t36() -> list[dict[str, str]]:
    return baca(TAB + "T36_runtime_live_setara_per_run.csv")


def runs_of(model: str, kond: str) -> list[dict[str, str]]:
    r = sorted((x for x in t36() if x["model"] == model and x["condition"] == kond), key=lambda x: int(x["ulangan"]))
    assert len(r) == 3, (model, kond)
    return r


def t_617_618_620():
    h17, h18, h20 = [], [], []
    for kc, kl in KOND:
        for mc, ml in KODE:
            r = runs_of(mc, kc)
            v = lambda k: [float(x[k]) for x in r]  # noqa: E731
            src = TAB + "T36_runtime_live_setara_per_run.csv"
            h17.append((ml, [kl, pm(v("latency_mean_ms"), 2), pm(v("fps"), 2)], src, "latency_mean_ms, fps"))
            h18.append((ml, [kl, pm(v("latency_median_ms"), 2), pm(v("latency_p95_ms"), 2)], src,
                        "latency_median_ms, latency_p95_ms"))
            h20.append((ml, [kl, pm(v("cpu_percent_16_cores"), 2), pm(v("cpu_percent_one_core"), 2), pm(v("rss_mib"), 2)],
                        src, "cpu_percent_16_cores, cpu_percent_one_core, rss_mib"))
    cocokkan("6.17", h17)
    cocokkan("6.18", h18)
    cocokkan("6.20", h20)


def t_619():
    p = {(r["model"], r["condition"], r["stage"]): float(r["mean_ms"])
         for r in baca(TAB + "T45_rincian_latensi_dan_cpu_op3.csv") if r["kind"] == "stage_model_condition_pooled"}
    h = []
    for kc, kl in KOND:
        for mc, ml in KODE:
            h.append((ml, [kl] + [f(p[(mc, kc, s)], 2) for s in ("preprocess_ms", "inference_ms", "postprocess_ms",
                                                                    "residual_ms", "end_to_end_ms")],
                      TAB + "T45_rincian_latensi_dan_cpu_op3.csv", "stage_model_condition_pooled, mean_ms"))
    cocokkan("6.19", h)


def t_621():
    rp = {(r["model"], r["variant"]): r for r in baca(TAB + "T45_rincian_latensi_dan_cpu_op3.csv") if r["kind"] == "offline_replay"}
    h = []
    for v, lab in [("tracking", "Pelacakan dan preview"), ("no_tracking", "Tanpa pelacakan"),
                   ("cv_one_thread", "Pelacakan, OpenCV 1 thread"), ("no_gmc", "Pelacakan tanpa GMC"),
                   ("openblas_one", "Pelacakan, OpenBLAS 1 thread")]:
        sel = []
        for m in ("teacher_fp32", "hybrid_full_seed1337"):
            r = rp[(m, v)]
            sel += [f"{f(float(r['cpu_percent_16_cores']), 1)} ({f(float(r['cpu_percent_one_core']), 1)})",
                    f(float(r["feed_fps"]), 2)]
        h.append((lab, sel, TAB + "T45_rincian_latensi_dan_cpu_op3.csv",
                  "offline_replay: cpu_percent_16_cores (cpu_percent_one_core), feed_fps"))
    cocokkan("6.21", h)


def t_622():
    rows = baca(TAB + "T42_ablasi_teacher_yolo11s_val.csv")
    h = []
    for tv, lab in [("yolo11n", "YOLO11n (dilatih ulang)"), ("yolo11s", "YOLO11s (dilatih ulang)")]:
        r = [x for x in rows if x["teacher_variant"] == tv]
        h.append((lab, [f(float(r[0]["teacher_map50_95"]), 4), pm([float(x["student_map50_95"]) for x in r], 4)],
                  TAB + "T42_ablasi_teacher_yolo11s_val.csv", "teacher_map50_95, student_map50_95"))
    cocokkan("6.22", h)


def t_c1():
    h = []
    for kc, kl in KOND:
        for mc, ml in KODE:
            for r in runs_of(mc, kc):
                h.append((ml, [kl, r["ulangan"], f(float(r["latency_mean_ms"]), 2), f(float(r["latency_median_ms"]), 2),
                               f(float(r["latency_p95_ms"]), 2), f(float(r["fps"]), 2),
                               f"{f(float(r['cpu_percent_16_cores']), 2)} ({f(float(r['cpu_percent_one_core']), 2)})",
                               f(float(r["rss_mib"]), 2)],
                          TAB + "T36_runtime_live_setara_per_run.csv", "run_id=" + r["run_id"]))
    cocokkan("C.1", h)


def t_epoch_terbaik():
    """Tabel 6.3 (v50): epoch dengan metrics/mAP50-95(B) tertinggi pada results.csv setiap run dan metrik VAL-nya."""
    h = []
    for lab, pola in [("KD hibrida penuh", "runs/kd_hybrid/yolo11_tiny_hybrid_full_seed{}"),
                      ("Supervised", "runs/supervised/yolo11_tiny_supervised_seed{}"),
                      ("KD murni", "runs/kd/yolo11_tiny_pure_kd_v4_seed{}")]:
        for seed in ("42", "1337", "2025"):
            run = pola.format(seed)
            if lab == "Supervised" and seed == "42":
                run += "_retry1"
            if lab == "KD murni" and seed == "42":
                run = "runs/kd/yolo11_tiny_pure_kd_v4_locked_seed42"
            with (ROOT / run / "results.csv").open(encoding="utf-8-sig") as fo:
                rows = list(csv.DictReader(fo))
            b = max(rows, key=lambda r: float(r["metrics/mAP50-95(B)"]))
            nilai = [seed, str(int(float(b["epoch"])))] + [
                f(float(b[k]), 4) for k in ("metrics/mAP50(B)", "metrics/mAP50-95(B)",
                                             "metrics/precision(B)", "metrics/recall(B)")]
            h.append((lab, nilai, run + "/results.csv", "epoch dengan metrics/mAP50-95(B) maksimum"))
    cocokkan("=6.3", h)


def t_d1():
    t = teacher()
    kol = ["resmi_mAP50", "resmi_mAP50-95", "resmi_precision", "resmi_recall", "resmi_F1"]
    h = [("Teacher YOLO11n", ["-"] + [f(float(t[k]), 4) for k in kol], TEACHER, "resmi_*")]
    for grup, lab in [("hybrid_full", "KD hibrida penuh"), ("supervised", "Supervised"), ("kd", "KD murni")]:
        for r in [x for x in baca(PER_MODEL) if x["kelompok"] == grup]:
            seed = r["model"].rsplit("seed", 1)[1]
            h.append((lab, [seed] + [f(float(r[k]), 4) for k in kol], PER_MODEL, "model=" + r["model"]))
    cocokkan("D.1", h)


# ---------------------------------------------------------------- bukti tambahan dan angka turunan
TURUNAN: list[dict] = []


def turunan(angka: str, letak: str, rumus: str, nilai: float, d: int, sumber: str, satuan: str = "") -> None:
    hasil = f(nilai, d) + satuan
    TURUNAN.append(dict(angka_naskah=angka, letak=letak, perhitungan=rumus, hasil_hitung=hasil, sumber=sumber,
                        status="cocok" if hasil == angka else "TIDAK COCOK"))


def cek_turunan() -> None:
    kel, t = kelompok(), teacher()
    tm = float(t["resmi_mAP50-95"])
    for lab, k in [("KD hibrida", "KD Hybrid full"), ("supervised", "Supervised"), ("KD murni", "KD murni")]:
        v = float(kel[k]["resmi_mAP50-95_mean"])
        turunan({"KD hibrida": "95,8%", "supervised": "92,6%", "KD murni": "85,0%"}[lab], "Abstrak; Subbab 6.2.4 dan 7.1",
                f"mAP50-95 {lab} / mAP50-95 teacher = {f(v, 4)} / {f(tm, 4)}", v / tm * 100, 1,
                PER_KELOMPOK + "; " + TEACHER, "%")
    t01 = {r["model"]: r for r in baca(TAB + "T01_spesifikasi_model.csv")}
    s, tc = t01["supervised_seed1337"], t01["teacher_fp32"]
    turunan("31%", "Subbab 4.1 dan 6.2.4", "parameter student / teacher = 810.649 / 2.590.425",
            float(s["parameters_before_fusion [count]"]) / float(tc["parameters_before_fusion [count]"]) * 100, 0,
            TAB + "T01_spesifikasi_model.csv", "%")
    turunan("37%", "Subbab 6.2.4 dan 6.4.4", "GFLOPs student / teacher = 2,43 / 6,50",
            float(s["GFLOPs @640 [GFLOPs]"]) / float(tc["GFLOPs @640 [GFLOPs]"]) * 100, 0, TAB + "T01_spesifikasi_model.csv", "%")
    t37 = {(r["model"], r["condition"]): r for r in baca(TAB + "T37_runtime_live_setara_ringkasan.csv")}
    lat = lambda m, c: float(t37[(m, c)]["latency_mean_ms_mean"])  # noqa: E731
    fps = lambda m, c: float(t37[(m, c)]["fps_mean"])  # noqa: E731
    src = TAB + "T37_runtime_live_setara_ringkasan.csv"
    turunan("1,49", "Subbab 6.4.4", "latensi teacher / KD hibrida, diam = 96,24 / 64,70", lat("teacher", "idle") / lat("hybrid1337", "idle"), 2, src)
    turunan("1,34", "Subbab 6.4.4", "latensi teacher / KD hibrida, berjalan = 95,85 / 71,47", lat("teacher", "walk") / lat("hybrid1337", "walk"), 2, src)
    turunan("1,38", "Subbab 6.4.4", "FPS KD hibrida / teacher, diam = 13,60 / 9,88", fps("hybrid1337", "idle") / fps("teacher", "idle"), 2, src)
    turunan("1,27", "Subbab 6.4.4", "FPS KD hibrida / teacher, berjalan = 12,54 / 9,87", fps("hybrid1337", "walk") / fps("teacher", "walk"), 2, src)
    turunan("6,77", "Subbab 6.4.4", "latensi KD hibrida berjalan - diam = 71,47 - 64,70", lat("hybrid1337", "walk") - lat("hybrid1337", "idle"), 2, src)
    cpu = lambda m, c: float(t37[(m, c)]["cpu_percent_one_core_mean"])  # noqa: E731
    turunan("83,68", "Subbab 6.5.3", "CPU teacher diam / 16 CPU logis = 1.338,90 / 16", cpu("teacher", "idle") / N_CPU_LOGIS, 2, src)
    turunan("13,39", "Subbab 6.5.3", "CPU teacher diam / 100% per CPU logis = 1.338,90 / 100 (setara jumlah CPU logis penuh)",
            cpu("teacher", "idle") / 100, 2, src)
    turunan("32,93", "Subbab 6.5.3", "CPU teacher - KD hibrida, diam (% satu CPU logis)", cpu("teacher", "idle") - cpu("hybrid1337", "idle"), 2, src)
    turunan("29,77", "Subbab 6.5.3", "CPU teacher - KD hibrida, berjalan (% satu CPU logis)", cpu("teacher", "walk") - cpu("hybrid1337", "walk"), 2, src)
    turunan("2,06", "Subbab 6.5.3", "selisih diam dalam % kapasitas = 32,93 / 16", (cpu("teacher", "idle") - cpu("hybrid1337", "idle")) / 16, 2, src)
    turunan("1,86", "Subbab 6.5.3", "selisih berjalan dalam % kapasitas = 29,77 / 16", (cpu("teacher", "walk") - cpu("hybrid1337", "walk")) / 16, 2, src)
    rss = lambda m, c: round(float(t37[(m, c)]["rss_mib_mean"]), 2)  # noqa: E731  (nilai tabel dua desimal)
    turunan("11,71", "Subbab 6.5.3", "RSS teacher - KD hibrida, diam (MiB)", rss("teacher", "idle") - rss("hybrid1337", "idle"), 2, src)
    turunan("16,11", "Subbab 6.5.3", "RSS teacher - KD hibrida, berjalan (MiB)", rss("teacher", "walk") - rss("hybrid1337", "walk"), 2, src)
    turunan("3,2%", "Subbab 6.5.4", "selisih RSS diam / RSS teacher", (rss("teacher", "idle") - rss("hybrid1337", "idle")) / rss("teacher", "idle") * 100, 1, src, "%")
    turunan("4,3%", "Subbab 6.5.4", "selisih RSS berjalan / RSS teacher", (rss("teacher", "walk") - rss("hybrid1337", "walk")) / rss("teacher", "walk") * 100, 1, src, "%")
    turunan("2,5%", "Subbab 6.5.4", "selisih CPU diam / CPU teacher", (cpu("teacher", "idle") - cpu("hybrid1337", "idle")) / cpu("teacher", "idle") * 100, 1, src, "%")
    turunan("2,2%", "Subbab 6.5.4", "selisih CPU berjalan / CPU teacher", (cpu("teacher", "walk") - cpu("hybrid1337", "walk")) / cpu("teacher", "walk") * 100, 1, src, "%")
    rp = {(r["model"], r["variant"]): float(r["feed_fps"]) for r in baca(TAB + "T45_rincian_latensi_dan_cpu_op3.csv") if r["kind"] == "offline_replay"}
    rasio = [rp[("hybrid_full_seed1337", v)] / rp[("teacher_fp32", v)] for v in ("tracking", "no_tracking", "cv_one_thread", "no_gmc", "openblas_one")]
    turunan("1,51", "Subbab 6.5.3", "laju replay KD hibrida / teacher, terendah dari lima varian", min(rasio), 2, TAB + "T45_rincian_latensi_dan_cpu_op3.csv")
    turunan("2,07", "Subbab 6.5.3", "laju replay KD hibrida / teacher, tertinggi dari lima varian", max(rasio), 2, TAB + "T45_rincian_latensi_dan_cpu_op3.csv")
    rp95 = []
    for mc, _ in KODE:
        for kc, _ in KOND:
            r = runs_of(mc, kc)
            rp95.append(statistics.mean(float(x["latency_p95_ms"]) for x in r) / statistics.mean(float(x["latency_median_ms"]) for x in r))
    turunan("2,33", "Subbab 6.4.3", "P95 / median Tabel 6.18, terendah", min(rp95), 2, TAB + "T36_runtime_live_setara_per_run.csv")
    turunan("3,18", "Subbab 6.4.3", "P95 / median Tabel 6.18, tertinggi", max(rp95), 2, TAB + "T36_runtime_live_setara_per_run.csv")
    neg = t44("t38_primary", "hybrid_full_seed1337", "predict_protocol")["negative_frames_FP"]
    turunan("21", "Abstrak (sepertiga)", "frame negatif Set Kamera 1 dengan FP pada KD hibrida (dari 60)", float(neg), 0, TAB + "T44_jalur_tunggal_op3_t38_t43.csv")
    frames = sum(int(r["frames"]) for r in t36())
    turunan("17.090", "Tabel 6.1 UJ-KF-01", "jumlah kolom frames 24 run", frames, 0, TAB + "T36_runtime_live_setara_per_run.csv")
    turunan("9,69", "Tabel 6.1 UJ-KNF-01", "FPS efektif terendah dari 24 run", min(float(r["fps"]) for r in t36()), 2,
            TAB + "T36_runtime_live_setara_per_run.csv")
    t28 = [r for r in baca(TAB + "T28_selisih_kd_hybrid_val.csv") if r["metric"] == "mAP50-95" and r["seed"].isdigit()]
    dv = [float(r["delta_hybrid_minus_supervised"]) for r in t28]
    turunan("0,0297", "Subbab 6.2.3.1", "rata-rata selisih mAP50-95 VAL KD hibrida - supervised tiga seed", statistics.mean(dv), 4,
            TAB + "T28_selisih_kd_hybrid_val.csv")
    t06 = [r for r in baca(TAB + "T06_akurasi_per_kelas.csv") if r["method"] == "Teacher"]
    gt = {r["class"]: int(r["ground_truth_objects [object]"]) for r in t06}
    turunan("72,5%", "Subbab 6.3.3.1", "anotasi gawang / seluruh anotasi TEST = 532 / 734", gt["gawang"] / sum(gt.values()) * 100, 1,
            TAB + "T06_akurasi_per_kelas.csv", "%")


def cek_log_per_frame() -> list[str]:
    """Rata-rata per run dari log per frame harus sama dengan T36 (bukti bahwa T36 berasal dari log)."""
    catatan = []
    ref = {r["run_id"]: r for r in t36()}
    n = 0
    for d in sorted(p for p in (ROOT / LOG24).iterdir() if p.is_dir()):
        rows = [r for r in baca(LOG24 + d.name + "/jendela_runtime.csv") if r["is_warmup"] == "False"]
        r = ref[d.name]
        lat = statistics.mean(float(x["end_to_end_ms"]) for x in rows)
        cpu = statistics.mean(float(x["process_cpu_percent"]) for x in rows)
        rss = statistics.mean(float(x["process_rss_bytes"]) for x in rows) / 2 ** 20
        t = [int(x["capture_stamp_ns"]) for x in rows]
        fps = (len(t) - 1) / ((t[-1] - t[0]) / 1e9)
        ok = (len(rows) == int(r["frames"]) and abs(lat - float(r["latency_mean_ms"])) < 1e-6
              and abs(cpu - float(r["cpu_percent_one_core"])) < 1e-6 and abs(rss - float(r["rss_mib"])) < 1e-6
              and abs(fps - float(r["fps"])) < 1e-6 and abs(cpu / N_CPU_LOGIS - float(r["cpu_percent_16_cores"])) < 1e-6)
        n += ok
        if not ok:
            catatan.append(f"{d.name}: log per frame tidak sama dengan T36")
    catatan.insert(0, f"{n} dari 24 run: frame, latensi rata-rata, FPS efektif, CPU, dan RSS dari log per frame sama dengan T36.")
    return catatan


def cek_cm() -> list[str]:
    """Confusion matrix Set Kamera 1 cocok dengan TP/FN per kelas T38; Set Kamera 2 tidak memiliki salah kelas."""
    cm = baca(CM_SET1)
    t38 = {(r["model"], r["class"]): r for r in baca(TAB + "T38_akurasi_op3_empat_model_260.csv") if r["set"] == "primary"}
    kls = ("ball", "gawang", "robot")
    ok1 = all(int(r[r["label_acuan\\prediksi"]]) == int(t38[(r["model"], r["label_acuan\\prediksi"])]["TP"])
              # FN T38 = terlewat + salah kelas (kotak kelas lain pada objek yang sama)
              and int(r["terlewat_FN"]) + sum(int(r[k]) for k in kls if k != r["label_acuan\\prediksi"])
              == int(t38[(r["model"], r["label_acuan\\prediksi"])]["FN"])
              for r in cm if r["label_acuan\\prediksi"] != "latar_FP")
    t43 = [r for r in baca(TAB + "T43_akurasi_op3_empat_model_260.csv") if r["split"] == "combined" and r["class"] != "macro"]
    ok2 = all(int(r["TP"]) + int(r["FN"]) == int(r["ground_truth"]) for r in t43)
    return [f"Confusion matrix Set Kamera 1 ({CM_SET1}): diagonal sama dengan TP T38, dan kolom terlewat ditambah salah kelas sama dengan FN T38: "
            f"{'ya' if ok1 else 'TIDAK'}.",
            f"Set Kamera 2 (T43, combined): TP + FN = jumlah label untuk setiap kelas dan model, sehingga diagonal, "
            f"kolom FN, dan baris FP Gambar 6.15 dapat dibaca langsung dari T43: {'ya' if ok2 else 'TIDAK'}."]


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    t_62()
    t_epoch_terbaik()
    t_test("6.3", ["mAP50", "mAP50-95"])
    t_selisih("6.4", ["mAP50", "mAP50-95"])
    t_65()
    t_66()
    t_67_69()
    t_sensitivitas("6.8", "mAP50_95")
    t_test("6.10", ["precision", "recall", "F1"])
    t_selisih("6.11", ["precision", "recall", "F1"])
    t_612()
    t_613()
    t_614_615()
    t_sensitivitas("6.16", "F1")
    t_617_618_620()
    t_619()
    t_621()
    t_622()
    t_c1()
    t_d1()
    cek_turunan()
    log = cek_log_per_frame()
    cm = cek_cm()
    with (OUT / "hasil_cek_tabel.csv").open("w", newline="", encoding="utf-8") as fo:
        w = csv.DictWriter(fo, fieldnames=list(HASIL[0]))
        w.writeheader()
        w.writerows(HASIL)
    with (OUT / "hasil_cek_turunan.csv").open("w", newline="", encoding="utf-8") as fo:
        w = csv.DictWriter(fo, fieldnames=list(TURUNAN[0]))
        w.writeheader()
        w.writerows(TURUNAN)
    tabel = sorted({r["tabel"] for r in HASIL}, key=lambda s: [(0, int(x), "") if x.isdigit() else (1, 0, x) for x in s.split(".")])
    gagal = [r for r in HASIL if r["status"] != "cocok"]
    gagal_t = [r for r in TURUNAN if r["status"] != "cocok"]
    baris = ["# Hasil pemeriksaan angka naskah", "",
             f"Sumber naskah: salinan Markdown di `laporan/draf-7-bab` ({(NASKAH / 'README.md').read_text(encoding='utf-8').splitlines()[0].lstrip('# ').strip() if (NASKAH / 'README.md').exists() else '-'}).",
             "Generator: `scripts/cek_angka_naskah.py`. Tidak ada pelatihan, evaluasi ulang, atau run robot.", "",
             f"- Sel angka diperiksa: **{len(HASIL)}** pada {len(tabel)} tabel ({', '.join(tabel)}).",
             f"- Sel cocok: **{len(HASIL) - len(gagal)}**; tidak cocok: **{len(gagal)}**.",
             f"- Angka turunan pada teks diperiksa: **{len(TURUNAN)}**; tidak cocok: **{len(gagal_t)}**.", ""]
    baris += ["## Log per frame dan confusion matrix", ""] + [f"- {c}" for c in log + cm] + [""]
    baris += ["## Rincian per tabel", "", "| Tabel | Sel | Cocok | Berkas sumber |", "|---|---|---|---|"]
    for t in tabel:
        r = [x for x in HASIL if x["tabel"] == t]
        berkas = sorted({b.strip() for x in r for b in x["berkas"].split(";")})
        baris.append(f"| {t} | {len(r)} | {sum(x['status'] == 'cocok' for x in r)} | {'<br>'.join('`' + b + '`' for b in berkas)} |")
    baris += ["", "## Angka turunan pada teks", "", "| Angka | Letak | Perhitungan | Hasil | Status |", "|---|---|---|---|---|"]
    for r in TURUNAN:
        baris.append(f"| {r['angka_naskah']} | {r['letak']} | {r['perhitungan']} | {r['hasil_hitung']} | {r['status']} |")
    if gagal:
        baris += ["", "## Sel tidak cocok", "", "| Tabel | Baris | Kolom | Naskah | Hitung ulang |", "|---|---|---|---|---|"]
        baris += [f"| {r['tabel']} | {r['baris']} | {r['kolom']} | {r['nilai_naskah']} | {r['nilai_hitung']} |" for r in gagal]
    (OUT / "RINGKASAN.md").write_text("\n".join(baris) + "\n", encoding="utf-8")
    print(f"{len(HASIL)} sel, {len(gagal)} tidak cocok; {len(TURUNAN)} angka turunan, {len(gagal_t)} tidak cocok")
    for r in gagal[:40] + gagal_t:
        print("  ", r)
    return 1 if gagal or gagal_t else 0


if __name__ == "__main__":
    sys.exit(main())
