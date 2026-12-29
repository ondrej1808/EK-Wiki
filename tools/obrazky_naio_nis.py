"""Nakreslí obrázky k rámcovým otázkám NIS (magistr/B2M34NAIO/16-ramcove-otazky-nis.md).

Použití (z kořene repa): python tools/obrazky_naio_nis.py
Výstup: magistr/B2M34NAIO/img/nis-*.svg
"""
import os
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "magistr", "B2M34NAIO", "img")
CERNA, MODRA, CERVENA, SEDA, ZLUTA = "#111", "#1f5fa8", "#c0392b", "#d9d9d9", "#f5c469"


class Svg:
    """Jednoduché plátno SVG, tvary se přidávají metodami a uloží se metodou uloz()."""

    def __init__(self, w, h):
        """w, h: šířka a výška plátna v bodech."""
        self.w, self.h, self.o = w, h, []

    def cara(self, *b, c=CERNA, s=2, d=""):
        """Lomená čára; b: body x, y za sebou, c: barva, s: tloušťka, d: čárkování. Nic nevrací."""
        p = " ".join(f"{x},{y}" for x, y in zip(b[::2], b[1::2]))
        self.o.append(f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="{s}"'
                      + (f' stroke-dasharray="{d}"' if d else "") + "/>")

    def obd(self, x, y, w, h, f="#fff", c=CERNA, s=2):
        """Obdélník s levým horním rohem x, y; f: výplň, c: obrys, s: tloušťka. Nic nevrací."""
        self.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{c}" stroke-width="{s}"/>')

    def bod(self, x, y, r=4, f=CERNA, c=CERNA):
        """Kolečko se středem x, y a poloměrem r; f: výplň, c: obrys. Nic nevrací."""
        self.o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{c}" stroke-width="2"/>')

    def cesta(self, d, f="none", c=CERNA, s=2):
        """Obecná cesta SVG d; f: výplň, c: obrys, s: tloušťka. Nic nevrací."""
        self.o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{s}"/>')

    def text(self, x, y, t, v=16, a="middle", c=CERNA, b=False):
        """Text t na x, y; v: velikost, a: zarovnání, c: barva, b: tučně; X_{Y} je dolní index. Nic nevrací."""
        t = re.sub(r"_\{([^}]*)\}", r'<tspan dy="4" font-size="75%">\1</tspan><tspan dy="-4">&#8203;</tspan>', str(t))
        self.o.append(f'<text x="{x}" y="{y}" font-size="{v}" text-anchor="{a}" fill="{c}"'
                      + (' font-weight="bold"' if b else "") + f">{t}</text>")

    def sipka(self, x1, y1, x2, y2, c=CERVENA, s=2.5):
        """Šipka z bodu 1 do bodu 2; c: barva, s: tloušťka. Nic nevrací."""
        self.cara(x1, y1, x2, y2, c=c, s=s)
        u = np.array([x2 - x1, y2 - y1], float)
        u /= np.hypot(*u)
        k = np.array([-u[1], u[0]])
        p = [np.array([x2, y2]) + 3 * u, np.array([x2, y2]) - 9 * u + 5 * k, np.array([x2, y2]) - 9 * u - 5 * k]
        self.o.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in p) + f'" fill="{c}"/>')

    def nmos(self, x, y, zrc=1, n=""):
        """NMOS s hradlem v bodě x, y; zrc: 1 = kanál vpravo, -1 = vlevo; n: název. Vrací x drainu a source (y ∓ 32)."""
        z = zrc
        self.cara(x, y, x + 18 * z, y)
        self.cara(x + 18 * z, y - 15, x + 18 * z, y + 15, s=2.5)
        self.cara(x + 24 * z, y - 18, x + 24 * z, y + 18, s=3)
        self.cara(x + 24 * z, y - 12, x + 42 * z, y - 12, x + 42 * z, y - 32)
        self.cara(x + 24 * z, y + 12, x + 42 * z, y + 12, x + 42 * z, y + 32)
        self.sipka(x + 26 * z, y + 12, x + 36 * z, y + 12, c=CERNA, s=2)
        self.text(x + 52 * z, y + 6, n, 15, "start" if z > 0 else "end", b=True)
        return x + 42 * z

    def zem(self, x, y):
        """Značka země v bodě x, y. Nic nevrací."""
        for i, w in enumerate((14, 9, 4)):
            self.cara(x - w, y + 6 * i, x + w, y + 6 * i)

    def uloz(self, jmeno, predpona="nis-"):
        """Zapíše plátno do img/<predpona><jmeno>.svg; jmeno: název obrázku, predpona: začátek názvu. Nic nevrací."""
        with open(os.path.join(IMG, f"{predpona}{jmeno}.svg"), "w", encoding="utf-8", newline="\n") as h:
            h.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
                    f'height="{self.h}" font-family="Arial, Helvetica, sans-serif">'
                    '<rect width="100%" height="100%" fill="#fff"/>\n' + "\n".join(self.o) + "\n</svg>\n")


