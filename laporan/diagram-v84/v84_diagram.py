"""Kerangka penggambar diagram hitam-putih v84.

Satu spesifikasi menghasilkan tiga keluaran: SVG, PNG (untuk naskah), dan XML draw.io (untuk disunting).
Satuan koordinat adalah poin pada ukuran akhir di naskah (1 pt = 1/72 inci), sehingga ukuran huruf pada gambar
sama dengan ukuran huruf yang tertera di sini.

Penanda teks: *miring*, §tebal§, _{subskrip}. Baris yang diawali "~" berukuran lebih kecil.
"""
import base64
import re
import subprocess
import zlib
from urllib.parse import quote
from xml.sax.saxutils import escape

from PIL import ImageFont

FONT = "Carlito"
DIR = "/usr/share/fonts/truetype/crosextra/"
_FILES = {(0, 0): "Carlito-Regular.ttf", (1, 0): "Carlito-Italic.ttf",
          (0, 1): "Carlito-Bold.ttf", (1, 1): "Carlito-BoldItalic.ttf"}
_cache = {}


def _font(i, b):
    k = (i, b)
    if k not in _cache:
        _cache[k] = ImageFont.truetype(DIR + _FILES[k], 100)
    return _cache[k]


def runs(s):
    """Pecah teks bertanda menjadi (teks, miring, tebal, sub)."""
    out, i, it, bd, buf = [], 0, 0, 0, ""
    def flush(sub=0):
        nonlocal buf
        if buf:
            out.append((buf, it, bd, sub))
            buf = ""
    while i < len(s):
        c = s[i]
        if c == "*":
            flush(); it ^= 1
        elif c == "§":
            flush(); bd ^= 1
        elif c == "_" and s[i + 1:i + 2] == "{":
            j = s.index("}", i)
            flush()
            buf = s[i + 2:j]
            flush(1)
            i = j
        else:
            buf += c
        i += 1
    flush()
    return out


def lebar_baris(s, size):
    w = 0.0
    for t, it, bd, sub in runs(s):
        f = _font(it, bd)
        sz = size * (0.72 if sub else 1)
        w += f.getlength(t) * sz / 100
    return w


def ukuran_baris(s, size):
    return size * 0.9 if s.startswith("~") else size


def bersih(s):
    return s[1:] if s.startswith("~") else s


