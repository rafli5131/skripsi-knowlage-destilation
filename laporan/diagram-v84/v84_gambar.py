"""Definisi sembilan diagram hitam-putih v84 (Gambar 2.3, 2.4, 3.1, 5.1, 5.10, 5.11, 5.12, 5.13, 5.14).

Lebar maksimum 397 pt (14 cm), sesuai lebar area teks halaman.
"""
from v84_diagram import Gambar

W = 397.0


# ----------------------------------------------------------------------------------------------- 2.3 YOLO11
def g2_3():
    g = Gambar("g2_3", W, 146, ukuran=9)
    top, h = 4, 136
    g.kotak("in", 4, 52, 52, 40, ["Citra", "masukan", "640 × 640"])
    g.kotak("bb", 74, top, 62, h, ["§*Backbone*§", "", "Conv", "C3k2", "SPPF", "C2PSA"])
    g.kotak("nk", 154, top, 62, h, ["§*Neck*§", "", "*Upsample*", "*Concat*", "C3k2", "Conv"])
    g.wadah("hd", 236, top, 100, h, "§*Head* Detect§")
    for i, k in enumerate(("P3", "P4", "P5")):
        g.kotak(k, 244, 23 + i * 34, 84, 30, [f"Skala {k}", "kotak, skor kelas"], induk="hd")
    g.kotak("nms", 354, 59, 39, 26, ["NMS"])
    g.kotak("out", 354, 98, 39, 30, ["Deteksi", "akhir"])
    ym = 72
    g.panah([(56, ym), (74, ym)], sumber="in", target="bb")
    g.panah([(136, ym), (154, ym)], sumber="bb", target="nk")
    xb = 226
    g.panah([(216, ym), (xb, ym)], sumber="nk", ujung=False)
    for k in ("P3", "P5"):
        g.panah([(xb, ym), (xb, g.cy(k)), g.p(k, "l")], target=k)
    g.panah([(xb, ym), g.p("P4", "l")], target="P4")
    xo = 345
    for k in ("P3", "P5"):
        g.panah([g.p(k, "r"), (xo, g.cy(k)), (xo, ym)], sumber=k, ujung=False)
    g.panah([g.p("P4", "r"), g.p("nms", "l")], sumber="P4", target="nms")
    g.panah([g.p("nms", "b"), g.p("out", "t")], sumber="nms", target="out")
    return g


# ----------------------------------------------------------------------------------------------- 2.4 skema KD
def g2_4():
    g = Gambar("g2_4", W, 236, ukuran=9)
    g.kotak("dl", 150, 4, 98, 22, ["Data latih (citra)"])
    # teacher
    g.wadah("T", 4, 46, 98, 132, "§*Teacher* (beku)§")
    g.kotak("tf", 10, 68, 86, 30, ["Lapisan tengah", "(fitur)"], induk="T")
    g.kotak("tl", 10, 108, 86, 22, ["Keluaran (*logit*)"], induk="T")
    g.kotak("ts", 10, 140, 86, 30, ["*Soft target*", "(*softmax*, suhu T)"], induk="T")
    # loss distilasi
    g.wadah("L", 118, 46, 94, 132, "§*Loss* distilasi§")
    g.kotak("lf", 126, 68, 78, 30, ["Berbasis fitur"], induk="L")
    g.kotak("lr", 126, 140, 78, 30, ["Berbasis respons"], induk="L")
    # student
    g.wadah("S", 228, 46, 98, 132, "§*Student*§")
    g.kotak("sf", 234, 68, 86, 30, ["Lapisan tengah", "(fitur)"], induk="S")
    g.kotak("sl", 234, 108, 86, 22, ["Keluaran (*logit*)"], induk="S")
    g.kotak("sp", 234, 140, 86, 30, ["Prediksi lunak", "(*softmax*, suhu T)"], induk="S")
    # kolom kanan
    g.kotak("lb", 342, 56, 51, 22, ["Label"])
    g.kotak("ll", 342, 104, 51, 30, ["*Loss* label", "(T = 1)"])
    g.kotak("lt", 186, 200, 80, 28, ["*Loss* total"], tebal=True)
    # panah
    g.panah([g.p("dl", "l"), (g.cx("tf") + 28, 15), (g.cx("tf") + 28, 68)], sumber="dl", target="tf")
    g.panah([g.p("dl", "r"), (g.cx("sf") + 28, 15), (g.cx("sf") + 28, 68)], sumber="dl", target="sf")
    g.panah([g.p("tf", "b"), g.p("tl", "t")], sumber="tf", target="tl")
    g.panah([g.p("tl", "b"), g.p("ts", "t")], sumber="tl", target="ts")
    g.panah([g.p("sf", "b"), g.p("sl", "t")], sumber="sf", target="sl")
    g.panah([g.p("sl", "b"), g.p("sp", "t")], sumber="sl", target="sp")
    g.panah([g.p("tf", "r"), g.p("lf", "l")], sumber="tf", target="lf")
    g.panah([g.p("sf", "l"), g.p("lf", "r")], sumber="sf", target="lf")
    g.panah([g.p("ts", "r"), g.p("lr", "l")], sumber="ts", target="lr")
    g.panah([g.p("sp", "l"), g.p("lr", "r")], sumber="sp", target="lr")
    g.panah([g.p("lb", "b"), g.p("ll", "t")], sumber="lb", target="ll")
    g.panah([g.p("sl", "r"), g.p("ll", "l")], sumber="sl", target="ll")
    g.panah([g.p("L", "b", f=(200 - 118) / 94), g.p("lt", "t", f=(200 - 186) / 80)], sumber="L", target="lt")
    g.panah([g.p("ll", "b"), (g.cx("ll"), g.cy("lt")), g.p("lt", "r")], sumber="ll", target="lt")
    g.panah([g.p("lt", "t", f=0.72), g.p("S", "b", f=(g.node["lt"]["x"] + 0.72 * 80 - 228) / 98)], dash=True,
            sumber="lt", target="S")
    g.teks(g.node["lt"]["x"] + 0.72 * 80 + 4, 191, "pembaruan bobot *student*", rata="kiri", ukuran=8.5)
    return g