def rez(ee):
    """Řez tranzistorem s plovoucím hradlem; ee: True = EEPROM s tenkým oxidem u drainu. Nic nevrací."""
    s = Svg(720, 350)
    s.obd(60, 210, 540, 110, "#eef3fa")
    s.text(330, 300, "substrát P", 16)
    for x, n in ((90, "source"), (430, "drain")):
        s.cesta(f"M{x},210 V235 Q{x},262 {x + 27},262 H{x + 113} Q{x + 140},262 {x + 140},235 V210 Z", "#bcd4ee")
        s.text(x + 70, 243, "n+", 16, b=True)
        s.cara(x + (45 if x < 200 else 95), 210, x + (45 if x < 200 else 95), 70)
        s.text(x + (45 if x < 200 else 95), 60, n, 16)
    s.obd(200, 92, 260, 118, "#fbf6df", "#b9ac6a", 1.5)
    if ee:
        s.cesta("M215,155 H445 V204 H405 V182 H215 Z", ZLUTA)
    else:
        s.obd(215, 155, 230, 30, ZLUTA)
    s.obd(215, 105, 230, 30, "#e58a7f")
    s.cara(330, 105, 330, 50)
    s.text(330, 40, "řídicí hradlo", 16)
    s.text(300 if ee else 330, 175, "plovoucí hradlo", 15, b=True)
    s.text(612, 125, "oxid SiO_{2}", 15, "start", "#7d7128")
    s.cara(607, 120, 452, 146, c="#b9ac6a", s=1.5)
    if ee:
        s.text(612, 165, "tenký", 15, "start", CERVENA)
        s.text(612, 184, "tunelový oxid", 15, "start", CERVENA)
        s.cara(607, 172, 450, 206, c=CERVENA, s=1.5)
        s.sipka(418, 236, 418, 198)
        s.sipka(432, 198, 432, 236, MODRA)
        s.text(330, 340, "elektrony tunelují oběma směry: zápis i mazání elektricky", 15, c=CERVENA)
    else:
        s.sipka(240, 222, 405, 222, MODRA)
        s.sipka(415, 222, 400, 192)
        s.text(330, 340, "zápis: horké elektrony od drainu; mazání: UV světlo přes celý čip", 15, c=CERVENA)
    s.uloz("eeprom" if ee else "eprom")


