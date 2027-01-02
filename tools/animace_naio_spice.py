"""Odsimuluje obvody NAIO v LTspice a udělá z výsledků animované SVG: schéma vlevo, průběhy s kuličkami vpravo.

Použití (z kořene repa): python tools/animace_naio_spice.py [název ...]
Výstup: magistr/B2M34NAIO/spice/<název>.cir a magistr/B2M34NAIO/img/spice-<název>.svg
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

import numpy as np

from obrazky_naio_karty import napeti, pmos, svorka, zatez_zrcadlem, zdroj_proudu
from obrazky_naio_nis import CERNA, CERVENA, IMG, Svg

LTSPICE = os.environ.get("LTSPICE", r"C:\Program Files\ADI\LTspice\LTspice.exe")
SPICE = os.path.join(os.path.dirname(IMG), "spice")
ZEL, MOD, ORA, FIA, SED = "#2e7d32", "#1c5aa0", "#c66a00", "#7b3fa0", "#8a8a8a"
N, KROK = 90, 16
MODELY = """.model N NMOS(LEVEL=1 KP=110u VTO=0.7 GAMMA=0.4 PHI=0.7 LAMBDA=0.04)
.model P PMOS(LEVEL=1 KP=50u VTO=-0.7 GAMMA=0.57 PHI=0.8 LAMBDA=0.05)
.options plotwinsize=0 numdgt=16 reltol=1e-5
"""
OZ = """Vdd vdd 0 5
Iref vdd b 30u
M8 b b 0 0 N W=4.5u L=1u
M5 s b 0 0 N W=4.5u L=1u
M1 a inm s 0 N W=3u L=1u
M2 v1 inp s 0 N W=3u L=1u
M3 a a vdd vdd P W=15u L=1u
M4 v1 a vdd vdd P W=15u L=1u
M6 out v1 vdd vdd P W=94u L=1u
M7 out b 0 0 N W=14u L=1u
C1 v1 0 0.2p
CL out 0 10p
"""


def simuluj(nazev, telo):
    """Zapíše netlist, spustí LTspice v dávce a vrátí slovník veličina -> pole (klíče malými písmeny, osa je 'x').

    nazev: název souboru a první řádek netlistu, telo: prvky a příkazy SPICE bez modelů. Při chybě vyvolá RuntimeError.
    """
    text = f"* {nazev}: NAIO, modely podle prednasky 06 (KN = 110 uA/V2, KP = 50 uA/V2)\n{telo}{MODELY}.end\n"
    with open(os.path.join(SPICE, nazev + ".cir"), "w", encoding="utf-8", newline="\n") as h:
        h.write(text)
    d = tempfile.mkdtemp(prefix="naio_spice_")
    try:
        c = os.path.join(d, "o.cir")
        with open(c, "w", encoding="utf-8", newline="\n") as h:
            h.write(text)
        subprocess.run([LTSPICE, "-b", c], timeout=60, check=False)
        raw = os.path.join(d, "o.raw")
        if not os.path.exists(raw):
            log = os.path.join(d, "o.log")
            raise RuntimeError(nazev + ": " + (open(log, errors="replace").read()[:1500] if os.path.exists(log) else "bez logu"))
        return cti_raw(raw)
    finally:
        shutil.rmtree(d, ignore_errors=True)


def cti_raw(cesta):
    """Přečte binární .raw z LTspice; cesta: soubor. Vrací slovník veličina -> pole, komplexní u .ac."""
    b = open(cesta, "rb").read()
    zn = "Binary:\n".encode("utf-16le")
    i = b.index(zn)
    hl = b[:i].decode("utf-16le")
    data = b[i + len(zn):]
    nv, np_ = (int(re.search(k + r":\s*(\d+)", hl)[1]) for k in ("No. Variables", "No. Points"))
    fl = re.search(r"Flags:(.*)", hl)[1]
    jm = [r.split("\t")[2].lower() for r in hl[hl.index("Variables:\n") + 11:].strip("\n").split("\n")[:nv]]
    if "complex" in fl:
        m = np.frombuffer(data, "<c16", nv * np_).reshape(np_, nv)
    elif "double" in fl:
        m = np.frombuffer(data, "<f8", nv * np_).reshape(np_, nv)
    else:
        t = np.dtype([("x", "<f8"), ("y", "<f4", (nv - 1,))])
        z = np.frombuffer(data, t, np_)
        m = np.column_stack([z["x"], z["y"]])
    r = {n: m[:, k] for k, n in enumerate(jm)}
    r["x"] = np.abs(m[:, 0])
    return r


def smycka(x, n=N):
    """Body osy tam a zpět s jemným dojezdem na krajích; x: meze (od, do), n: počet. Vrací pole n + 1 hodnot."""
    f = (1 - np.cos(np.linspace(0, 2 * np.pi, n + 1))) / 2
    return x[0] + (x[1] - x[0]) * f


def hodnoty(v, des=1):
    """Pole v jako text pro atribut values; des: počet desetin. Vrací řetězec."""
    return ";".join(f"{q:.{des}f}" for q in v)


class Scena:
    """Animovaný obrázek: schéma kreslené do plátna s, grafy vpravo a společné tempo všech kuliček."""

    def __init__(self, w, h, doba):
        """w, h: velikost plátna v bodech, doba: délka jedné smyčky v sekundách."""
        self.s, self.doba = Svg(w, h), doba

    def animuj(self, atr, v, des=1):
        """Prvek <animate> pro atribut atr s hodnotami v; des: počet desetin. Vrací řetězec."""
        return f'<animate attributeName="{atr}" values="{hodnoty(v, des)}" dur="{self.doba}s" repeatCount="indefinite"/>'

    def proud(self, body, i, mer, c=CERVENA):
        """Kuličky tekoucí po lomené čáře body úměrně proudu.

        i: proud v krocích smyčky [A], mer: proud, při kterém kulička urazí 40 bodů za sekundu, c: barva. Nic nevrací.
        """
        i = np.broadcast_to(np.asarray(i, float), (N + 1,))
        q = np.r_[0, np.cumsum((i[1:] + i[:-1]) / 2)] * 40 * self.doba / N / mer
        q = q + (round(q[-1] / KROK) * KROK - q[-1]) * np.linspace(0, 1, N + 1)
        p = " ".join(f"{a},{b}" for a, b in zip(body[::2], body[1::2]))
        self.s.o.append(f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round" '
                        f'stroke-dasharray="0 {KROK}">{self.animuj("stroke-dashoffset", -q)}</polyline>')

    def merka(self, x, y, v, n, c, strana=1, d=44):
        """Svislá stupnice uzlu s kuličkou, která ukazuje napětí v (přizpůsobí se rozsahu).

        x, y: střed, n: popis, c: barva, strana: popis vpravo (1) nebo vlevo (-1), d: délka. Nic nevrací.
        """
        v = np.asarray(v, float)
        r = np.ptp(v) or 1
        self.s.cara(x, y - d / 2, x, y + d / 2, c=c, s=2)
        for k in (-1, 1):
            self.s.cara(x - 5, y + k * d / 2, x + 5, y + k * d / 2, c=c, s=2)
        cy = y + d / 2 - (v - v.min()) / r * d
        self.s.o.append(f'<circle cx="{x}" cy="{cy[0]:.1f}" r="7" fill="{c}" stroke="#fff" stroke-width="1.5">{self.animuj("cy", cy)}</circle>')
        self.s.text(x + 13 * strana, y + 6, n, 16, "start" if strana > 0 else "end", c, True)

    def graf(self, ram, x, krivky, body, nadpis, osa="", znacky=(), log=False, rozsah=None, popisy=None):
        """Graf s křivkami a kuličkou na každé z nich.

        ram: (x, y, šířka, výška), x: osa x křivek, krivky: seznam (pole y, barva, popis), body: hodnoty x kuliček ve smyčce,
        nadpis: text nad grafem, osa: popis osy x, znacky: svislé čáry (x, text), log: logaritmická osa x,
        rozsah: (min, max) osy y, popisy: texty na krajích osy y. Nic nevrací.
        """
        s, (x0, y0, w, h) = self.s, ram
        f = np.log10 if log else (lambda q: np.asarray(q, float))
        a, b = f(x[0]), f(x[-1])
        lo, hi = rozsah or (min(k[0].min() for k in krivky), max(k[0].max() for k in krivky))
        if not rozsah:
            lo, hi = lo - 0.08 * (hi - lo), hi + 0.08 * (hi - lo)
        px = lambda q: x0 + (f(q) - a) / (b - a) * w
        py = lambda q: y0 + h - (np.clip(q, lo, hi) - lo) / (hi - lo) * h
        s.obd(x0, y0, w, h, "#fafafa", "#c8c8c8", 1)
        s.text(x0, y0 - 9, nadpis, 15, "start", b=True)
        if popisy:
            s.text(x0 - 7, y0 + 12, popisy[1], 13, "end", c="#555")
            s.text(x0 - 7, y0 + h, popisy[0], 13, "end", c="#555")
        for j, (q, t) in enumerate(znacky):
            s.cara(round(float(px(q)), 1), y0, round(float(px(q)), 1), y0 + h, c=SED, s=1.2, d="4 4")
            s.text(round(float(px(q)), 1) + 5, y0 + h - 30 + 18 * j, t, 13, "start", c="#555")
        g = np.linspace(a, b, 240)
        kx = px(body)
        s.o.append(f'<line x1="{kx[0]:.1f}" x2="{kx[0]:.1f}" y1="{y0}" y2="{y0 + h}" stroke="#bbb" stroke-width="1">'
                   f'{self.animuj("x1", kx)}{self.animuj("x2", kx)}</line>')
        kul, leg = [], x0 + w
        for y, c, t in reversed(krivky):
            yy = py(np.interp(g, f(x), y))
            s.cara(*np.round(np.column_stack([x0 + (g - a) / (b - a) * w, yy]), 1).ravel(), c=c, s=2.5)
            ky = py(np.interp(f(body), f(x), y))
            if c != SED:
                kul.append(f'<circle cx="{kx[0]:.1f}" cy="{ky[0]:.1f}" r="7" fill="{c}" stroke="#fff" stroke-width="1.5">'
                           f'{self.animuj("cx", kx)}{self.animuj("cy", ky)}</circle>')
            if t:
                s.text(leg, y0 - 9, t, 15, "end", c, True)
                leg -= 9 * len(re.sub(r"[_{}]", "", t)) + 14
        s.o += kul
        if osa:
            s.text(x0 + w, y0 + h + 18, osa, 13, "end", c="#555")

    def uloz(self, nazev, zaver):
        """Dopíše dole závěr (jeden řádek) a uloží img/spice-<nazev>.svg. Nic nevrací."""
        self.s.text(self.s.w / 2, self.s.h - 14, zaver, 17, b=True)
        self.s.uloz(nazev, "spice-")


def v_case(r, n, t):
    """Hodnoty veličiny n z výsledku r v časech t. Vrací pole."""
    return np.interp(t, r["x"], r[n])


def zrcadlo(s, x0, druh):
    """NMOS zrcadlo od x0; druh: jednoduche, kaskoda, wilson. Vrací (cesta I_ref, cesta I_out, bod výstupu)."""
    a, b, zem = x0 + 60, x0 + 200, 330
    patra = ((270, "M1", "M2"),) if druh == "jednoduche" else ((270, "M1", "M2"), (160, "M3", "M4"))
    for y, n1, n2 in patra:
        s.nmos(a + 42, y, -1, n1)
        s.nmos(b - 42, y, 1, n2)
        s.cara(a + 42, y, b - 42, y)
    vrch = 238 if druh == "jednoduche" else 128
    for x in (a, b):
        s.cara(x, 302, x, zem)
        s.cara(x, 70, x, vrch)
        if vrch == 128:
            s.cara(x, 192, x, 238)
    s.cara(a - 25, zem, b + 25, zem, s=3)
    for y, n1, _ in patra:
        k = b if druh == "wilson" and n1 == "M1" else a
        s.cara(x0 + 130, y, x0 + 130, y - 50, k, y - 50)
        s.bod(x0 + 130, y, 3)
        s.bod(k, y - 50, 3)
    s.text(a - 12, 84, "I_{REF}", 16, "end", CERVENA, True)
    s.text(b + 14, 110, "I_{OUT}", 16, "start", CERVENA, True)
    svorka(s, b, 66)
    return (a, 66, a, zem), (b, 66, b, zem), (b, 66)


def netlist_zrcadla(druh, p, l=1):
    """Prvky zrcadla s příponou uzlů p; druh jako u zrcadlo(), l: délka kanálu [µm] při stálém W/L = 10 (lambda ~ 1/L).

    Vrací text netlistu se zdrojem V<p>, kterým se měří výstupní proud.
    """
    m = "N" if l == 1 else "ND"
    w = f"{m} W={10 * l}u L={l}u"
    t = f"I{p} 0 r{p} 50u\nV{p} o{p} 0 1\n"
    if druh == "jednoduche":
        return t + f"M1{p} r{p} r{p} 0 0 {w}\nM2{p} o{p} r{p} 0 0 {w}\n"
    g = f"d{p}" if druh == "kaskoda" else f"q{p}"
    return t + (f"M1{p} d{p} {g} 0 0 {w}\nM2{p} q{p} {g} 0 0 {w}\n"
                f"M3{p} r{p} r{p} d{p} 0 {w}\nM4{p} o{p} r{p} q{p} 0 {w}\n")


def zrcadla(nazev, leva, prava, nadpisy, zaver):
    """Dvě zrcadla vedle sebe a jejich výstupní charakteristiky.

    nazev: název souboru, leva, prava: (druh, délka kanálu), nadpisy: popisy obou zapojení, zaver: věta dole. Vrací výsledky.
    """
    telo = "".join(netlist_zrcadla(d, p, l) for (d, l), p in ((leva, "a"), (prava, "b")))
    telo += ".model ND NMOS(LEVEL=1 KP=110u VTO=0.7 GAMMA=0.4 PHI=0.7 LAMBDA=0.01)\n"
    telo = telo.replace("Vb ob 0 1\n", "Eb obx 0 oa 0 1\nVb obx ob 0\n").replace("Va oa 0 1", "Va oa 0 1")
    r = simuluj(nazev, telo + ".dc Va 0 5 0.01\n")
    ia, ib = -r["i(va)"] * 1e6, r["i(vb)"] * 1e6
    c, v = Scena(1060, 440, 8), r["x"]
    sw = smycka((0.02, 5))
    for x0, n, (d, _), i, bar in ((0, nadpisy[0], leva, ia, ORA), (270, nadpisy[1], prava, ib, MOD)):
        c.s.text(x0 + 130, 28, n, 17, c=bar, b=True)
        p1, p2, (bx, by) = zrcadlo(c.s, x0 + 5, d)
        c.proud(p1, 50, 50)
        c.proud(p2, np.interp(sw, v, i), 50, bar)
        c.merka(bx + 22, by - 4, sw, "", ZEL, d=36)
    zn = []
    if prava[0] != "jednoduche":
        vmin = float(v[np.nonzero(np.abs(ib / ib[-1] - 1) > 0.002)[0][-1]])
        zn = [(vmin, f"{vmin:.1f} V: odtud drží proud".replace(".", ","))]
    c.s.text(270, 372, "zelená kulička: napětí V_{OUT} (stejné pro obě)", 15, c=ZEL, b=True)
    c.graf((620, 60, 400, 290), v, [(50 + 0 * v, CERVENA, "I_{REF}"), (ia, ORA, nadpisy[0]), (ib, MOD, nadpisy[1])], sw,
           "I_{OUT} [µA]", "V_{OUT} od 0 do 5 V", rozsah=(44, 58), popisy=("44", "58"), znacky=zn)
    c.uloz(nazev, zaver)
    for m in (2, 4):
        print(nazev, f"V={m}", round(float(np.interp(m, v, ia)), 2), round(float(np.interp(m, v, ib)), 2), zn)
    return r


SERVO = "Ebias e 0 out mid 20\nVmid mid 0 2.5\nLb e bias 1Meg\nCb bias 0 1\n"


def stupen(druh):
    """Animace stupně CS, CD nebo CG s aktivní zátěží; druh: cs, cd, cg. Uloží SVG, vypíše zisk. Nic nevrací."""
    if druh == "cs":
        t = SERVO + "Vin g bias SIN(0 10m 1k)\nM1 out g 0 0 N W=10u L=1u\nIref d 0 30u\n"
        vst, popis, zaver = "v(g)", "v_{in}", "vstup nahoru → výstup dolů: stupeň CS invertuje"
    elif druh == "cd":
        t = "Vin g 0 SIN(3 1 1k)\nM1 vdd g out 0 N W=10u L=1u\nIref vdd d 30u\n"
        vst, popis, zaver = "v(g)", "v_{in}", "výstup sleduje vstup, je níž o V_{GS} a zisk je pod 1"
    else:
        t = SERVO + "Vin in 0 SIN(1 12m 1k)\nRs in g 1k\nM1 out bias g 0 N W=10u L=1u\nIb g 0 30u\nIref d 0 30u\n"
        vst, popis, zaver = "v(in)", "v_{in}", "vstup do source: výstup jde stejným směrem, stupeň CG neinvertuje"
    t += "M2 out d 0 0 N W=10u L=1u\nM3 d d 0 0 N W=10u L=1u\n" if druh == "cd" else \
        "M2 out d vdd vdd P W=22u L=1u\nM3 d d vdd vdd P W=22u L=1u\n"
    r = simuluj(druh, "Vdd vdd 0 5\n" + t + ".tran 0 2m 0 2u\n")
    x, tt = r["x"], np.linspace(0, 2e-3, N + 1)
    vin, out = r[vst], r["v(out)"]
    vin_ac = vin - vin.mean()
    c = Scena(1000, 440, 8)
    y, y1, yv, dno = zatez_zrcadlem(c.s, 250, druh)
    c.proud((250, 40, 250, dno if druh != "cg" else 262), np.abs(v_case(r, "id(m1)", tt)), 30e-6)
    c.proud((136, 138, 136, dno) if druh == "cd" else (136, 40, 136, 212), 30e-6, 30e-6)
    if druh == "cg":
        c.proud((250, 262, 250, 342), 30e-6, 30e-6)
        svorka(c.s, 120, yv, 250)
        c.s.obd(150, yv - 7, 36, 14)
        c.s.text(168, yv - 13, "R_{S}", 15)
        c.merka(96, yv, v_case(r, vst, tt), popis, ZEL, -1)
    else:
        svorka(c.s, 184 if druh == "cs" else 110, y1, 208)
        c.merka(160 if druh == "cs" else 88, y1, v_case(r, vst, tt), popis, ZEL, -1)
    svorka(c.s, 310, y, 250)
    c.merka(334, y, v_case(r, "v(out)", tt), "v_{out}", MOD)
    if druh == "cd":
        zi = (vin.min(), vin.max(), out.min(), out.max())
        c.graf((500, 60, 460, 300), x, [(vin, ZEL, "v_{in}"), (out, MOD, "v_{out}")], tt, "napětí [V]", "čas 0 až 2 ms",
               popisy=(f"{min(zi):.1f}".replace(".", ","), f"{max(zi):.1f}".replace(".", ",")))
    else:
        c.graf((500, 60, 460, 120), x, [(vin_ac * 1e3, ZEL, "")], tt, "v_{in} [mV], jen signál",
               popisy=(f"{vin_ac.min() * 1e3:.0f}".replace("-", "−"), f"{vin_ac.max() * 1e3:.0f}"))
        c.graf((500, 230, 460, 130), x, [(out, MOD, "")], tt, "v_{out} [V]", "čas 0 až 2 ms",
               popisy=(f"{out.min():.1f}".replace(".", ","), f"{out.max():.1f}".replace(".", ",")))
    k = float(np.dot(vin_ac, out - out.mean()) / np.dot(vin_ac, vin_ac))
    print(druh, "zisk", round(k, 2), "vstup", vin.min(), vin.max(), "výstup", out.min(), out.max())
    c.s.text(730, 396, f"zisk ze simulace: {k:+.{2 if druh == 'cd' else 0}f}".replace("-", "−").replace(".", ","), 16, c=MOD, b=True)
    c.uloz(druh, zaver)


def schema_oz(s, druhy=True, cc=True, sledovac=False, cl=True):
    """Dvoustupňový OZ podle přednášky 05 (M1 až M8), šířka 560.

    s: plátno, druhy: nakreslit i druhý stupeň, cc: kompenzace C_C, sledovac: spojit výstup s hradlem M1, cl: zátěž C_L.
    Vrací slovník cest pro proudové kuličky.
    """
    s.cara(30, 40, 470 if druhy else 300, 40, s=3)
    s.text(212, 28, "V_{DD} = 5 V", 15)
    s.cara(40, 40, 40, 334)
    s.bod(40, 170, 17, "#fff")
    s.sipka(40, 159, 40, 179, c=CERNA)
    s.text(62, 176, "I_{ref}", 15, "start")
    for g, z, n in ((192, -1, "M3"), (232, 1, "M4")):
        d = pmos(s, g, 90, z, n)
        s.cara(d, 58, d, 40)
        s.cara(d, 122, d, 218)
    s.cara(192, 90, 232, 90)
    s.cara(212, 90, 212, 136, 150, 136)
    s.nmos(108, 250, 1, "M1")
    s.nmos(316, 250, -1, "M2")
    s.cara(150, 282, 150, 300, 274, 300, 274, 282)
    s.cara(212, 300, 212, 334)
    s.nmos(82, 366, -1, "")
    s.text(30, 372, "M8", 15, "end", b=True)
    s.nmos(170, 366, 1, "M5")
    s.cara(82, 366, 170, 366)
    s.cara(40, 322, 100, 322, 100, 366)
    body = [(212, 90), (150, 136), (212, 300), (40, 322), (100, 366), (274, 160)]
    for x in (40, 212):
        s.zem(x, 398)
    svorka(s, 92, 250, 108)
    svorka(s, 332, 250, 316)
    if druhy:
        pmos(s, 398, 160, 1, "M6")
        s.cara(440, 128, 440, 40)
        s.cara(274, 160, 398, 160)
        s.cara(440, 192, 440, 334)
        s.nmos(398, 366, 1, "M7")
        s.zem(440, 398)
        s.cara(150, 366, 150, 416, 380, 416, 380, 366, 398, 366)
        svorka(s, 522, 220, 440)
        body += [(440, 220), (150, 366)]
        if cc:
            s.cara(366, 160, 366, 220, 396, 220)
            s.cara(404, 220, 440, 220)
            for x in (396, 404):
                s.cara(x, 206, x, 234, c=FIA, s=3)
            s.text(400, 252, "C_{C}", 16, c=FIA, b=True)
            body.append((366, 160))
        if cl:
            s.cara(490, 220, 490, 296)
            s.cara(476, 296, 504, 296, s=3)
            s.cara(476, 304, 504, 304, s=3)
            s.cara(490, 304, 490, 398)
            s.zem(490, 398)
            s.text(472, 306, "C_{L}", 15, "end")
            body.append((490, 220))
        if sledovac:
            s.cara(518, 224, 518, 436, 88, 436, 88, 254, c=MOD, s=2)
    for x, y in body:
        s.bod(x, y, 3)
    return {"l": (150, 40, 150, 300, 212, 300), "r": (274, 40, 274, 300, 212, 300), "5": (212, 300, 212, 398),
            "8": (40, 40, 40, 398), "6": (440, 40, 440, 220), "7": (440, 220, 440, 398),
            "c": (366, 160, 366, 220, 392, 220), "c2": (408, 220, 440, 220), "L": (440, 220, 490, 220, 490, 290)}


def par():
    """Animace diferenčního páru se zrcadlem: proudy větví a výstup. Uloží SVG, nic nevrací."""
    r = simuluj("par", """Vdd vdd 0 5