# ----------------------------------------------------------------------------------------------- 3.1 alir penelitian
def g3_1():
    g = Gambar("g3_1", W, 400, ukuran=8.5)
    xs = 182
    def mid(id, y, teks, w=None, h=None, **kw):
        n = g.kotak(id, 0, y, w, h, teks, **kw)
        n["x"] = xs - n["w"] / 2
        return n
    y = 2
    mid("mulai", y, ["Mulai"], w=64, h=17, jenis="term")
    y += 17 + 12
    g.kotak("sp", 0, y, None, None, ["Studi pustaka", "~Subbab 3.3.1, Bab 2"])
    g.kotak("pd", 0, y, None, None, ["Pengumpulan dan audit himpunan data", "~Subbab 3.4.3, pemeriksaan keutuhan"])
    wmax = max(g.node["sp"]["w"], g.node["pd"]["w"])
    g.node["sp"]["w"] = g.node["pd"]["w"] = wmax
    g.node["sp"]["x"] = xs - 8 - wmax
    g.node["pd"]["x"] = xs + 8
    hr = g.node["sp"]["h"]
    y += hr + 12
    mid("ak", y, ["Analisis kebutuhan (Subbab 3.3.2, Bab 4)"])
    y += g.node["ak"]["h"] + 9
    mid("ps", y, ["Perancangan sistem (Subbab 3.3.3, Subbab 5.1)"])
    y += g.node["ps"]["h"] + 11
    # implementasi
    yi = y
    g.wadah("im", 30, yi, 304, 88, "§Implementasi§ (Subbab 3.3.4, Subbab 5.2)", dash=True)
    yb = yi + 30
    g.kotak("tr", 38, yb, 120, 50, ["Pelatihan dan seleksi", "model di server", "~*teacher*, *supervised*,",
                                    "~KD murni, KD hibrida"], induk="im")
    g.kotak("nd", 218, yb, 108, 50, ["*Node* deteksi ROS 2", "di OP3", "~*checkpoint* terpilih,",
                                     "~FP32 pada CPU"], induk="im")
    g.kotak("tb", 342, yb, 52, 50, ["Pengujian", "tambahan", "~Lampiran G"], dash=True)
    y = yi + 88 + 12
    # pengujian
    yp = y
    hpg = 22 + 20 + 14 + 29 + 12
    g.wadah("pg", 2, yp, 360, hpg, "§Pengujian§ (Subbab 3.3.5, Bab 6)", dash=True)
    mid("pf", yp + 22, ["Pengujian fungsional (Subbab 6.1, KF-01 sampai KNF-01)"], induk="pg")
    yr = yp + 22 + g.node["pf"]["h"] + 14
    tx = [["mAP", "~Subbab 6.2, RM 1"], ["*Precision*, *recall*, F1", "~Subbab 6.3, RM 2"],
          ["Latensi dan FPS", "~Subbab 6.4, RM 3"], ["CPU dan RAM", "~Subbab 6.5, RM 4"]]
    ws = [70, 106, 80, 78]
    xx = 8
    for i in range(4):
        g.kotak(f"u{i}", xx, yr, ws[i], 29, tx[i], induk="pg")
        xx += ws[i] + 6
    y = yp + hpg + 18
    mid("an", y, ["Analisis dan penarikan kesimpulan (Subbab 3.3.6, Bab 7)"])
    y += g.node["an"]["h"] + 10
    mid("sl", y, ["Selesai"], w=64, h=17, jenis="term")
    g.H = y + 17 + 2
    # panah
    ybus = g.node["sp"]["y"] - 7
    mb = g.p("mulai", "b")
    for k in ("sp", "pd"):
        g.panah([mb, (xs, ybus), (g.cx(k), ybus), g.p(k, "t")], target=k)
    yb2 = g.node["sp"]["y"] + hr + 7
    for k in ("sp", "pd"):
        g.panah([g.p(k, "b"), (g.cx(k), yb2), (xs, yb2), g.p("ak", "t")], sumber=k, target="ak")
    g.panah([g.p("ak", "b"), g.p("ps", "t")], sumber="ak", target="ps")
    g.panah([g.p("ps", "b"), g.p("im", "t", f=(xs - 30) / 304)], sumber="ps", target="im")
    ya = g.cy("tr")
    g.panah([g.p("tr", "r", f=0.5), g.p("nd", "l", f=0.5)], sumber="tr", target="nd")
    g.teks((158 + 218) / 2, ya - 5, "*checkpoint* .pt", ukuran=8)
    xt = g.cx("tr")
    yr_ = yi + 23
    g.panah([(xt, yb), (xt, yr_), (338, yr_), (338, g.cy("tb")), g.p("tb", "l")], dash=True, sumber="tr", target="tb")
    g.panah([g.p("im", "b", f=(xs - 30) / 304), g.p("pg", "t", f=(xs - 2) / 360)], sumber="im", target="pg")
    ybf = yr - 8
    for i in range(4):
        g.panah([g.p("pf", "b"), (xs, ybf), (g.cx(f"u{i}"), ybf), g.p(f"u{i}", "t")], sumber="pf", target=f"u{i}")
    ybm = yp + hpg + 9
    for i in range(4):
        g.panah([g.p(f"u{i}", "b"), (g.cx(f"u{i}"), ybm), (xs, ybm), g.p("an", "t")], sumber=f"u{i}", target="an")
    xr = g.node["tb"]["x"] + 0.8 * g.node["tb"]["w"]
    g.panah([g.p("tb", "b", f=0.8), (xr, g.cy("an")), g.p("an", "r")], dash=True, sumber="tb", target="an")
    g.panah([g.p("an", "b"), g.p("sl", "t")], sumber="an", target="sl")
    return g