class Gambar:
    def __init__(self, nama, lebar_pt, tinggi_pt, ukuran=9.5):
        self.nama, self.W, self.H, self.fs = nama, lebar_pt, tinggi_pt, ukuran
        self.node = {}
        self.urut = []
        self.garis = []
        self.teks_bebas = []
        self.lh = 1.2
        self._n = 0

    # ------------------------------------------------------------------ simpul
    def kotak(self, id, x, y, w=None, h=None, teks=(), jenis="box", dash=False, tebal=False, induk=None,
              judul=None, pad=7, rata="tengah", ukuran=None):
        fs = ukuran or self.fs
        if isinstance(teks, str):
            teks = teks.split("\n")
        teks = list(teks)
        if w is None:
            w = max(lebar_baris(bersih(t), ukuran_baris(t, fs)) for t in teks) + 2 * pad
            if jenis == "dec":
                w *= 1.5
            if jenis == "para":
                w += 18
            if jenis == "term":
                w += 6
        if h is None:
            h = sum(ukuran_baris(t, fs) * self.lh for t in teks) + 2 * 5
            if jenis == "dec":
                h *= 1.5
        n = dict(id=id, x=x, y=y, w=w, h=h, teks=teks, jenis=jenis, dash=dash, tebal=tebal, induk=induk,
                 judul=judul, rata=rata, fs=fs)
        self.node[id] = n
        self.urut.append(id)
        return n

    def wadah(self, id, x, y, w, h, judul, dash=False, induk=None, isi=True):
        n = self.kotak(id, x, y, w, h, [], jenis="wadah", dash=dash, induk=induk, judul=judul)
        return n

    def p(self, id, sisi, f=0.5, dx=0, dy=0):
        n = self.node[id]
        if sisi == "t":
            return (n["x"] + n["w"] * f + dx, n["y"] + dy)
        if sisi == "b":
            return (n["x"] + n["w"] * f + dx, n["y"] + n["h"] + dy)
        if sisi == "l":
            return (n["x"] + dx, n["y"] + n["h"] * f + dy)
        if sisi == "r":
            return (n["x"] + n["w"] + dx, n["y"] + n["h"] * f + dy)
        raise ValueError(sisi)

    def cx(self, id):
        n = self.node[id]
        return n["x"] + n["w"] / 2

    def cy(self, id):
        n = self.node[id]
        return n["y"] + n["h"] / 2

    # ------------------------------------------------------------------ garis
    def panah(self, titik, dash=False, sumber=None, target=None, label=None, lpos=None, lrata="tengah",
              ujung=True, tebal=False):
        self.garis.append(dict(t=[tuple(map(float, q)) for q in titik], dash=dash, s=sumber, d=target,
                               label=label, lpos=lpos, lrata=lrata, ujung=ujung, tebal=tebal))

    def teks(self, x, y, s, rata="tengah", ukuran=None):
        self.teks_bebas.append((x, y, s, rata, ukuran or self.fs))

    # ------------------------------------------------------------------ SVG
    def _tspans(self, s, size, x, anchor_dx=0):
        out, pend = "", 0.0
        for t, it, bd, sub in runs(s):
            attr = ""
            if it:
                attr += ' font-style="italic"'
            if bd:
                attr += ' font-weight="bold"'
            if sub:
                d = size * 0.2
                out += f'<tspan{attr} font-size="{size*0.72:.2f}" dy="{d + pend:.2f}">{escape(t)}</tspan>'
                pend = -d
            else:
                dy = f' dy="{pend:.2f}"' if pend else ""
                out += f'<tspan{attr}{dy}>{escape(t)}</tspan>'
                pend = 0.0
        return out

    def _teks_svg(self, s, x, y, size, rata="tengah"):
        anc = {"tengah": "middle", "kiri": "start", "kanan": "end"}[rata]
        return (f'<text xml:space="preserve" x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size}" text-anchor="{anc}" '
                f'fill="#000">{self._tspans(s, size, x)}</text>')

    def svg(self):
        o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.W}pt" height="{self.H}pt" '
             f'viewBox="0 0 {self.W:.2f} {self.H:.2f}">',
             '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.2" markerHeight="6.2" '
             'markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker></defs>',
             f'<rect width="{self.W:.2f}" height="{self.H:.2f}" fill="#fff"/>']
        for id in self.urut:
            n = self.node[id]
            x, y, w, h = n["x"], n["y"], n["w"], n["h"]
            sw = 1.6 if n["tebal"] else 0.75
            da = ' stroke-dasharray="4 3"' if n["dash"] else ""
            fill = "#EDEDED" if n["jenis"] == "wadah" else "#fff"
            st = f'fill="{fill}" stroke="#000" stroke-width="{sw}"{da}'
            j = n["jenis"]
            if j in ("box", "wadah"):
                o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" {st}/>')
            elif j == "term":
                o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{h/2:.2f}" {st}/>')
            elif j == "conn":
                o.append(f'<ellipse cx="{x+w/2:.2f}" cy="{y+h/2:.2f}" rx="{w/2:.2f}" ry="{h/2:.2f}" {st}/>')
            elif j == "elips":
                o.append(f'<ellipse cx="{x+w/2:.2f}" cy="{y+h/2:.2f}" rx="{w/2:.2f}" ry="{h/2:.2f}" {st}/>')
            elif j == "dec":
                o.append(f'<polygon points="{x+w/2:.2f},{y:.2f} {x+w:.2f},{y+h/2:.2f} {x+w/2:.2f},{y+h:.2f} '
                         f'{x:.2f},{y+h/2:.2f}" {st}/>')
            elif j == "para":
                k = 9
                o.append(f'<polygon points="{x+k:.2f},{y:.2f} {x+w:.2f},{y:.2f} {x+w-k:.2f},{y+h:.2f} '
                         f'{x:.2f},{y+h:.2f}" {st}/>')
            if n["judul"]:
                o.append(self._teks_svg(n["judul"], x + 7, y + 5 + n["fs"] * 0.85, n["fs"], "kiri"))
            if n["teks"]:
                tot = sum(ukuran_baris(t, n["fs"]) * self.lh for t in n["teks"])
                yy = y + (h - tot) / 2
                for t in n["teks"]:
                    sz = ukuran_baris(t, n["fs"])
                    yy += sz * self.lh
                    base = yy - sz * self.lh * 0.5 + sz * 0.34
                    if n["rata"] == "kiri":
                        o.append(self._teks_svg(bersih(t), x + 7, base, sz, "kiri"))
                    else:
                        o.append(self._teks_svg(bersih(t), x + w / 2, base, sz))
        for g in self.garis:
            pts = " ".join(f"{a:.2f},{b:.2f}" for a, b in g["t"])
            da = ' stroke-dasharray="4 3"' if g["dash"] else ""
            mk = ' marker-end="url(#a)"' if g["ujung"] else ""
            o.append(f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="{1.4 if g["tebal"] else 0.75}"'
                     f'{da}{mk} stroke-linejoin="miter"/>')
        for g in self.garis:
            if g["label"]:
                lx, ly = g["lpos"]
                w = lebar_baris(bersih(g["label"]), self.fs * 0.9)
                anc = g["lrata"]
                x0 = lx - w / 2 if anc == "tengah" else (lx if anc == "kiri" else lx - w)
                o.append(f'<rect x="{x0-2:.2f}" y="{ly-self.fs*0.8:.2f}" width="{w+4:.2f}" height="{self.fs*1.05:.2f}" fill="#fff"/>')
                o.append(self._teks_svg(bersih(g["label"]), lx, ly, self.fs * 0.9, anc))
        for x, y, s, rata, size in self.teks_bebas:
            o.append(self._teks_svg(s, x, y, size, rata))
        o.append("</svg>")
        return "\n".join(o)

    def tulis(self, folder, dpi=600):
        svg = self.svg()
        open(f"{folder}/{self.nama}.svg", "w").write(svg)
        px = int(self.W / 72 * dpi)
        subprocess.run(["rsvg-convert", "-w", str(px), "-b", "white", "-o", f"{folder}/{self.nama}.png",
                        f"{folder}/{self.nama}.svg"], check=True)
        xml = self.drawio()
        open(f"{folder}/{self.nama}.drawio", "w").write(xml)
        return xml

    # ------------------------------------------------------------------ draw.io
    @staticmethod
    def _html(s):
        o = ""
        for t, it, bd, sub in runs(s):
            t = escape(t)
            if sub:
                t = f"<sub>{t}</sub>"
            if it:
                t = f"<i>{t}</i>"
            if bd:
                t = f"<b>{t}</b>"
            o += t
        return o

    def drawio(self):
        cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
        idmap = {}
        for i, id in enumerate(self.urut):
            idmap[id] = f"n{i+2}"
        for id in self.urut:
            n = self.node[id]
            par = idmap[n["induk"]] if n["induk"] else "1"
            ox, oy = 0, 0
            if n["induk"]:
                ox, oy = self.node[n["induk"]]["x"], self.node[n["induk"]]["y"]
            j = n["jenis"]
            base = "whiteSpace=wrap;html=1;strokeColor=#000000;fontColor=#000000;fillColor=#FFFFFF;" \
                   f"fontFamily=Calibri;fontSize={n['fs']};strokeWidth={2 if n['tebal'] else 1};"
            if n["dash"]:
                base += "dashed=1;"
            if j == "box":
                st = "rounded=0;" + base
            elif j == "wadah":
                st = "rounded=0;verticalAlign=top;align=left;spacingLeft=6;fillColor=#EDEDED;container=1;collapsible=0;" + \
                     base.replace("fillColor=#FFFFFF;", "")
            elif j == "term":
                st = "rounded=1;arcSize=50;" + base
            elif j in ("conn", "elips"):
                st = "ellipse;" + base
            elif j == "dec":
                st = "rhombus;" + base
            elif j == "para":
                st = "shape=parallelogram;perimeter=parallelogramPerimeter;fixedSize=1;size=9;" + base
            if j == "wadah":
                val = self._html(n["judul"])
            else:
                val = "<br>".join(self._html(bersih(t)) if not t.startswith("~") else
                                  f'<font style="font-size: {n["fs"]*0.9:.1f}px">{self._html(bersih(t))}</font>'
                                  for t in n["teks"])
            cells.append(f'<mxCell id="{idmap[id]}" value="{escape(val, {chr(34): "&quot;"})}" style="{st}" vertex="1" '
                         f'parent="{par}"><mxGeometry x="{n["x"]-ox:.1f}" y="{n["y"]-oy:.1f}" width="{n["w"]:.1f}" '
                         f'height="{n["h"]:.1f}" as="geometry"/></mxCell>')
        for k, g in enumerate(self.garis):
            t = g["t"]
            st = "edgeStyle=none;rounded=0;html=1;strokeColor=#000000;fontFamily=Calibri;" \
                 f"strokeWidth={2 if g['tebal'] else 1};endArrow={'block' if g['ujung'] else 'none'};endFill=1;endSize=5;"
            if g["dash"]:
                st += "dashed=1;"
            src = f' source="{idmap[g["s"]]}"' if g["s"] else ""
            dst = f' target="{idmap[g["d"]]}"' if g["d"] else ""
            if g["s"]:
                n = self.node[g["s"]]
                st += f"exitX={(t[0][0]-n['x'])/n['w']:.4f};exitY={(t[0][1]-n['y'])/n['h']:.4f};exitDx=0;exitDy=0;exitPerimeter=0;"
            if g["d"]:
                n = self.node[g["d"]]
                st += f"entryX={(t[-1][0]-n['x'])/n['w']:.4f};entryY={(t[-1][1]-n['y'])/n['h']:.4f};entryDx=0;entryDy=0;entryPerimeter=0;"
            via = "".join(f'<mxPoint x="{a:.1f}" y="{b:.1f}"/>' for a, b in t[1:-1])
            geo = (f'<mxGeometry relative="1" as="geometry"><mxPoint x="{t[0][0]:.1f}" y="{t[0][1]:.1f}" as="sourcePoint"/>'
                   f'<mxPoint x="{t[-1][0]:.1f}" y="{t[-1][1]:.1f}" as="targetPoint"/>'
                   + (f'<Array as="points">{via}</Array>' if via else "") + "</mxGeometry>")
            cells.append(f'<mxCell id="e{k}" style="{st}" edge="1" parent="1"{src}{dst}>{geo}</mxCell>')
            if g["label"]:
                lx, ly = g["lpos"]
                w = lebar_baris(bersih(g["label"]), self.fs * 0.9) + 6
                x0 = lx - w / 2 if g["lrata"] == "tengah" else (lx if g["lrata"] == "kiri" else lx - w)
                cells.append(f'<mxCell id="l{k}" value="{escape(self._html(bersih(g["label"])), {chr(34): "&quot;"})}" '
                             f'style="text;html=1;align=center;verticalAlign=middle;fontFamily=Calibri;'
                             f'fontSize={self.fs*0.9:.1f};fontColor=#000000;" vertex="1" parent="1"><mxGeometry '
                             f'x="{x0:.1f}" y="{ly-self.fs*0.95:.1f}" width="{w:.1f}" height="{self.fs*1.2:.1f}" as="geometry"/></mxCell>')
        for k, (x, y, s, rata, size) in enumerate(self.teks_bebas):
            w = lebar_baris(bersih(s), size) + 8
            x0 = x - w / 2 if rata == "tengah" else (x if rata == "kiri" else x - w)
            cells.append(f'<mxCell id="t{k}" value="{escape(self._html(bersih(s)), {chr(34): "&quot;"})}" '
                         f'style="text;html=1;align=center;verticalAlign=middle;fontFamily=Calibri;fontSize={size};'
                         f'fontColor=#000000;" vertex="1" parent="1"><mxGeometry x="{x0:.1f}" y="{y-size*0.95:.1f}" '
                         f'width="{w:.1f}" height="{size*1.2:.1f}" as="geometry"/></mxCell>')
        return ('<mxGraphModel dx="0" dy="0" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" '
                f'fold="1" page="1" pageScale="1" pageWidth="{self.W:.0f}" pageHeight="{self.H:.0f}" math="0" '
                'shadow="0"><root>' + "".join(cells) + "</root></mxGraphModel>")


def tautan_drawio(xml):
    """Tautan app.diagrams.net yang membuka XML ini langsung (format #R: deflate mentah lalu base64)."""
    d = zlib.compressobj(9, zlib.DEFLATED, -15)
    z = d.compress(quote(xml, safe="").encode()) + d.flush()
    return "https://app.diagrams.net/?lightbox=0#R" + quote(base64.b64encode(z).decode(), safe="")