Iref vdd b 30u
M8 b b 0 0 N W=4.5u L=1u
M5 s b 0 0 N W=4.5u L=1u
M1 a inp s 0 N W=3u L=1u
M2 out inm s 0 N W=3u L=1u
M3 a a vdd vdd P W=15u L=1u
M4 out a vdd vdd P W=15u L=1u
Vp inp 0 SIN(2.5 3m 1k)
Vm inm 0 SIN(2.5 -3m 1k)
.tran 0 2m 0 2u
""")
    x, tt = r["x"], np.linspace(0, 2e-3, N + 1)
    c = Scena(1000, 440, 8)
    p = schema_oz(c.s, druhy=False)
    svorka(c.s, 350, 160, 274)
    i1, i2, out = r["id(m1)"] * 1e6, r["id(m2)"] * 1e6, r["v(out)"]
    c.proud(p["l"], v_case(r, "id(m1)", tt), 15e-6, ORA)
    c.proud(p["r"], v_case(r, "id(m2)", tt), 15e-6, FIA)
    c.proud(p["5"], 30e-6, 30e-6)
    c.proud(p["8"], 30e-6, 30e-6)
    c.merka(76, 212, v_case(r, "v(inp)", tt), "+", ZEL, 1, 40)
    c.merka(356, 250, v_case(r, "v(inm)", tt), "−", SED, 1, 40)
    c.merka(374, 160, v_case(r, "v(out)", tt), "v_{out}", MOD)
    vid = (r["v(inp)"] - r["v(inm)"]) * 1e3
    c.graf((500, 46, 460, 84), x, [(vid, ZEL, "")], tt, "v_{id} = v_{+} − v_{−} [mV]", popisy=("−6", "6"))
    c.graf((500, 164, 460, 84), x, [(i1, ORA, "I_{1}"), (i2, FIA, "I_{2}")], tt, "proudy větví [µA]",
           popisy=(f"{i1.min():.1f}".replace(".", ","), f"{i1.max():.1f}".replace(".", ",")))
    c.graf((500, 282, 460, 84), x, [(out, MOD, "")], tt, "v_{out} [V]", "čas 0 až 2 ms",
           popisy=(f"{out.min():.1f}".replace(".", ","), f"{out.max():.1f}".replace(".", ",")))
    k = float(np.polyfit(vid[np.abs(vid) < 4] / 1e3, out[np.abs(vid) < 4], 1)[0])
    print("par zisk", k, i1.min(), i1.max(), (i1 + i2).min(), (i1 + i2).max())
    c.uloz("par", "co jedné větvi přibude, druhé ubude: součet je stále I_{5}")


def znamenka():
    """Dvoustupňový OZ: nejdřív budím hradlo M2, potom M1. Ukáže, který vstup je + a který −. Uloží SVG, nic nevrací."""
    r = simuluj("oz-znamenka", OZ + """Cc v1 out 3p