# ----------------------------------------------------------------------------------------------- 5.1 blok sistem
def g5_1():
    g = Gambar("g5_1", W, 246, ukuran=8)
    g.kotak("srv", 188, 4, 150, 28, ["Server laboratorium (GPU NVIDIA L40):", "pelatihan KD dan seleksi model"], dash=True)
    g.wadah("ms", 4, 66, 76, 90, "§Masukan§")
    g.kotak("cam", 10, 87, 64, 58, ["Kamera", "Logitech C920", "(USB)", "640 × 480", "piksel"], induk="ms")
    g.wadah("pr", 96, 48, 230, 194, "§Proses pada robot ROBOTIS OP3§")
    g.wadah("ko", 102, 68, 214, 118, "§*Komputer onboard* Intel NUC12WSHi5 (CPU)§", dash=True, induk="pr")
    g.kotak("nk", 108, 91, 66, 50, ["*Node* kamera", "(*publish*", "citra)"], induk="ko")
    g.kotak("nd", 222, 91, 86, 50, ["*Node* deteksi:", "*student* YOLO11", "skala t (FP32) dan", "pelacak BoT-SORT"], induk="ko")
    g.kotak("om", 108, 152, 66, 28, ["op3_manager", "(*gait*)"], induk="ko")
    g.kotak("oc", 108, 198, 150, 34, ["OpenCR 1.0 dan 20 *servo*", "DYNAMIXEL XM430-W350-R"], induk="pr")
    g.wadah("kl", 334, 48, 59, 194, "§Keluaran§")
    tt = [["Hasil", "deteksi", "(kelas,", "kotak, ID)"], ["*Preview*", "beranotasi", "(laptop,", "SSH)"],
          ["Log CSV", "per *frame*", "dan metadata", "JSON"]]
    for i in range(3):
        g.kotak(f"k{i}", 338, 72 + 52 * i, 51, 44, tt[i], induk="kl")
    yc = 116
    g.panah([(74, yc), (108, yc)], sumber="cam", target="nk")
    g.panah([(174, yc), (222, yc)], sumber="nk", target="nd")
    g.teks(198, yc - 15, "/thesis/", ukuran=7.5)
    g.teks(198, yc - 5, "image_raw", ukuran=7.5)
    g.panah([g.p("om", "b"), g.p("oc", "t", f=(141 - 108) / 150)], sumber="om", target="oc")
    g.teks(147, 192, "perintah sendi", rata="kiri", ukuran=7.5)
    xd = 292
    g.panah([(xd, 32), (xd, 91)], dash=True, target="nd", sumber="srv")
    g.teks(xd - 5, 44, "berkas *checkpoint* .pt", rata="kanan", ukuran=7.5)
    xb = 322
    g.panah([(308, yc), (xb, yc)], sumber="nd", ujung=False)
    g.panah([(xb, yc), (xb, 94)], ujung=False)
    g.panah([(xb, yc), (xb, 198)], ujung=False)
    for i in range(3):
        yy = 94 + 52 * i
        g.panah([(xb, yy), (338, yy)], target=f"k{i}")
    return g