def matice(druh):
    """Matice AND a OR se dvěma vstupy a dvěma výstupy; druh: prom, pal nebo pla. Nic nevrací."""
    s = Svg(720, 380)
    xs, ys, xo = (90, 140, 210, 260), (120, 170, 220, 270), (500, 580)
    for x, n in zip(xs, ("A", "Ā", "B", "B̄")):
        s.text(x, 78, n, 17, b=True)
        s.cara(x, 88, x, 295)
    for i, y in enumerate(ys):
        s.cara(70, y, 330, y)
        s.cesta(f"M330,{y - 15} H348 A15,15 0 0 1 348,{y + 15} H330 Z", "#e8eef7")
        s.cara(363, y, 610, y)
    for x, n in zip(xo, ("F_{1}", "F_{0}")):
        s.cara(x, 95, x, 300)
        s.cesta(f"M{x - 18},300 Q{x},308 {x + 18},300 Q{x + 16},322 {x},334 Q{x - 16},322 {x - 18},300 Z", "#e8eef7")
        s.cara(x, 334, x, 348)
        s.text(x, 368, n, 17, b=True)

    def pevna(x, y):
        """Pevné spojení v bodě x, y. Nic nevrací."""
        s.bod(x, y, 5)

    def volna(x, y):
        """Programovatelná propojka v bodě x, y. Nic nevrací."""
        s.cara(x - 7, y - 7, x + 7, y + 7, c=CERVENA, s=2.5)
        s.cara(x - 7, y + 7, x + 7, y - 7, c=CERVENA, s=2.5)

    for i, y in enumerate(ys):
        if druh == "prom":
            pevna(xs[0 if i & 2 else 1], y)
            pevna(xs[2 if i & 1 else 3], y)
        else:
            for x in xs:
                volna(x, y)
        if druh == "pal":
            pevna(xo[i // 2], y)
        else:
            for x in xo:
                volna(x, y)
    prog_and, prog_or = druh != "prom", druh != "pal"
    s.text(190, 30, "matice AND: " + ("programovatelná" if prog_and else "pevná"), 17, c=CERVENA if prog_and else CERNA, b=True)
    s.text(540, 30, "matice OR: " + ("programovatelná" if prog_or else "pevná"), 17, c=CERVENA if prog_or else CERNA, b=True)
    s.bod(70, 350, 5)
    s.text(84, 356, "pevné spojení", 15, "start")
    s.cara(223, 343, 237, 357, c=CERVENA, s=2.5)
    s.cara(223, 357, 237, 343, c=CERVENA, s=2.5)
    s.text(246, 356, "programovatelná propojka", 15, "start")
    s.uloz(druh)


def layout13():
    """Layout zrcadla 1:3 ze stejných jednotek (2 : 6) se společným těžištěm a dummy. Nic nevrací."""
    s = Svg(720, 350)
    s.text(360, 28, "Zrcadlo 1 : 3 = 2 jednotky A (M1) : 6 jednotek B (M2)", 18, b=True)
    pole = ["DDDDDD", "DBABBD", "DBBABD", "DDDDDD"]
    for r, radek in enumerate(pole):
        for k, z in enumerate(radek):
            x, y = 165 + 66 * k, 48 + 58 * r
            s.obd(x, y, 60, 52, {"D": SEDA, "A": ZLUTA, "B": "#8fc3ec"}[z])
            s.text(x + 30, y + 32, "dum" if z == "D" else z, 13 if z == "D" else 20, b=z != "D")
    s.cara(360, 44, 360, 284, c=CERVENA, s=2, d="6,5")
    s.cara(160, 161, 560, 161, c=CERVENA, s=2, d="6,5")
    s.text(575, 158, "společné", 15, "start", CERVENA)
    s.text(575, 176, "těžiště A i B", 15, "start", CERVENA)
    s.text(360, 312, "všechny jednotky: stejné W, L, orientace i okolí", 15, c=MODRA)
    s.text(360, 334, "dum = dummy, nezapojený krajní tranzistor", 15, c=MODRA)
    s.uloz("layout-1-3")


def bloky():
    """Blokové schéma dvoustupňového OZ. Nic nevrací."""
    s = Svg(760, 330)
    for x, y, a, b in ((90, 130, "Diferenční", "stupeň"), (310, 130, "Zesilovací", "stupeň"), (530, 130, "Výstupní", "buffer"),
                       (310, 20, "Kompenzační", "obvody"), (310, 240, "Proudové", "reference")):
        s.obd(x, y, 140, 70, "#e8eef7")
        s.text(x + 70, y + 31, a, 17, b=True)
        s.text(x + 70, y + 52, b, 17, b=True)
    for y, n in ((150, "+"), (180, "−")):
        s.sipka(40, y, 86, y, CERNA, 2)
        s.text(30, y + 6, n, 20)
    s.sipka(230, 165, 306, 165, CERNA, 2)
    s.sipka(450, 165, 526, 165, CERNA, 2)
    s.sipka(670, 165, 725, 165, CERNA, 2)
    s.text(705, 150, "V_{OUT}", 16)
    s.cara(480, 165, 480, 55, c=MODRA)
    s.sipka(480, 55, 454, 55, MODRA, 2)
    s.cara(310, 55, 270, 55, 270, 161, c=MODRA)
    s.bod(270, 165)
    s.bod(480, 165)
    s.cara(310, 275, 160, 275, c=CERVENA)
    s.sipka(160, 275, 160, 204)
    s.cara(450, 275, 600, 275, c=CERVENA)
    s.sipka(600, 275, 600, 204)
    s.sipka(380, 240, 380, 204)
    s.uloz("bloky-oz")


def spinac():
    """NMOS spínač s paměťovým kondenzátorem a průběh průniku hodin. Nic nevrací."""
    s = Svg(760, 300)
    s.cara(30, 170, 118, 170)
    s.bod(30, 170, 5, "#fff")
    s.text(30, 150, "V_{IN}", 17)
    s.cara(118, 150, 118, 190, s=3)
    s.cara(118, 162, 202, 162, s=4)
    s.cara(202, 170, 330, 170)
    s.cara(202, 150, 202, 190, s=3)
    s.cara(125, 150, 195, 150, s=3)
    s.cara(160, 150, 160, 75)
    s.bod(160, 70, 5, "#fff")
    s.text(160, 52, "hodiny φ (0 / V_{DD})", 16)
    s.bod(330, 170, 5, "#fff")
    s.text(330, 150, "V_{OUT}", 17)
    s.bod(270, 170)
    s.cara(270, 170, 270, 215)
    s.cara(248, 215, 292, 215, s=3)
    s.cara(248, 225, 292, 225, s=3)
    s.cara(270, 225, 270, 262)
    s.zem(270, 262)
    s.text(302, 226, "C_{H}", 17, "start")
    s.bod(160, 105, 4, CERVENA, CERVENA)
    s.cara(160, 105, 216, 105, c=CERVENA, d="5,4")
    s.cara(216, 92, 216, 118, c=CERVENA, s=3)
    s.cara(224, 92, 224, 118, c=CERVENA, s=3)
    s.cara(224, 105, 245, 105, 245, 170, c=CERVENA, d="5,4")
    s.text(222, 84, "C_{ov}", 16, c=CERVENA)
    for y, n in ((40, "φ"), (160, "V_{OUT}")):
        s.cara(430, y, 430, y + 90, 735, y + 90, s=1.5)
        s.text(420, y + 14, n, 16, "end")
    s.cara(430, 50, 570, 50, 582, 122, 735, 122, c=MODRA, s=3)
    s.text(500, 72, "sepnuto", 15, c=MODRA)
    s.text(665, 108, "rozepnuto", 15, c=MODRA)
    s.cara(430, 240, 445, 200, 465, 182, 500, 178, 570, 178, 582, 200, 735, 200, c=CERVENA, s=3)
    s.cara(570, 178, 735, 178, c=CERNA, s=1.5, d="5,4")
    s.sipka(690, 178, 690, 196, CERNA, 1.5)
    s.text(700, 222, "ΔV", 16)
    s.text(583, 285, "skok při rozepnutí: průnik hodin a injekce náboje", 15, c=CERVENA)
    s.uloz("spinac")


def reference():
    """Jednoduchá proudová reference: odpor na VDD a zrcadlo. Nic nevrací."""
    s = Svg(420, 330)
    s.cara(60, 40, 330, 40, s=2.5)
    s.text(40, 46, "V_{DD}", 16)
    s.cara(120, 40, 120, 70)
    s.obd(108, 70, 24, 60)
    s.text(96, 106, "R", 17, "end", b=True)
    s.cara(120, 130, 120, 203)
    s.sipka(150, 80, 150, 118)
    s.text(160, 104, "I_{REF}", 16, "start", CERVENA)
    s.nmos(162, 235, -1, "M1")
    s.nmos(258, 235, 1, "M2")
    s.cara(162, 235, 258, 235)
    s.cara(120, 175, 190, 175, 190, 235)
    s.bod(120, 175)
    s.bod(190, 235)
    s.cara(300, 203, 300, 140)
    s.bod(300, 135, 5, "#fff")
    s.sipka(322, 145, 322, 183)
    s.text(332, 170, "I_{OUT}", 16, "start", CERVENA)
    s.cara(120, 267, 120, 290, 300, 290, 300, 267)
    s.bod(210, 290)
    s.zem(210, 296)
    s.uloz("reference")


def fdota():
    """Plně diferenční zesilovač se smyčkou CMFB. Nic nevrací."""
    s = Svg(720, 330)
    s.cesta("M190,40 L190,180 L360,110 Z", "#e8eef7")
    s.text(245, 116, "FD OTA", 17, b=True)
    for y, n, z in ((80, "V_{IN+}", "+"), (140, "V_{IN−}", "−")):
        s.cara(110, y, 190, y)
        s.text(80, y + 6, n, 17)
        s.text(202, y + 6, z, 18)
    s.cara(287, 80, 640, 80)
    s.cara(287, 140, 640, 140)
    s.text(672, 86, "V_{OUT−}", 17)
    s.text(672, 146, "V_{OUT+}", 17)
    s.obd(430, 190, 170, 56, "#fbe9e6", CERVENA)
    s.text(515, 213, "snímač průměru", 15)
    s.text(515, 233, "(V_{OUT+} + V_{OUT−})/2", 15)
    s.cara(470, 80, 470, 190, c=CERVENA)
    s.cara(560, 140, 560, 190, c=CERVENA)
    s.bod(470, 80, f=CERVENA, c=CERVENA)
    s.bod(560, 140, f=CERVENA, c=CERVENA)
    s.cesta("M370,205 L370,275 L300,240 Z", "#fbe9e6", CERVENA)
    s.cara(430, 220, 370, 220, c=CERVENA)
    s.cara(370, 260, 420, 260, 420, 285, c=CERVENA)
    s.text(420, 305, "V_{REF} (žádaná souhlasná úroveň)", 15)
    s.cara(300, 240, 250, 240, c=CERVENA)
    s.sipka(250, 240, 250, 160)
    s.text(150, 246, "smyčka CMFB", 17, c=CERVENA, b=True)
    s.uloz("fd-ota")


def vyrez(zdroj, cil, x, y, w, h):
    """Uloží výřez hotového obrázku img/zdroj.svg jako nis-cil.svg; x, y, w, h: výřez v jeho bodech. Nic nevrací."""
    t = open(os.path.join(IMG, zdroj + ".svg"), encoding="utf-8").read()
    t = re.sub(r'viewBox="[^"]*" width="[^"]*" height="[^"]*"', f'viewBox="{x} {y} {w} {h}" width="{w}" height="{h}"', t, count=1)
    t = t.replace('<rect width="100%" height="100%" fill="#fff"/>', f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff"/>', 1)
    with open(os.path.join(IMG, f"nis-{cil}.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(t)


def graf_prebeh():
    """Odezva sledovače na velký skok: doba přeběhu a doba ustálení. Nic nevrací."""
    fig, ax = plt.subplots(figsize=(6.8, 3.6))
    t1 = np.linspace(0, 1, 50)
    t2 = np.linspace(1, 5, 400)
    y1, x = 0.85 * t1, t2 - 1
    w = 4.0
    b = (0.85 - 0.15 * 1.1) / w
    y2 = 1 - np.exp(-1.1 * x) * (0.15 * np.cos(w * x) - b * np.sin(w * x))
    ax.axhspan(0.97, 1.03, color="#dfe9f5")
    ax.plot([0, 0, 5], [0, 1, 1], "--", color="#777", lw=1.2, label="ideální skok")
    ax.plot(np.r_[t1, t2], np.r_[y1, y2], color=MODRA, lw=2.4, label="výstup")
    ven = t2[np.abs(y2 - 1) > 0.03][-1]
    ax.axvline(ven, color=CERVENA, lw=1.2, ls=":")
    ax.annotate("", (0, -0.13), (ven, -0.13), arrowprops=dict(arrowstyle="<->", color=CERVENA, lw=1.5))
    ax.text(ven / 2, -0.1, "doba ustálení $T_s$", color=CERVENA, ha="center", va="bottom", fontsize=11)
    ax.text(0.62, 0.36, "strmost = SR\n(přeběh)", color=MODRA, fontsize=11)
    ax.text(4.95, 1.05, "toleranční pásmo ±ε", ha="right", fontsize=10)
    ax.set(xlim=(0, 5), ylim=(-0.2, 1.35), xlabel="čas", ylabel="$V_{OUT}$ / konečná hodnota", xticks=[])
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="lower right", frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(IMG, "nis-prebeh-ustaleni.svg"))
    plt.close(fig)


def graf_pm():
    """Bodeho graf zisku smyčky s vyznačenou fázovou jistotou. Nic nevrací."""
    f = np.logspace(1, 8, 800)
    p1, p2, a0 = 1e3, 8e6, 5000.0
    h = a0 / ((1 + 1j * f / p1) * (1 + 1j * f / p2))
    db, faze = 20 * np.log10(np.abs(h)), np.degrees(np.unwrap(np.angle(h)))
    i = np.argmin(np.abs(db))
    fig, (a, b) = plt.subplots(2, 1, figsize=(6.8, 4.8), sharex=True)
    a.semilogx(f, db, color=MODRA, lw=2.3)
    a.axhline(0, color="#555", lw=1)
    a.plot(f[i], 0, "o", color=CERVENA)
    a.text(f[i] * 1.25, 8, "zisk smyčky = 0 dB", color=CERVENA, fontsize=11)
    a.set(ylabel="|AF| [dB]", ylim=(-45, 85))
    b.semilogx(f, faze, color=MODRA, lw=2.3)
    b.axhline(-180, color="#555", lw=1, ls="--")
    b.text(12, -176, "−180°", va="bottom", fontsize=10)
    b.annotate("", (f[i], -180), (f[i], faze[i]), arrowprops=dict(arrowstyle="<->", color=CERVENA, lw=2))
    b.text(f[i] / 1.3, (faze[i] - 180) / 2, f"fázová jistota $\\Phi_M$ ≈ {180 + faze[i]:.0f}°", color=CERVENA, ha="right", va="center", fontsize=12)
    b.set(ylabel="fáze AF [°]", xlabel="f [Hz]", ylim=(-200, 10), yticks=[0, -90, -180])
    for x in (a, b):
        x.axvline(f[i], color=CERVENA, lw=1, ls=":")
        x.grid(color="#ccc", lw=0.5, alpha=0.7)
        x.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(IMG, "nis-fazova-jistota.svg"))
    plt.close(fig)


def main():
    """Vytvoří všechny obrázky nis-*.svg. Nic nevrací."""
    rez(False)
    rez(True)
    for d in ("prom", "pal", "pla"):
        matice(d)
    for f in (layout13, bloky, spinac, reference, fdota, graf_prebeh, graf_pm):
        f()
    vyrez("zesilovaci-stupne", "cs", 0, 0, 290, 400)
    vyrez("zesilovaci-stupne", "cd", 300, 0, 300, 400)
    vyrez("zesilovaci-stupne", "cg", 610, 0, 310, 400)
    vyrez("proudova-zrcadla", "zrcadlo", 0, 0, 260, 330)
    vyrez("proudova-zrcadla", "kaskoda", 270, 0, 280, 330)
    vyrez("proudova-zrcadla", "wilson", 580, 0, 300, 330)


if __name__ == "__main__":
    main()