Vp inp 0 SIN(2.5 0.15m 50 0 0 0 1)
Lb out bias 1Meg
Cb bias 0 10
Vm inm bias SIN(0 0.15m 50 20m 0 0 1)
.tran 0 40m 0 20u
""")
    x, tt = r["x"], np.linspace(0, 40e-3, N + 1)
    c = Scena(1060, 470, 10)
    p = schema_oz(c.s)
    for k, i in (("l", 15e-6), ("r", 15e-6), ("5", 30e-6), ("8", 30e-6), ("6", 60e-6), ("7", 60e-6)):
        c.proud(p[k], i, 30e-6)
    im, ip, v1, out = ((r[n] - r[n][0]) for n in ("v(inm)", "v(inp)", "v(v1)", "v(out)"))
    c.merka(72, 212, np.interp(tt, x, im), "−", ORA, 1, 40)
    c.merka(346, 212, np.interp(tt, x, ip), "", ZEL, 1, 40)
    c.s.text(330, 238, "+", 20, c=ZEL, b=True)
    c.merka(330, 108, np.interp(tt, x, v1), "v_{1}", FIA)
    c.merka(546, 220, np.interp(tt, x, out), "", MOD)
    c.s.text(546, 188, "v_{out}", 16, c=MOD, b=True)
    z = ((20e-3, ""),)
    c.graf((640, 52, 390, 84), x, [(ip * 1e3, ZEL, "hradlo M2"), (im * 1e3, ORA, "hradlo M1")], tt, "vstup [mV]", znacky=z, popisy=("−0,15", "0,15"))
    c.graf((640, 176, 390, 84), x, [(v1 * 1e3, FIA, "")], tt, "v_{1}: výstup 1. stupně [mV]", znacky=z,
           popisy=(f"−{-v1.min() * 1e3:.0f}", f"{v1.max() * 1e3:.0f}"))
    c.graf((640, 300, 390, 84), x, [(out, MOD, "")], tt, "v_{out}: výstup OZ [V]", znacky=z,
           popisy=(f"−{-out.min():.1f}".replace(".", ","), f"{out.max():.1f}".replace(".", ",")))
    c.s.text(737, 406, "budím M2: v_{out} stejně", 15, c=ZEL, b=True)
    c.s.text(932, 406, "budím M1: v_{out} obráceně", 15, c=ORA, b=True)
    m = x < 20e-3
    print("oz zisk M2", float(np.dot(ip[m], out[m]) / np.dot(ip[m], ip[m])), "1. stupeň", float(np.dot(ip[m], v1[m]) / np.dot(ip[m], ip[m])),
          "M1", float(np.dot(im[~m], out[~m]) / np.dot(im[~m], im[~m])))
    c.uloz("oz-znamenka", "M2 projde dvěma otočeními → vstup +,   M1 třemi → vstup −")


def skok(nazev, varianty, amp, t, popisy, zaver, doba=8, znacky=None):
    """Odezva sledovače z OZ na skok pro dvě hodnoty C_C.

    nazev: název souboru, varianty: dvojice C_C v pF (0 = bez), amp: výška skoku [V], t: délka děje [s],
    popisy: popisy obou křivek, zaver: věta dole, doba: délka smyčky [s], znacky: funkce (r, x) -> svislé čáry. Vrací výsledky.
    """
    vys = []
    for i, cc in enumerate(varianty):
        vys.append(simuluj(f"{nazev}-{'ab'[i]}", OZ + (f"Cc v1 out {cc}p\n" if cc else "") +
                           f"Vfb inm out 0\nVp inp 0 PULSE(2 {2 + amp} {t / 10:g} 1n 1n 1 2)\n.tran 0 {t:g} 0 {t / 4000:g}\n"))
    x = np.linspace(0, t, 1500)
    a, b = (np.interp(x, r["x"], r["v(out)"]) for r in vys)
    vin = np.interp(x, vys[0]["x"], vys[0]["v(inp)"])
    c, tt = Scena(1060, 480, doba), np.linspace(0, t, N + 1)
    p = schema_oz(c.s, sledovac=True)
    r = vys[1]
    for k, n, mer in (("l", "id(m1)", 30e-6), ("r", "id(m2)", 30e-6), ("6", "id(m6)", 60e-6), ("7", "id(m7)", 60e-6), ("c2", "i(cc)", 30e-6), ("c", "i(cc)", 30e-6)):
        i = v_case(r, n, tt)
        c.proud(p[k], np.abs(i) if k not in ("c", "c2") else i, mer, FIA if k in ("c", "c2") else CERVENA)
    c.proud(p["5"], 30e-6, 30e-6)
    c.merka(346, 212, np.interp(tt, x, vin), "", ZEL, 1, 40)
    c.s.text(330, 238, "+", 20, c=ZEL, b=True)
    c.s.text(104, 238, "−", 20, c=MOD, b=True)
    c.merka(546, 220, np.interp(tt, x, b), "", MOD)
    c.s.text(546, 188, "v_{out}", 16, c=MOD, b=True)
    c.graf((640, 60, 390, 320), x, [(vin, ZEL, "v_{in}"), (a, ORA, popisy[0]), (b, MOD, popisy[1])], tt, "", f"čas 0 až {t * 1e6:g} µs".replace(".", ","),
           znacky=znacky(x, b) if znacky else (), popisy=("2 V", f"{2 + amp:g} V".replace(".", ",")), rozsah=(2 - 0.12 * amp, 2 + amp * (1.9 if nazev == "kompenzace" else 1.15)))
    c.s.text(835, 420, "schéma ukazuje modrý průběh", 14, c=MOD)
    c.uloz(nazev, zaver)
    return x, vin, a, b


def prebeh():
    """Doba přeběhu a doba ustálení na velkém skoku s C_C = 3 pF; druhá křivka 6 pF. Uloží dvě SVG, nic nevrací."""
    def znacky(x, y):
        """Časy konce přeběhu (90 %) a ustálení na 1 %; x: čas, y: výstup. Vrací svislé čáry pro graf."""
        t1 = x[np.argmax(y > 2 + 0.9 * 1.5)]
        t2 = x[np.nonzero(np.abs(y - y[-1]) > 0.01 * 1.5)[0][-1]]
        print("prebeh: 90 %", (t1 - x[-1] / 10) * 1e9, "ns, ustálení 1 %", (t2 - x[-1] / 10) * 1e9, "ns")
        return ((t1, "přeběh"), (t2, "ustáleno na 1 %"))
    x, _, a, b = skok("prebeh", (6, 3), 1.5, 0.8e-6, ("C_{C} = 6 pF", "3 pF"), "strmý úsek určuje I_{5} / C_{C}, dojezd určuje kmitočet a fázová jistota", 9, znacky)
    for n, y in (("6p", a), ("3p", b)):
        m = (y > 2.3) & (y < 2.9)
        print("SR", n, np.polyfit(x[m], y[m], 1)[0] / 1e6, "V/us")


def kompenzace():
    """Malý skok sledovače bez kompenzace a s C_C = 3 pF. Uloží SVG, vypíše překmity. Nic nevrací."""
    global N
    puvodni, N = N, 360
    x, _, a, b = skok("kompenzace", (0, 3), 0.05, 0.5e-6, ("bez C_{C}", "C_{C} = 3 pF"), "bez C_{C} výstup dlouho zvoní, s C_{C} se rychle ustálí", 12)
    N = puvodni
    for n, y in (("bez", a), ("s", b)):
        print("kompenzace", n, "překmit %", (y.max() - y[-200:].mean()) / 0.05 * 100, "konec", y[-300:].min(), y[-300:].max())


def bode():
    """Zisk a fáze OZ naprázdno bez C_C a s C_C; kulička projde kmitočty a ukáže fázovou jistotu. Uloží SVG, nic nevrací."""
    vys = [simuluj(f"bode-{'ab'[i]}", OZ + k + "Vp inp 0 2.5 AC 1\nLb out inm 1Meg\nCb inm 0 1\n.ac dec 60 10 100Meg\n") for i, k in enumerate(("", "Cc v1 out 3p\n"))]
    f = vys[0]["x"]
    c = Scena(1000, 500, 10)
    fb = 10 ** smycka((1, 8))
    for i, (r, n, bar) in enumerate(zip(vys, ("bez C_{C}", "s C_{C} = 3 pF"), (ORA, MOD))):
        h = r["v(out)"]
        db, faze = 20 * np.log10(np.abs(h)), np.degrees(np.unwrap(np.angle(h)))
        fc = 10 ** float(np.interp(0, -db, np.log10(f)))
        pm = 180 + float(np.interp(np.log10(fc), np.log10(f), faze))
        print("bode", n, "A0", db[0], "fc", fc / 1e6, "MHz PM", pm)
        x0 = 70 + 490 * i
        c.s.text(x0 + 210, 28, n, 18, c=bar, b=True)
        zn = ((fc, ""),)
        c.graf((x0, 62, 420, 160), f, [(db, bar, ""), (0 * db, SED, "")], fb, "zisk [dB]", log=True, znacky=zn, rozsah=(-60, 90), popisy=("−60", "90"))
        c.graf((x0, 262, 420, 160), f, [(faze, bar, ""), (0 * db - 180, SED, "")], fb, "fáze [°]", "10 Hz až 100 MHz", log=True, znacky=zn, rozsah=(-220, 10), popisy=("−220", "10"))
        xf = x0 + (np.log10(fc) - 1) / 7 * 420
        yy = [262 + 160 - (q + 220) / 230 * 160 for q in (-180, pm - 180)]
        c.s.cara(round(xf, 1), round(yy[0], 1), round(xf, 1), round(yy[1], 1), c=CERVENA, s=5)
        c.s.text(round(xf) - 12, (round(yy[0]) - 14) if pm > 20 else 312, f"PM = {pm:.0f}°", 17, "end", CERVENA, True)
        c.s.text(round(xf) - 8, 62 + 148, f"zisk 1 při {fc / 1e6:.1f} MHz".replace(".", ","), 14, "end", "#555")
    c.uloz("bode", "fázová jistota (PM): kolik fáze zbývá do −180° tam, kde zisk klesne na 1 (0 dB)")


def spinac():
    """Vzorkovací MOS spínač s průnikem hodinového signálu. Uloží SVG, vypíše skok. Nic nevrací."""
    r = simuluj("spinac", """Vin in 0 SIN(1.5 0.8 100k)