# ----------------------------------------------------------------------------------------------- 5.10 arsitektur lapisan
def g5_10():
    g = Gambar("g5_10", W, 324, ukuran=8)
    ys = [24, 75, 126, 177, 228]
    h = 39
    g.wadah("BB", 4, 4, 100, 276, "§*Backbone*§")
    g.wadah("NK", 110, 4, 210, 276, "§*Neck*§")
    g.wadah("HD", 326, 4, 67, 276, "§*Head*§")
    bt = [["Citra masukan", "640 × 640 × 3"], ["Lapisan 0–2", "Conv, Conv, C3k2", "160 × 160 | 64 / 32"],
          ["Lapisan 3–4", "Conv, C3k2", "80 × 80 | 128 / 64"], ["Lapisan 5–6", "Conv, C3k2", "40 × 40 | 128 / 64"],
          ["Lapisan 7–10", "Conv, C3k2, SPPF, C2PSA", "20 × 20 | 256 / 128"]]
    for i in range(5):
        g.kotak(f"b{i}", 8, ys[i], 92, h, bt[i], induk="BB")
    g.kotak("n14", 116, ys[2], 92, h, ["Lapisan 14–16", "*Upsample*, *Concat*, C3k2", "80 × 80 | 64 / 32"], induk="NK")
    g.kotak("n11", 116, ys[3], 92, h, ["Lapisan 11–13", "*Upsample*, *Concat*, C3k2", "40 × 40 | 128 / 64"], induk="NK")
    g.kotak("n17", 220, ys[3], 92, h, ["Lapisan 17–19", "Conv, *Concat*, C3k2", "40 × 40 | 128 / 64"], induk="NK")
    g.kotak("n20", 220, ys[4], 92, h, ["Lapisan 20–22", "Conv, *Concat*, C3k2", "20 × 20 | 256 / 128"], induk="NK")
    for i, (k, s) in enumerate((("P3", "80 × 80"), ("P4", "40 × 40"), ("P5", "20 × 20"))):
        g.kotak(k, 332, ys[2 + i], 55, h, [f"Detect {k}", s], induk="HD")
    for i in range(4):
        g.panah([g.p(f"b{i}", "b"), g.p(f"b{i+1}", "t")], sumber=f"b{i}", target=f"b{i+1}")
    g.panah([g.p("b2", "r"), g.p("n14", "l")], sumber="b2", target="n14")
    g.panah([g.p("b3", "r", f=0.35), g.p("n11", "l", f=0.35)], sumber="b3", target="n11")
    y_a = ys[3] + 0.35 * h
    g.panah([g.p("b4", "r", f=0.35), (106, ys[4] + 0.35 * h), (106, ys[3] + 0.78 * h), g.p("n11", "l", f=0.78)],
            sumber="b4", target="n11")
    g.panah([g.p("b4", "r", f=0.78), g.p("n20", "l", f=0.78)], sumber="b4", target="n20")
    g.panah([g.p("n11", "t"), g.p("n14", "b")], sumber="n11", target="n14")
    g.panah([g.p("n11", "r"), g.p("n17", "l")], sumber="n11", target="n17")
    g.panah([g.p("n14", "r", f=0.7), (g.cx("n17"), ys[2] + 0.7 * h), g.p("n17", "t")], sumber="n14", target="n17")
    g.panah([g.p("n17", "b"), g.p("n20", "t")], sumber="n17", target="n20")
    g.panah([g.p("n14", "r", f=0.25), g.p("P3", "l", f=0.25)], sumber="n14", target="P3")
    g.panah([g.p("n17", "r"), g.p("P4", "l")], sumber="n17", target="P4")
    g.panah([g.p("n20", "r"), g.p("P5", "l")], sumber="n20", target="P5")
    g.teks(198.5, 296, "Kanal ditulis sebagai *teacher* YOLO11n / *student* YOLO11 skala t. Kanal kotak 64 = 4 tepi × 16 *bin* DFL;", ukuran=8)
    g.teks(198.5, 307, "kanal kelas 3; ketiga skala menghasilkan 80² + 40² + 20² = 8.400 titik prediksi.", ukuran=8)
    g.H = 314
    return g


# ----------------------------------------------------------------------------------------------- 5.11 satu langkah KD hibrida
def g5_11():
    g = Gambar("g5_11", W, 336, ukuran=8.5)
    g.kotak("bt", 8, 110, 40, 36, ["*Batch*", "citra", "TRAIN"])
    g.kotak("lb", 4, 304, 46, 26, ["Label", "TRAIN"])
    g.wadah("T", 62, 4, 144, 108, "§*Teacher* YOLO11n (beku)§")
    g.kotak("tf", 68, 26, 132, 30, ["Fitur *neck*", "P3, P4, P5"], induk="T")
    g.kotak("th", 68, 68, 132, 36, ["*Head* Detect", "kotak b_{t}", "*logit* z_{t}"], induk="T")
    g.wadah("S", 62, 128, 144, 162, "§*Student* YOLO11 skala t§")
    g.kotak("pj", 68, 150, 132, 34, ["*Projector*", "Conv 1×1, ReLU, Conv 1×1"], induk="S")
    g.kotak("sf", 68, 200, 132, 30, ["Fitur *neck*", "P3, P4, P5"], induk="S")
    g.kotak("sh", 68, 246, 132, 36, ["*Head* Detect", "kotak b_{s}", "*logit* z_{s}"], induk="S")
    g.wadah("LS", 252, 4, 141, 300, "§*Loss*§")
    X, Wd = 258, 110
    g.kotak("bw", X, 26, Wd, 36, ["Bobot titik w_{i}", "~(skor kelas *teacher*)", "~(Pers. 5.1)"], induk="LS")
    g.kotak("lf", X, 70, Wd, 28, ["L_{fitur}: L2 berbobot", "(Pers. 5.2)"], induk="LS")
    g.kotak("lk", X, 106, Wd, 28, ["L_{kotak}: Smooth L1", "(Pers. 5.3)"], induk="LS")
    g.kotak("lc", X, 142, Wd, 28, ["L_{kelas}: BCE, T = 2", "(Pers. 5.4)"], induk="LS")
    g.kotak("lm", X, 178, Wd, 42, ["L_{murni} = λ_{f}ΣL_{fitur}", "+ λ_{b}L_{kotak} + λ_{c}L_{kelas}", "(Pers. 5.5)"], induk="LS")
    g.kotak("ld", X, 228, Wd, 28, ["L_{det}: *loss* berlabel", "Ultralytics"], induk="LS")
    g.kotak("lh", X, 266, Wd, 30, ["§L_{hibrida} = L_{det} + L_{murni}§", "(Pers. 5.6)"], induk="LS", tebal=True)
    # masukan
    g.panah([(48, 128), (56, 128), (56, 41), (68, 41)], sumber="bt", target="tf")
    g.panah([(56, 128), (56, 215), (68, 215)], target="sf")
    g.panah([g.p("tf", "b"), g.p("th", "t")], sumber="tf", target="th")
    g.panah([g.p("sf", "t"), g.p("pj", "b")], sumber="sf", target="pj")
    g.panah([g.p("sf", "b"), g.p("sh", "t")], sumber="sf", target="sh")
    # jalur ke loss
    xc, xa, xb, xd, xe = 212, 220, 228, 236, 244
    XL = X
    g.panah([(200, 86), (xa, 86), (xa, 44), (XL, 44)], sumber="th", target="bw")
    g.panah([(xa, 86), (xa, 150)], ujung=False)
    g.panah([(xa, 114), (XL, 114)], target="lk")
    g.panah([(xa, 150), (XL, 150)], target="lc")
    g.panah([(200, 41), (xb, 41), (xb, 80), (XL, 80)], sumber="tf", target="lf")
    g.panah([(200, 167), (xc, 167), (xc, 90), (XL, 90)], sumber="pj", target="lf")
    g.panah([(200, 264), (xd, 264), (xd, 126), (XL, 126)], sumber="sh", target="lk")
    g.panah([(xd, 162), (XL, 162)], target="lc")
    g.panah([(xd, 236), (XL, 236)], target="ld")
    g.panah([g.p("lb", "r"), (xe, 317), (xe, 248), (XL, 248)], sumber="lb", target="ld")
    # di dalam loss
    g.panah([g.p("bw", "b"), g.p("lf", "t")], sumber="bw", target="lf")
    xr1, xr2 = X + Wd + 8, X + Wd + 16
    for k, yy in (("lf", 84), ("lk", 120), ("lc", 156)):
        g.panah([(X + Wd, yy), (xr1, yy), (xr1, 190)], sumber=k, ujung=False)
    g.panah([(xr1, 190), (X + Wd, 190)], target="lm")
    g.panah([(X + Wd, 210), (xr2, 210), (xr2, 281), (X + Wd, 281)], sumber="lm", target="lh")
    g.panah([g.p("ld", "b"), g.p("lh", "t")], sumber="ld", target="lh")
    g.panah([(XL, 281), (206, 281)], dash=True, sumber="lh", target="S")
    g.teks(322, 317, "Garis putus-putus: propagasi balik,", ukuran=8)
    g.teks(322, 328, "hanya memperbarui *student* dan *projector*.", ukuran=8)
    return g