Vclk g 0 PULSE(0 5 0 5n 5n 1.24u 2.5u)
M1 in g out 0 NS W=10u L=1u
Ch out 0 0.3p
.model NS NMOS(LEVEL=1 KP=110u VTO=0.7 GAMMA=0.4 PHI=0.7 LAMBDA=0.04 CGSO=0.4n CGDO=0.4n CGBO=0.1n TOX=14n)
.tran 0 20u 10u 2n
""")
    global N
    puvodni, N = N, 300
    x = r["x"] - r["x"][0]
    vin, clk, out = r["v(in)"], r["v(g)"], r["v(out)"]
    tt = np.linspace(0, 10e-6, N + 1)
    c = Scena(1000, 430, 12)
    s = c.s
    s.cara(60, 230, 142, 230)
    s.cara(186, 230, 330, 230)
    s.cara(142, 230, 142, 206, 186 - 44, 206)
    s.cara(186, 230, 186, 206)
    s.cara(138, 204, 190, 204, s=3)
    s.cara(142, 196, 186, 196, s=2.5)
    s.cara(164, 196, 164, 130)
    svorka(s, 56, 230)
    svorka(s, 164, 126)
    s.cara(290, 230, 290, 282)
    s.cara(274, 282, 306, 282, s=3)
    s.cara(274, 290, 306, 290, s=3)
    s.cara(290, 290, 290, 330)
    s.zem(290, 330)
    s.bod(290, 230, 3)
    s.text(316, 292, "C_{H}", 16, "start")
    svorka(s, 334, 230)
    s.cara(164, 160, 232, 160, 232, 186, c=FIA)
    s.cara(216, 186, 248, 186, c=FIA, s=3)
    s.cara(216, 194, 248, 194, c=FIA, s=3)
    s.cara(232, 194, 232, 230, c=FIA)
    s.bod(164, 160, 3)
    s.bod(232, 230, 3)
    s.text(256, 196, "C_{gd}", 16, "start", FIA, True)
    c.merka(36, 230, v_case(r, "v(in)", tt + r["x"][0]), "", ZEL)
    s.text(36, 198, "v_{in}", 16, c=ZEL, b=True)
    c.merka(140, 104, v_case(r, "v(g)", tt + r["x"][0]), "hodiny", ORA, -1, 36)
    c.merka(358, 230, v_case(r, "v(out)", tt + r["x"][0]), "v_{out}", MOD)
    c.graf((510, 60, 450, 60), x, [(clk, ORA, "")], tt, "hodiny na hradle [V]", popisy=("0", "5"))
    c.graf((510, 170, 450, 190), x, [(vin, ZEL, "v_{in}"), (out, MOD, "v_{out}")], tt, "napětí [V]", "čas 0 až 10 µs",
           popisy=(f"{out.min():.1f}".replace(".", ","), f"{vin.max():.1f}".replace(".", ",")))
    hr = np.nonzero((clk[:-1] > 4.9) & (clk[1:] <= 4.9))[0]
    sk = [float(np.interp(x[k] + 30e-9, x, out) - out[k]) * 1e3 for k in hr]
    print("spinac skoky mV", sk)
    c.uloz("spinac", f"při vypnutí stáhnou hodiny výstup přes C_{{gd}} a náboj kanálu asi o {abs(np.mean(sk)):.0f} mV dolů")
    N = puvodni


UKOLY = {
    "zrcadlo-delka": lambda: zrcadla("zrcadlo-delka", ("jednoduche", 1), ("jednoduche", 4), ("L = 1 µm", "L = 4 µm"),
                                     "delší kanál → plošší charakteristika → větší r_{out} a menší chyba"),
    "kaskoda": lambda: zrcadla("kaskoda", ("jednoduche", 1), ("kaskoda", 1), ("jednoduché", "kaskoda"),
                               "kaskoda drží proud stálý, jakmile V_{OUT} překročí V_{OUT,min}"),
    "wilson": lambda: zrcadla("wilson", ("jednoduche", 1), ("wilson", 1), ("jednoduché", "Wilson"),
                              "zpětná vazba přes M2 drží proud stálý, cena je větší V_{OUT,min}"),
    "cs": lambda: stupen("cs"), "cd": lambda: stupen("cd"), "cg": lambda: stupen("cg"),
    "par": par, "oz-znamenka": znamenka, "prebeh": prebeh, "kompenzace": kompenzace, "bode": bode, "spinac": spinac,
}


def main():
    """Vyrobí zadané animace, bez argumentů všechny. Nic nevrací."""
    sys.stdout.reconfigure(encoding="utf-8")
    os.makedirs(SPICE, exist_ok=True)
    for n in sys.argv[1:] or UKOLY:
        UKOLY[n]()


if __name__ == "__main__":
    main()