# ----------------------------------------------------------------------------------------------- 5.12 alir pelatihan
def g5_12():
    g = Gambar("g5_12", W, 300, ukuran=8.5)
    xl, xr = 76, 268
    def mid(id, xc, y, teks, **kw):
        n = g.kotak(id, 0, y, kw.pop("w", None), kw.pop("h", None), teks, **kw)
        n["x"] = xc - n["w"] / 2
        return n
    y = 2
    g.kotak("m", xl - 30, y, 60, 17, ["Mulai"], jenis="term")
    y += 17 + 12
    mid("au", xl, y, ["Audit himpunan data dan", "pemeriksaan keutuhan", "~TRAIN 4.600, VAL 1.213, TEST 592 citra"])
    y += g.node["au"]["h"] + 12
    mid("mt", xl, y, ["Muat *teacher* YOLO11n", "FP32 (beku)"])
    y += g.node["mt"]["h"] + 12
    mid("lt", xl, y, ["Latih varian *student* dengan", "*seed* 42, resep sama, 100 *epoch*",
                      "~*supervised*, KD murni, KD hibrida fitur,", "~KD hibrida penuh, dan KD murni",
                      "~berbobot lokasi *teacher*"])
    y += g.node["lt"]["h"] + 12
    mid("ev", xl, y, ["Evaluasi pada VAL"])
    y += g.node["ev"]["h"] + 12
    mid("dc", xl, y, ["Varian KD terbaik", "menurut aturan", "seleksi VAL?"], jenis="dec", w=128, h=58)
    yd = g.cy("dc")
    g.kotak("td", 168, yd - 24, 84, 48, ["Tidak diteruskan", "~KD murni berbobot", "~lokasi *teacher*,", "~KD hibrida fitur"],
            dash=True)
    y += 58 + 14
    g.kotak("cA", xl - 10, y, 20, 20, ["A"], jenis="conn")
    # kolom kanan
    g.kotak("cB", xr - 10, 2, 20, 20, ["A"], jenis="conn")
    y2 = 2 + 20 + 12
    mid("lu", xr, y2, ["Latih ulang dengan *seed* 1337", "dan 2025", "~*supervised*, KD murni, KD hibrida"])
    y2 += g.node["lu"]["h"] + 12
    mid("ps", xr, y2, ["Pilih *seed* dengan", "mAP50-95 VAL tertinggi", "~KD hibrida *seed* 1337"])
    g.kotak("pt", 340, y2 - 2, 53, 48, ["Pengujian", "tambahan", "pada VAL", "~Lampiran G"], dash=True)
    y2 += g.node["ps"]["h"] + 22
    g.kotak("ea", 196, y2, 88, 50, ["Evaluasi akhir", "pada TEST", "~tidak dipakai", "~untuk seleksi"])
    g.kotak("sc", 296, y2, 96, 50, ["Salin *checkpoint*", ".pt ke OP3", "~periksa keutuhan"])
    y2 += 50 + 14
    g.kotak("sl", 0, y2, 60, 17, ["Selesai"], jenis="term")
    g.node["sl"]["x"] = (g.cx("ea") + g.cx("sc")) / 2 - 30
    g.H = max(y + 22, y2 + 19)
    # panah kiri
    for a, b in (("m", "au"), ("au", "mt"), ("mt", "lt"), ("lt", "ev"), ("ev", "dc")):
        g.panah([g.p(a, "b"), g.p(b, "t")], sumber=a, target=b)
    g.panah([g.p("dc", "r"), g.p("td", "l")], dash=True, sumber="dc", target="td")
    g.teks((g.node["dc"]["x"] + 128 + 168) / 2 - 4, yd - 3, "Tidak", ukuran=8)
    g.panah([g.p("dc", "b"), g.p("cA", "t")], sumber="dc", target="cA")
    g.teks(xl + 4, g.node["dc"]["y"] + 58 + 9, "Ya", rata="kiri", ukuran=8)
    # panah kanan
    g.panah([g.p("cB", "b"), g.p("lu", "t", f=0.5 + (xr - g.cx("lu")) / g.node["lu"]["w"])], sumber="cB", target="lu")
    g.panah([g.p("lu", "b"), g.p("ps", "t")], sumber="lu", target="ps")
    g.panah([g.p("ps", "r"), g.p("pt", "l", f=(g.cy("ps") - g.node["pt"]["y"]) / 48)], dash=True, sumber="ps", target="pt")
    yb = g.node["ps"]["y"] + g.node["ps"]["h"] + 11
    for k in ("ea", "sc"):
        g.panah([g.p("ps", "b"), (g.cx("ps"), yb), (g.cx(k), yb), g.p(k, "t")], sumber="ps", target=k)
    ym = g.node["ea"]["y"] + 50 + 7
    for k in ("ea", "sc"):
        g.panah([g.p(k, "b"), (g.cx(k), ym), (g.cx("sl"), ym), g.p("sl", "t")], sumber=k, target="sl")
    return g


# ----------------------------------------------------------------------------------------------- 5.13 alir node deteksi
def g5_13():
    g = Gambar("g5_13", W, 300, ukuran=8.5)
    xl, xr = 79, 308
    def mid(id, xc, y, teks, **kw):
        n = g.kotak(id, 0, y, kw.pop("w", None), kw.pop("h", None), teks, **kw)
        n["x"] = xc - n["w"] / 2
        return n
    y = 2
    mid("m", xl, y, ["Mulai"], w=60, h=17, jenis="term")
    y += 17 + 11
    mid("bp", xl, y, ["Baca parameter *node*"], jenis="para")
    y += g.node["bp"]["h"] + 11
    mid("pk", xl, y, ["Periksa keutuhan *checkpoint*", "terhadap *model registry* dan", "urutan kelas (0 bola, 1 gawang,",
                      "2 robot)"], w=146)
    y += g.node["pk"]["h"] + 12
    mid("vd", xl, y, ["Valid?"], jenis="dec", w=64, h=36)
    yv = g.cy("vd")
    g.kotak("er", 148, yv - 15, 76, 30, ["Hentikan *node*", "dengan pesan galat"])
    g.kotak("se", 0, yv + 32, 60, 17, ["Selesai"], jenis="term")
    g.node["se"]["x"] = g.cx("er") - 30
    y += 36 + 14
    mid("ml", xl, y, ["Muat model, atur *thread* PyTorch", "(4 *thread* operasi, 2 *thread*", "antaroperasi), tulis metadata JSON",
                      "awal, *subscribe* /thesis/image_raw"], w=142)
    y += g.node["ml"]["h"] + 12
    g.kotak("cA", xl - 10, y, 20, 20, ["A"], jenis="conn")
    # kanan
    g.kotak("cB", xr - 10, 2, 20, 20, ["A"], jenis="conn")
    y2 = 34
    mid("tf", xr, y2, ["Terima satu *frame* citra"], jenis="para")
    y2 += g.node["tf"]["h"] + 11
    mid("kv", xr, y2, ["Konversi citra (cv_bridge),", "inferensi Ultralytics (*letterbox* 640,",
                       "*confidence* 0,25, NMS IoU 0,45),", "asosiasi ID objek dengan BoT-SORT"], w=156)
    y2 += g.node["kv"]["h"] + 11
    mid("pb", xr, y2, ["*Publish* Detection2DArray", "dan *preview*"], jenis="para")
    y2 += g.node["pb"]["h"] + 11
    mid("ct", xr, y2, ["Catat waktu tahap, CPU, RSS,", "dan jumlah deteksi ke CSV", "(*frame warm-up* ditandai)"], w=146)
    y2 += g.node["ct"]["h"] + 12
    mid("mw", xr, y2, ["*Measurement window*", "selesai?"], jenis="dec", w=118, h=48)
    ymw = g.cy("mw")
    y2 += 48 + 14
    mid("pm", xr, y2, ["Perbarui metadata JSON", "(FPS efektif, durasi)"], jenis="para")
    y2 += g.node["pm"]["h"] + 12
    mid("sr", xr, y2, ["Selesai"], w=60, h=17, jenis="term")
    g.H = max(y + 22, y2 + 19)
    # panah
    for a, b in (("m", "bp"), ("bp", "pk"), ("pk", "vd")):
        g.panah([g.p(a, "b"), g.p(b, "t")], sumber=a, target=b)
    g.panah([g.p("vd", "r"), g.p("er", "l")], sumber="vd", target="er")
    g.teks(129, yv - 3, "Tidak", ukuran=8)
    g.panah([g.p("er", "b"), g.p("se", "t")], sumber="er", target="se")
    g.panah([g.p("vd", "b"), g.p("ml", "t")], sumber="vd", target="ml")
    g.teks(xl + 4, yv + 18 + 12, "Ya", rata="kiri", ukuran=8)
    g.panah([g.p("ml", "b"), g.p("cA", "t")], sumber="ml", target="cA")
    g.panah([g.p("cB", "b"), g.p("tf", "t")], sumber="cB", target="tf")
    for a, b in (("tf", "kv"), ("kv", "pb"), ("pb", "ct"), ("ct", "mw"), ("mw", "pm"), ("pm", "sr")):
        g.panah([g.p(a, "b"), g.p(b, "t")], sumber=a, target=b)
    g.teks(xr + 4, ymw + 24 + 11, "Ya", rata="kiri", ukuran=8)
    xloop = 389
    ytf = g.cy("tf")
    g.panah([g.p("mw", "r"), (xloop, ymw), (xloop, ytf), (g.node["tf"]["x"] + g.node["tf"]["w"] - 4.5, ytf)],
            sumber="mw", target="tf")
    g.teks(g.node["mw"]["x"] + 118 + 10, ymw - 3, "Tidak", ukuran=8)
    return g


# ----------------------------------------------------------------------------------------------- 5.14 komunikasi topic
def g5_14():
    g = Gambar("g5_14", W, 236, ukuran=9)
    xl = 140
    def el(id, xc, y, teks, w, h=30):
        n = g.kotak(id, xc - w / 2, y, w, h, teks, jenis="elips")
        return n
    def tp(id, xc, y, teks, w, h=30):
        return g.kotak(id, xc - w / 2, y, w, h, teks)
    el("cam", xl, 4, ["*Node* kamera USB"], 124, 28)
    tp("t1", xl, 52, ["/thesis/image_raw", "~sensor_msgs/Image"], 124)
    el("det", xl, 102, ["op3_pytorch_detector"], 140, 30)
    tp("t2", 74, 154, ["/vision/detections", "~vision_msgs/Detection2DArray"], 140)
    tp("t3", 216, 154, ["/vision/debug_image", "~sensor_msgs/Image"], 118)
    el("vw", 216, 202, ["Penampil *preview*", "(laptop, SSH)"], 118, 32)
    el("sk", 333, 4, ["Skrip uji kondisi", "berjalan"], 112, 32)
    tp("t4", 333, 52, ["/robotis/walking/command"], 118, 24)
    el("mg", 333, 102, ["op3_manager"], 100, 28)
    g.teks(333, 176, "Elips: *node* ROS 2", ukuran=8.5)
    g.teks(333, 188, "Persegi panjang: *topic* ROS 2", ukuran=8.5)
    for a, b in (("cam", "t1"), ("t1", "det"), ("t3", "vw"), ("sk", "t4"), ("t4", "mg")):
        g.panah([g.p(a, "b"), g.p(b, "t", f=0.5 + (g.cx(a) - g.cx(b)) / g.node[b]["w"])], sumber=a, target=b)
    yb = 140
    for k in ("t2", "t3"):
        g.panah([g.p("det", "b"), (g.cx("det"), yb), (g.cx(k), yb), g.p(k, "t")], sumber="det", target=k)
    g.H = 238
    return g


ALL = [("g2_3", g2_3), ("g2_4", g2_4), ("g3_1", g3_1), ("g5_1", g5_1), ("g5_10", g5_10), ("g5_11", g5_11),
       ("g5_12", g5_12), ("g5_13", g5_13), ("g5_14", g5_14)]

if __name__ == "__main__":
    import sys
    sel = sys.argv[1:] or [n for n, _ in ALL]
    for n, f in ALL:
        if n in sel:
            g = f()
            g.tulis("/tmp/v84")
            print(n, g.W, round(g.H, 1))
