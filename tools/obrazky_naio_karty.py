"""Nakreslí obrázky ke kartičkám NAIO (json/magistr-naio.json).

Použití (z kořene repa): python tools/obrazky_naio_karty.py
Výstup: magistr/B2M34NAIO/img/karta-*.svg
"""
import os
import re

import numpy as np

from obrazky_naio_nis import CERNA, CERVENA, IMG, MODRA, SEDA, ZLUTA, Svg, vyrez
from obrazky_naio_ustni import SVCERV, SVMODRA, ZELENA, odpor

# Příklad z přednášky 06 (kap. 6 poznámek): zisk, póly a nula v Hz bez C_C a s C_C = 3 pF
AV, BEZ_CC, S_CC, NULA = 7710, (136e3, 1.07e6), (640, 14e6), 50e6
SVZEL, FIALOVA = "#cfe8cf", "#7b3fa0"


def pmos(s, x, y, zrc=1, n=""):
    """PMOS s hradlem v bodě x, y; source je nahoře (y − 32), drain dole (y + 32).

    s: plátno, zrc: 1 = kanál vpravo, -1 = vlevo, n: název. Vrací x drainu a source.
    """
    z = zrc
    s.cara(x, y, x + 18 * z, y)
    s.cara(x + 18 * z, y - 15, x + 18 * z, y + 15, s=2.5)
    s.cara(x + 24 * z, y - 18, x + 24 * z, y + 18, s=3)
    s.cara(x + 24 * z, y - 12, x + 42 * z, y - 12, x + 42 * z, y - 32)
    s.cara(x + 24 * z, y + 12, x + 42 * z, y + 12, x + 42 * z, y + 32)
    s.sipka(x + 40 * z, y - 12, x + 30 * z, y - 12, c=CERNA, s=2)
    s.text(x + 52 * z, y + 6, n, 15, "start" if z > 0 else "end", b=True)
    return x + 42 * z


def zdroj_proudu(s, x, y, n):
    """Zdroj proudu do země: kolečko pod bodem x, y s popisem n. s: plátno. Nic nevrací."""
    s.cara(x, y, x, y + 14)
    s.bod(x, y + 32, 18, "#fff")
    s.sipka(x, y + 20, x, y + 42, c=CERNA)
    s.cara(x, y + 50, x, y + 62)
    s.zem(x, y + 62)
    s.text(x + 26, y + 38, n, 16, "start")


def proud_vetve(s, x, y, n, strana=1):
    """Šipka proudu dolů na svislém vodiči x od výšky y (délka 22); n: popis, strana: 1 = vpravo, -1 = vlevo.

    s: plátno. Nic nevrací.
    """
    s.sipka(x, y, x, y + 20)
    s.text(x + 10 * strana, y + 18, n, 16, "start" if strana > 0 else "end", CERVENA, True)


def napeti(s, x1, y1, x2, y2, n, tx, ty, a="start"):
    """Šipka napětí od kladného ke zápornému bodu; n: popis na tx, ty se zarovnáním a. s: plátno. Nic nevrací."""
    s.sipka(x1, y1, x2, y2, ZELENA, 2)
    s.text(tx, ty, n, 17, a, ZELENA, True)


def svorka(s, x, y, x2=None):
    """Svorka (prázdné kolečko) v bodě x, y, volitelně s vodičem k x2. s: plátno. Nic nevrací."""
    if x2 is not None:
        s.cara(x, y, x2, y)
    s.bod(x, y, 4, "#fff")


def legenda(s, y):
    """Řádek s významem barev šipek na výšce y. s: plátno. Nic nevrací."""
    s.text(s.w / 2 - 8, y, "zeleně napětí", 14, "end", ZELENA)
    s.text(s.w / 2 + 8, y, "červeně proudy", 14, "start", CERVENA)


def par(s, x, y=250):
    """Vstupní pár M1, M2 se zdrojem proudu, svorkami a šipkou v_{id}.

    s: plátno, x: osa souměrnosti, y: výška hradel. Vrací x drainu M1 a M2.
    """
    s.nmos(x - 104, y, 1, "M1")
    s.nmos(x + 104, y, -1, "M2")
    s.cara(x - 62, y + 32, x - 62, y + 48, x + 62, y + 48, x + 62, y + 32)
    s.bod(x, y + 48, 3)
    zdroj_proudu(s, x, y + 48, "")
    s.text(x + 26, y + 88, "I_{TAIL}", 16, "start", CERVENA, True)
    for z in (-1, 1):
        svorka(s, x + 130 * z, y, x + 104 * z)
        s.cara(x + 130 * z, y + 8, x + 130 * z, y + 152, c=ZELENA, s=1.2, d="4 4")
    napeti(s, x - 126, y + 146, x + 124, y + 146, "v_{id} = v_{G1} − v_{G2}", x, y + 166, "middle")
    return x - 62, x + 62


def vystup(s, x, y, x2, dno, n="v_{out}"):
    """Výstupní svorka x, y s vodičem k x2 a šipkou napětí n k zemi ve výšce dno. s: plátno. Nic nevrací."""
    svorka(s, x, y, x2)
    s.zem(x, dno)
    napeti(s, x, y + 9, x, dno - 5, n, x - 8, dno - 22, "end")


def par_se_zrcadlem(s, x):
    """Pár s PMOS zrcadlem M3, M4 bez výstupu; s: plátno, x: osa. Vrací x drainu M1 a M2."""
    s.cara(x - 90, 40, x + 90, 40, s=3)
    s.text(x, 28, "V_{DD}", 16)
    for g, z, n in ((x - 20, -1, "M3"), (x + 20, 1, "M4")):
        d = pmos(s, g, 90, z, n)
        s.cara(d, 58, d, 40)
        s.cara(d, 122, d, 218)
    s.cara(x - 20, 90, x + 20, 90)
    s.cara(x, 90, x, 140, x - 62, 140)
    s.bod(x, 90, 3)
    s.bod(x - 62, 140, 3)
    s.bod(x + 62, 170, 3)
    return par(s, x)


def par_plny_zisk():
    """Signálové proudy v páru se zrcadlem a definice zisku. Uloží SVG, nic nevrací."""
    s = Svg(440, 500)
    l, r = par_se_zrcadlem(s, 200)
    s.sipka(l - 16, 158, l - 16, 190)
    s.text(l - 26, 180, "g_{m}v_{id}/2", 16, "end", CERVENA, True)
    s.sipka(r + 16, 124, r + 16, 154)
    s.text(r + 28, 136, "g_{m}v_{id}/2", 16, "start", CERVENA, True)
    s.text(r + 28, 155, "přes zrcadlo", 14, "start", CERVENA)
    s.sipka(r + 16, 212, r + 16, 184)
    s.text(r + 28, 206, "g_{m}v_{id}/2", 16, "start", CERVENA, True)
    s.sipka(364, 182, 392, 182)
    s.text(380, 204, "i_{out}", 16, "middle", CERVENA, True)
    vystup(s, 412, 170, r, 340)
    s.text(220, 452, "i_{out} = g_{m}v_{id}/2 + g_{m}v_{id}/2 = g_{m}v_{id}", 16, b=True)
    legenda(s, 482)
    s.uloz("par-zisk", "karta-")


def ota5():
    """Pětitranzistorový OTA se zátěží C_L, klidovými proudy a napětími. Uloží SVG, nic nevrací."""
    s = Svg(440, 470)
    l, r = par_se_zrcadlem(s, 200)
    for x, z in ((l, -1), (r, 1)):
        s.sipka(x, 186, x, 206)
        s.text(x + 10 * z, 204, "I_{TAIL}/2", 15, "end" if z < 0 else "start", CERVENA, True)
    s.text(l - 10, 136, "zrcadlový", 14, "end", MODRA)
    s.text(l - 10, 152, "uzel", 14, "end", MODRA)
    s.cara(364, 170, 364, 232)
    s.bod(364, 170, 3)
    s.cara(349, 232, 379, 232, s=3)
    s.cara(349, 240, 379, 240, s=3)
    s.cara(364, 240, 364, 270)
    s.zem(364, 270)
    s.text(345, 224, "C_{L}", 16, "end", b=True)
    vystup(s, 416, 170, r, 340)
    s.text(220, 436, "M5 = zdroj proudu I_{TAIL}", 15)
    legenda(s, 460)
    s.uloz("ota5", "karta-")


def par_odpory():
    """Diferenční pár s odpory R a diferenčním výstupem. Uloží SVG, nic nevrací."""
    s = Svg(400, 450)
    s.cara(110, 36, 290, 36, s=3)
    s.text(200, 26, "V_{DD}", 16)
    l, r = par(s, 200, 220)
    for x, z in ((l, -1), (r, 1)):
        odpor(s, x, 36, 110, "R", z)
        s.cara(x, 110, x, 188)
        s.bod(x, 140, 3)
        svorka(s, x - 20 * z, 140, x)
        s.sipka(x, 154, x, 174)
        s.text(x + 10 * z, 172, "I_{D1}" if z < 0 else "I_{D2}", 16, "end" if z < 0 else "start", CERVENA, True)
    napeti(s, r - 28, 140, l + 30, 140, "ΔV_{o}", 200, 128, "middle")
    s.text(200, 258, "V_{c}", 15)
    s.text(200, 412, "zisk = ΔV_{o} / V_{id}", 17, b=True)
    legenda(s, 438)
    s.uloz("par-odpory", "karta-")


def zatez_zrcadlem(s, x, druh):
    """Zesilovací stupeň s aktivní zátěží nakreslenou jako celé zrcadlo M3-M2 s proudem I_ref.

    s: plátno, x: svislice tranzistorů M1 a M2, druh: cs, cd nebo cg. Vrací výšky (výstup, hradlo M1, vstup, zem).
    """
    m, dno = x - 114, 346
    if druh == "cd":
        yz, y1, y, dno = 250, 110, 180, 326
        s.cara(x - 60, 40, x + 40, 40, s=3)
        s.text(x - 10, 28, "V_{DD}", 16)
        s.nmos(x - 42, y1, 1, "M1")
        s.cara(x, 78, x, 40)
        s.cara(x, 142, x, 218)
        s.nmos(x - 42, yz, 1, "M2")
        s.nmos(x - 72, yz, -1, "M3")
        for a in (x, m):
            s.cara(a, 282, a, dno)
            s.zem(a, dno)
        s.cara(m - 22, 138, m + 22, 138, s=3)
        s.text(m + 28, 142, "V_{DD}", 14, "start")
        s.cara(m, 138, m, 218)
        s.bod(m, 168, 16, "#fff")
        s.sipka(m, 157, m, 177, c=CERNA)
        s.text(m - 22, 174, "I_{ref}", 16, "end", CERVENA, True)
        uzel = 206
    else:
        yz, y1, y = 100, 236 if druh == "cs" else 210, 168 if druh == "cs" else 156
        s.cara(m - 20, 40, x + 40, 40, s=3)
        s.text((m + x) / 2, 28, "V_{DD}", 16)
        pmos(s, x - 42, yz, 1, "M2")
        pmos(s, x - 72, yz, -1, "M3")
        for a in (x, m):
            s.cara(a, 68, a, 40)
        s.cara(x, 132, x, y1 - 32)
        s.nmos(x - 42, y1, 1, "M1")
        zdroj_proudu(s, m, 132, "")
        s.text(m - 24, 170, "I_{ref}", 16, "end", CERVENA, True)
        uzel = 144
    s.cara(x - 72, yz, x - 42, yz)
    s.cara(x - 57, yz, x - 57, uzel, m, uzel)
    s.bod(x - 57, yz, 3)
    s.bod(m, uzel, 3)
    s.bod(x, y, 3)
    vst = y1
    if druh == "cs":
        s.cara(x, y1 + 32, x, dno)
        s.zem(x, dno)
    if druh == "cg":
        svorka(s, x - 60, y1, x - 42)
        s.text(x - 68, y1 + 6, "V_{B}", 16, "end")
        vst = 262
        s.cara(x, y1 + 32, x, 280)
        s.bod(x, vst, 3)
        zdroj_proudu(s, x, 280, "I_{B}")
        dno = 342
    return y, y1, vst, dno


def stupen(druh):
    """Zesilovací stupeň se šipkami napětí a proudu; druh: cs, cd nebo cg. Uloží SVG, nic nevrací."""
    s = Svg(460, 426)
    x = 250
    y, y1, vst, dno = zatez_zrcadlem(s, x, druh)
    if druh == "cs":
        svorka(s, 70, y1, x - 42)
        s.zem(70, dno)
        napeti(s, 70, y1 + 9, 70, dno - 5, "v_{in} = v_{gs}", 80, 300)
        s.sipka(x, 178, x, 196)
        s.text(x - 10, 196, "g_{m1}v_{in}", 16, "end", CERVENA, True)
        t = "v_{in} kladné → v_{out} záporné (obrací fázi)"
    elif druh == "cd":
        svorka(s, 60, y1, x - 42)
        s.zem(60, dno)
        napeti(s, 60, y1 + 9, 60, dno - 5, "v_{in}", 50, 230, "end")
        napeti(s, x - 36, 128, x - 8, 160, "v_{gs}", x - 34, 162, "end")
        proud_vetve(s, x, 184, "I_{D}", 1)
        t = "v_{out} = v_{in} − v_{gs}, proto je zisk pod 1"
    else:
        svorka(s, 70, vst, x)
        s.zem(70, dno)
        napeti(s, 70, vst + 9, 70, dno - 5, "v_{in}", 80, 312)
        s.sipka(96, vst - 10, 128, vst - 10)
        s.text(112, vst - 20, "i_{in}", 16, "middle", CERVENA, True)
        t = "r_{in} = v_{in} / i_{in}, výstup je ve fázi se vstupem"
    vystup(s, 400, y, x, dno)
    s.text(230, 384, "aktivní zátěž: M2 (zrcadlí proud z M3)" + (",  R_{L} = r_{ds2}" if druh == "cg" else ""), 15, c=MODRA, b=True)
    s.text(230, 403, t, 15, b=True)
    legenda(s, 421)
    s.uloz(druh, "karta-")


def stupne_prehled():
    """Tři zesilovací stupně vedle sebe s celým zrcadlem v zátěži a jejich výřezy nis-cs, nis-cd, nis-cg. Nic nevrací."""
    s = Svg(990, 440)
    for i, (d, n, v) in enumerate((("cs", "a) společný zdroj (CS)", "A_{V} = −g_{m1}(r_{ds1} ∥ r_{ds2})"),
                                   ("cd", "b) společný drain, sledovač (CD)", "A_{V} = g_{m1}/(g_{m1}+g_{s1}+g_{ds1}+g_{ds2}) &lt; 1"),
                                   ("cg", "c) společné hradlo (CG)", "r_{in} ≈ (1 + R_{L}/r_{ds1})/(g_{m1}+g_{s1})"))):
        p = Svg(330, 400)
        x = 190
        y, y1, vst, _ = zatez_zrcadlem(p, x, d)
        svorka(p, x + 62, y, x)
        p.text(x + 72, y + 6, "v_{OUT}", 16, "start")
        if d == "cg":
            svorka(p, 62, vst, x)
            p.obd(92, vst - 7, 36, 14)
            p.text(110, vst - 13, "R_{S}", 15)
            p.text(52, vst + 6, "v_{IN}", 16, "end")
        else:
            svorka(p, x - 64, y1, x - 42)
            p.text(x - 73, y1 + 6, "v_{IN}", 16, "end")
        s.o.append(f'<g transform="translate({330 * i} 28)">' + "\n".join(p.o) + "</g>")
        s.text(330 * i + 165, 20, n, 16, b=True)
        s.text(330 * i + 165, 412, "aktivní zátěž M2 zrcadlí proud z M3" + (",  R_{L} = r_{ds2}" if d == "cg" else ""), 14, c=CERNA)
        s.text(330 * i + 165, 433, v, 15, c="#1f5fa8")
    s.uloz("zesilovaci-stupne", "")
    for i, d in enumerate(("cs", "cd", "cg")):
        vyrez("zesilovaci-stupne", d, 330 * i, 0, 330, 440)


def zrcadlo(ref):
    """Jednoduché zrcadlo se šipkami; ref: True = referenční proud určuje odpor R na VDD. Uloží SVG, nic nevrací."""
    s = Svg(400, 370 if ref else 310)
    h = 60 if ref else 0
    y = 170 + h
    s.nmos(180, y, -1, "M1")
    s.nmos(220, y, 1, "M2")
    s.cara(180, y, 220, y)
    s.bod(200, y, 3)
    s.cara(200, y, 200, y - 52, 138, y - 52)
    s.bod(138, y - 52, 3)
    s.cara(138, y + 32, 138, y + 58, 262, y + 58, 262, y + 32)
    s.bod(200, y + 58, 3)
    s.zem(200, y + 58)
    if ref:
        s.cara(90, 40, 190, 40, s=3)
        s.text(140, 28, "V_{DD}", 16)
        odpor(s, 138, 40, 128, "R")
        s.cara(138, 128, 138, y - 32)
        napeti(s, 116, 46, 116, 122, "V_{DD} − V_{GS}", 108, 90, "end")
        s.sipka(138, 138, 138, 160)
        s.text(128, 158, "I_{REF}", 16, "end", CERVENA, True)
    else:
        svorka(s, 138, 50)
        s.cara(138, 54, 138, y - 32)
        s.sipka(138, 70, 138, 92)
        s.text(128, 88, "I_{REF}", 16, "end", CERVENA, True)
    s.cara(262, y - 32, 262, y - 62, 330, y - 62)
    svorka(s, 330, y - 62)
    s.sipka(312, y - 74, 280, y - 74)
    s.text(296, y - 84, "I_{OUT}", 16, "middle", CERVENA, True)
    s.cara(262, y + 58, 336, y + 58)
    svorka(s, 330, y + 58)
    napeti(s, 330, y - 53, 330, y + 48, "V_{OUT}", 338, y + 4)
    napeti(s, 200, y + 9, 200, y + 52, "V_{GS}", 194, y + 48, "end")
    legenda(s, y + 100)
    s.text(200, y + 122, "I_{REF} = (V_{DD} − V_{GS}) / R" if ref else "stejné V_{GS} → proudy v poměru W/L", 15, b=True)
    s.uloz("reference" if ref else "zrcadlo", "karta-")


def kaskoda():
    """Měření výstupního odporu kaskódy zkušebním zdrojem v_x. Uloží SVG, nic nevrací."""
    s = Svg(400, 350)
    x, dno = 190, 282
    s.nmos(x - 42, 100, 1, "M4")
    s.nmos(x - 42, 210, 1, "M2")
    s.cara(x, 68, x, 40, 330, 40)
    s.cara(x, 132, x, 178)
    s.bod(x, 155, 3)
    s.cara(x, 242, x, dno)
    s.zem(x, dno)
    for y in (100, 210):
        s.cara(x - 42, y, 70, y)
    s.cara(70, 100, 70, dno)
    s.bod(70, 210, 3)
    s.zem(70, dno)
    s.text(62, 158, "hradla", 14, "end")
    s.text(62, 175, "v = 0", 14, "end")
    s.cara(330, 40, 330, 140)
    s.bod(330, 160, 20, "#fff")
    s.text(330, 166, "~", 24)
    s.cara(330, 180, 330, dno)
    s.zem(330, dno)
    napeti(s, 362, 134, 362, 188, "v_{x}", 370, 166)
    s.sipka(290, 28, 250, 28)
    s.text(270, 20, "i_{x}", 17, "middle", CERVENA, True)
    s.cara(x, 155, 256, 155)
    napeti(s, 256, 162, 256, dno - 6, "v_{s}", 264, 224)
    s.zem(256, dno)
    napeti(s, x - 36, 116, x - 8, 150, "v_{gs4}", x - 34, 148, "end")
    s.text(200, 322, "v_{s} = i_{x}r_{o2},  v_{gs4} = −v_{s},  R_{out} = v_{x}/i_{x}", 16, b=True)
    legenda(s, 344)
    s.uloz("kaskoda", "karta-")


def kompenzace(s, x, y1, y2, x2, rx, ry, rw, rh):
    """Větev R_Z a C_C ve fialovém rámečku: svisle R_Z na x od y1 k y2, pak vodorovně C_C k x2.

    s: plátno, rx, ry, rw, rh: poloha a rozměry rámečku. Nic nevrací.
    """
    s.o.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="8" fill="#f1e6f7" stroke="{FIALOVA}" '
               'stroke-width="2" stroke-dasharray="6 4"/>')
    s.cara(x, y1, x, y2)
    m = (ry + y2) / 2 - 4
    s.obd(x - 8, m - 18, 16, 36)
    s.text(x - 13, m + 6, "R_{Z}", 16, "end", FIALOVA, True)
    c = (x + rx + rw) / 2
    s.cara(x, y2, c - 4, y2)
    s.cara(c + 4, y2, x2, y2)
    for q in (c - 4, c + 4):
        s.cara(q, y2 - 14, q, y2 + 14, s=3)
    s.text(c + 4, y2 - 22, "C_{C}", 16, c=FIALOVA, b=True)
    s.text(rx + rw / 2, ry + rh + 17, "kompenzace", 15, c=FIALOVA, b=True)


def oz_kompenzace():
    """Náhradní obvod OZ s kapacitami a zvýrazněnou kompenzací R_Z, C_C. Uloží SVG, nic nevrací."""
    s = Svg(440, 520)
    for y, v, z, r, c, w in ((62, "v_{id}", "g_{m1}v_{id}", "R_{I}", "C_{I}", "v_{1}"),
                             (322, "v_{1}", "g_{m6}v_{1}", "R_{II}", "C_{II}", "v_{out}")):
        nahradni(s, y, v, z, (r, ""), w)
        d, x = y + 112, 150 + 55 + 220 / 2
        s.obd(x - 12, y + 6, 24, 100, "#fff", "#fff", 0)
        s.cara(x, y, x, y + 51)
        s.cara(x, y + 61, x, d)
        s.cara(x - 16, y + 51, x + 16, y + 51, s=3)
        s.cara(x - 16, y + 61, x + 16, y + 61, s=3)
        s.text(x + 22, y + 62, c, 16, "start")
    s.text(220, 24, "1. stupeň: R_{I} = r_{o2} ∥ r_{o4}", 16, b=True)
    s.text(150, 268, "2. stupeň:", 16, "end", b=True)
    s.text(150, 288, "R_{II} = r_{o6} ∥ r_{o7} ∥ R_{L}", 15, "end", b=True)
    s.o.append(f'<rect x="236" y="204" width="190" height="64" rx="8" fill="#f1e6f7" stroke="{FIALOVA}" '
               'stroke-width="2" stroke-dasharray="6 4"/>')
    s.cara(412, 62, 432, 62, 432, 244, 382, 244, c=FIALOVA, s=2.5)
    s.obd(336, 236, 46, 16, "#fff", FIALOVA)
    s.cara(336, 244, 296, 244, c=FIALOVA, s=2.5)
    s.cara(296, 230, 296, 258, c=FIALOVA, s=3)
    s.cara(288, 230, 288, 258, c=FIALOVA, s=3)
    s.cara(288, 244, 250, 244, 250, 322, c=FIALOVA, s=2.5)
    s.bod(250, 322, 4, FIALOVA, FIALOVA)
    s.text(359, 228, "R_{Z}", 16, c=FIALOVA, b=True)
    s.text(292, 222, "C_{C}", 16, c=FIALOVA, b=True)
    s.text(262, 288, "kompenzace: z v_{1} na v_{out}", 14, "start", FIALOVA, True)
    s.text(220, 482, "C_{II} obsahuje zátěž C_{L}", 15)
    s.text(220, 506, "C_{C} štěpí póly, R_{Z} posouvá nulu", 16, c=FIALOVA, b=True)
    s.uloz("oz2-kompenzace", "karta-")


def oz2(vstupy=False):
    """Dvoustupňový OZ s číslováním přednášky, napětími stupňů a proudy.

    vstupy: True = místo v_{id} a zisků ukáže krok za krokem, proč je hradlo M2 neinvertující.
    Uloží SVG, nic nevrací.
    """
    s = Svg(730, 550)
    s.cara(30, 40, 600, 40, s=3)
    s.text(300, 28, "V_{DD}", 16)
    x = 270
    for g, z, n in ((x - 20, -1, "M3"), (x + 20, 1, "M4")):
        d = pmos(s, g, 90, z, n)
        s.cara(d, 58, d, 40)
        s.cara(d, 122, d, 218)
    s.cara(x - 20, 90, x + 20, 90)
    s.cara(x, 90, x, 140, x - 62, 140)
    for a, c in ((x, 90), (x - 62, 140), (x + 62, 160)):
        s.bod(a, c, 3)
    s.nmos(x - 104, 250, 1, "M1")
    s.nmos(x + 104, 250, -1, "M2")
    s.cara(x - 62, 282, x - 62, 298, x + 62, 298, x + 62, 282)
    s.bod(x, 298, 3)
    for g, z, n, a in ((92, -1, "", 50), (x - 42, 1, "M5", x), (530, 1, "M7", 572)):
        s.nmos(g, 366, z, n)
        s.zem(a, 398)
    s.text(40, 372, "M8", 15, "end", b=True)
    s.cara(x, 298, x, 334)
    proud_vetve(s, x, 302, "I_{5}")
    s.cara(50, 40, 50, 334)
    s.bod(50, 180, 18, "#fff")
    s.sipka(50, 168, 50, 190, c=CERNA)
    s.text(74, 186, "I_{ref}", 16, "start", CERVENA, True)
    s.cara(92, 366, x - 42, 366)
    s.cara(50, 324, 110, 324, 110, 366)
    s.cara(210, 366, 210, 420, 505, 420, 505, 366, 530, 366)
    for a, c in ((50, 324), (110, 366), (210, 366)):
        s.bod(a, c, 3)
    for z, n in ((-1, "−"), (1, "+")):
        svorka(s, x + 130 * z, 250, x + 104 * z)
        s.text(x + 126 * z, 238, n, 20, b=True)
        if not vstupy:
            s.cara(x + 130 * z, 258, x + 130 * z, 448, c=ZELENA, s=1.2, d="4 4")
    if not vstupy:
        napeti(s, x + 126, 442, x - 124, 442, "v_{id} (od hradla M2 k hradlu M1)", x, 464, "middle")
    d = pmos(s, 530, 160, 1, "M6")
    s.cara(d, 128, d, 40)
    s.cara(x + 62, 160, 530, 160)
    s.cara(d, 192, d, 334)
    s.sipka(d, 100, d, 122)
    s.text(d + 10, 118, "I_{6}", 16, "start", CERVENA, True)
    s.bod(d, 236, 3)
    proud_vetve(s, x - 62, 176, "I_{1} = I_{3}", -1)
    proud_vetve(s, x + 62, 124, "I_{4}")
    proud_vetve(s, x + 62, 180, "I_{2}")
    proud_vetve(s, d, 258, "I_{7}")
    proud_vetve(s, 642, 246, "I_{L}")
    kompenzace(s, 475, 160, 236, d, 436, 172, 112, 84)
    s.bod(475, 160, 3)
    s.bod(420, 160, 3)
    s.zem(420, 330)
    napeti(s, 420, 168, 420, 324, "v_{1}", 428, 300)
    vystup(s, 704, 236, d, 398)
    s.bod(642, 236, 3)
    odpor(s, 642, 236, 398, "R_{L}", -1)
    s.zem(642, 398)
    if vstupy:
        for q, (cx, cy) in enumerate(((x + 108, 276), (x + 40, 192), (402, 190), (d + 48, 113), (684, 296))):
            s.bod(cx, cy, 12, CERVENA, CERVENA)
            s.text(cx, cy + 6, q + 1, 16, c="#fff", b=True)
        for q, r in enumerate(("① hradlo M2 stoupne", "② proud I_{2} vzroste", "③ v_{1} klesne")):
            s.text(75, 456 + 24 * q, r, 17, "start", b=True)
        for q, r in enumerate(("④ proud I_{6} (M6) vzroste", "⑤ v_{out} stoupne")):
            s.text(400, 456 + 24 * q, r, 17, "start", b=True)
        s.text(400, 504, "vstup + je hradlo M2", 17, "start", ZELENA, True)
    else:
        s.text(365, 496, "1. stupeň: v_{1} / v_{id},   2. stupeň: v_{out} / v_{1}", 16, b=True)
        s.text(365, 520, "I_{1} + I_{2} = I_{5},   I_{6} = I_{7} + I_{L}", 16, c=CERVENA, b=True)
    legenda(s, 541)
    s.uloz("oz2-vstupy" if vstupy else "oz2", "karta-")


def proud(s, x, y1, y2, n, nahoru=False, strana=-1):
    """Řízený zdroj proudu mezi y1 a y2 na x; n: popis, nahoru: směr proudu, strana: popis vlevo (-1) nebo vpravo (1).

    s: plátno. Nic nevrací.
    """
    m = (y1 + y2) / 2
    s.cara(x, y1, x, y2)
    s.bod(x, m, 17, "#fff")
    s.sipka(x, m + (11 if nahoru else -11), x, m + (-8 if nahoru else 8))
    s.text(x + 24 * strana, m + 6, n, 16, "start" if strana > 0 else "end", CERVENA, True)


def nahradni(s, y, vstup, zdroj, odpory, vyst, nahoru=False, uzly="GDS"):
    """Jeden stupeň v pí modelu: vstupní svorky, řízený zdroj proudu, odpory k zemi a výstup.

    s: plátno, y: horní vodič, vstup: název vstupního napětí, zdroj: popis zdroje proudu, odpory: názvy odporů,
    vyst: název výstupního napětí, nahoru: směr proudu zdroje, uzly: označení vstupu, horního a dolního vodiče.
    Nic nevrací.
    """
    d, xz, xv = y + 112, 150, s.w - 28
    krok = (xv - xz - 42) / len(odpory)
    svorka(s, 30, y)
    s.text(30, y - 10, uzly[0], 15, b=True)
    napeti(s, 30, y + 9, 30, d - 5, vstup, 38, y + 28)
    s.cara(30, d, xv, d)
    s.cara(xz, y, xv, y)
    s.text(xz, y - 10, uzly[1], 15, b=True)
    proud(s, xz, y, d, zdroj, nahoru)
    for i, n in enumerate(odpory):
        x = xz + 55 + krok * i
        odpor(s, x, y, d, n)
        s.bod(x, y, 3)
        s.bod(x, d, 3)
    svorka(s, xv, y)
    napeti(s, xv, y + 9, xv, d - 5, vyst, xv - 8, d - 12, "end")
    s.zem(xz, d)
    s.text(xz + 22, d + 18, uzly[2], 15, "start", b=True)


def oz_nahradni():
    """Náhradní obvod dvoustupňového OZ pro nízké kmitočty, stupně pod sebou. Uloží SVG, nic nevrací."""
    s = Svg(440, 470)
    s.text(220, 20, "1. stupeň: M2 a M4", 17, b=True)
    nahradni(s, 58, "v_{id}", "g_{m1}v_{id}", ("r_{o2}", "r_{o4}"), "v_{1}")
    s.text(220, 218, "v_{1} = −g_{m1}(r_{o2} ∥ r_{o4})·v_{id}", 16, b=True)
    s.cara(10, 236, 430, 236, c=SEDA)
    s.text(220, 260, "2. stupeň: M6, M7 a zátěž", 17, b=True)
    nahradni(s, 296, "v_{1}", "g_{m6}v_{1}", ("r_{o6}", "r_{o7}", "R_{L}"), "")
    s.text(426, 280, "v_{out}", 16, "end", ZELENA, True)
    s.text(220, 456, "v_{out} = −g_{m6}(r_{o6} ∥ r_{o7} ∥ R_{L})·v_{1}", 16, b=True)
    s.uloz("oz2-nahradni", "karta-")


def stupne_nahradni():
    """Náhradní obvody OTA, stupně CS a sledovače CD. Uloží tři SVG, nic nevrací."""
    for jm, v, z, o, n, t, u in (
            ("ota5", "v_{id}", "g_{m1}v_{id}", ("r_{o2}", "r_{o4}"), True, "v_{out} = g_{m1}(r_{o2} ∥ r_{o4})·v_{id}", "GDS"),
            ("cs", "v_{in}", "g_{m1}v_{in}", ("r_{ds1}", "r_{ds2}"), False, "v_{out} = −g_{m1}(r_{ds1} ∥ r_{ds2})·v_{in}", "GDS"),
            ("cd", "v_{in}", "g_{m1}v_{gs}", ("1/g_{s1}", "r_{ds1}", "r_{ds2}"), True, "v_{gs} = v_{in} − v_{out}", "GSD")):
        s = Svg(440, 212)
        nahradni(s, 38, v, z, o, "" if jm == "cd" else "v_{out}", n, u)
        if jm == "cd":
            s.text(426, 22, "v_{out}", 16, "end", ZELENA, True)
        s.text(220, 202, t, 16, b=True)
        s.uloz(jm + "-nahradni", "karta-")


def plovouci_nahradni(druh):
    """Pí model tranzistoru, jehož source není na zemi; druh: cg, kaskoda nebo cmrr. Uloží SVG, nic nevrací."""
    s = Svg(400, 400)
    x, yd, ys, dno = 170, 60, 200, 320  # osa zdroje proudu, výška drainu, source a země
    gm = {"cg": "(g_{m1}+g_{s1})v_{gs}", "kaskoda": "g_{m4}v_{gs4}", "cmrr": "g_{m}v_{gs}"}[druh]
    proud(s, x, yd, ys, gm)
    s.cara(x, yd, 340, yd)
    s.cara(x, ys, 250, ys)
    s.text(x, yd - 10, "D", 15, b=True)
    s.text(x + 12, ys + 20, "S", 15, "start", b=True)
    if druh != "cmrr":
        odpor(s, 235, yd, ys, "r_{ds1}" if druh == "cg" else "r_{o4}")
        s.bod(235, yd, 3)
        s.bod(235, ys, 3)
    if druh == "cg":
        s.cara(70, ys, x, ys)
        svorka(s, 70, ys)
        s.zem(70, dno)
        napeti(s, 70, ys + 9, 70, dno - 5, "v_{in}", 80, ys + 64)
        s.sipka(90, ys - 12, 124, ys - 12)
        s.text(106, ys - 22, "i_{in}", 16, "middle", CERVENA, True)
        odpor(s, 340, yd, dno, "R_{L}")
        s.zem(340, dno)
        t = ("hradlo je na zemi: v_{gs} = −v_{in}", "r_{in} = v_{in} / i_{in}")
    elif druh == "kaskoda":
        odpor(s, x, ys, dno, "r_{o2}", -1)
        s.zem(x, dno)
        s.cara(x, ys, 250, ys)
        s.zem(250, dno)
        napeti(s, 250, ys + 6, 250, dno - 5, "v_{s}", 258, ys + 64)
        s.cara(340, yd, 340, 170)
        s.bod(340, 190, 20, "#fff")
        s.text(340, 197, "~", 24)
        s.cara(340, 210, 340, dno)
        s.zem(340, dno)
        napeti(s, 370, 164, 370, 218, "v_{x}", 374, 152, "middle")
        s.sipka(310, yd - 12, 275, yd - 12)
        s.text(292, yd - 22, "i_{x}", 16, "middle", CERVENA, True)
        t = ("hradlo je na zemi: v_{gs4} = −v_{s}", "R_{out} = v_{x} / i_{x}")
    else:
        odpor(s, x, ys, dno, "2R_{ss}", -1)
        s.zem(x, dno)
        s.zem(250, dno)
        napeti(s, 250, ys + 6, 250, dno - 5, "v_{s}", 258, ys + 64)
        svorka(s, 40, ys - 70)
        s.text(40, ys - 80, "G", 15, b=True)
        s.zem(40, dno)
        napeti(s, 40, ys - 61, 40, dno - 5, "v_{cm}", 50, ys + 34)
        odpor(s, 290, yd, 180, "R")
        s.bod(290, yd, 3)
        s.zem(290, 180)
        svorka(s, 350, yd, 340)
        s.zem(350, dno)
        napeti(s, 350, yd + 9, 350, dno - 5, "v_{o}", 342, 250, "end")
        t = ("v_{gs} = v_{cm} − v_{s},  r_{o} zanedbán", "v_{o} = −R·g_{m}v_{gs}")
    s.text(200, 362, t[0], 16, b=True)
    s.text(200, 388, t[1], 16, b=True)
    s.uloz(druh + "-nahradni", "karta-")


def cmrr_sipky():
    """Polovina páru pro rozdílový a souhlasný signál se šipkami napětí. Uloží SVG, nic nevrací."""
    s = Svg(400, 380)
    dno = 290
    for x, je in ((44, False), (244, True)):
        s.text(x + 56, 22, "souhlasný signál" if je else "rozdílový signál", 16, b=True)
        d = s.nmos(x, 160)
        odpor(s, d, 50, 128, "R", -1)
        s.cara(d - 14, 50, d + 14, 50)
        s.bod(d, 114, 3)
        svorka(s, x - 14, 160, x)
        s.zem(x - 14, dno)
        napeti(s, x - 14, 169, x - 14, dno - 5, "v_{cm}" if je else "v_{id}/2", x - 6, 226)
        svorka(s, d + 58, 114, d)
        s.zem(d + 58, dno)
        napeti(s, d + 58, 123, d + 58, dno - 5, "v_{o}", d + 50, 180, "end")
        if je:
            odpor(s, d, 192, dno, "")
            proud_vetve(s, d, 195, "i_{d}")
            s.text(d + 12, 262, "2R_{ss}", 15, "start")
        else:
            s.cara(d, 192, d, dno)
            proud_vetve(s, d, 215, "i_{d}")
        s.zem(d, dno)
    s.text(100, 330, "v_{o}/(v_{id}/2) = R·g_{m}", 15, b=True)
    s.text(300, 330, "v_{o}/v_{cm} ≈ R/(2R_{ss})", 15, b=True)
    s.text(200, 354, "v_{o}: velikost změny na drainu", 14)
    s.cara(200, 14, 200, 338, c=SEDA)
    legenda(s, 374)
    s.uloz("cmrr", "karta-")


def zateze():
    """Čtyři zátěže diferenčního páru. Uloží SVG, nic nevrací."""
    s = Svg(480, 470)
    data = (("odpory", "malý zisk"), ("PMOS diody", "malý zisk, stabilní bod"),
            ("PMOS zdroje", "velký zisk, nutná CMFB"), ("PMOS zrcadlo", "jednoduchý výstup"))
    for i, (n, p) in enumerate(data):
        x0, y0 = 240 * (i % 2), 235 * (i // 2)
        s.text(x0 + 130, y0 + 22, n, 17, b=True)
        s.cara(x0 + (16 if i == 2 else 70), y0 + 42, x0 + 190, y0 + 42, s=3)
        l, r, y = x0 + 90, x0 + 170, y0 + 96
        if i == 0:
            odpor(s, l, y0 + 42, y + 32, "")
            odpor(s, r, y0 + 42, y + 32, "")
        else:
            for z, x in ((-1, l), (1, r)):
                if i == 1:
                    g = x + 42 * z
                    pmos(s, g, y, -z)
                    s.cara(g, y, g, y + 44, x, y + 44)
                    s.bod(x, y + 44, 3)
                else:
                    pmos(s, x0 + 130 - 2 * z, y, z)
                s.cara(x, y - 32, x, y0 + 42)
            if i == 2:
                m = x0 + 24
                pmos(s, m + 42, y, -1)
                s.cara(m, y - 32, m, y0 + 42)
                s.cara(x0 + 130, y, x0 + 130, y + 44, m, y + 44)
                s.cara(m + 42, y, m + 42, y + 44)
                s.cara(m, y + 32, m, y + 74)
                s.sipka(m, y + 50, m, y + 70)
                s.bod(m, y + 44, 3)
                s.bod(m + 42, y + 44, 3)
                svorka(s, m, y + 78)
                s.bod(x0 + 130, y, 3)
                s.text(m + 8, y + 66, "I_{ref}", 14, "start", CERVENA, True)
            if i == 3:
                s.cara(x0 + 130, y, x0 + 130, y + 44, l, y + 44)
                s.bod(l, y + 44, 3)
        for x in (l, r):
            s.cara(x, y + 32, x, y + 78)
        vy = (r,) if i == 3 else (l, r)
        for x in vy:
            z = 1 if x == r else -1
            s.cara(x, y + 62, x + 26 * z, y + 62)
            s.bod(x + 30 * z, y + 62, 4, "#fff")
        s.text(x0 + 130, y + 98, "k páru M1, M2", 14, c="#555")
        s.text(x0 + 130, y + 119, p, 15, c=MODRA, b=True)
    s.cara(240, 12, 240, 456, c=SEDA)
    s.cara(10, 232, 470, 232, c=SEDA)
    s.uloz("zateze-paru", "karta-")


def lod():
    """Mechanický tlak oxidu STI na kanál a vzdálenosti SA, SB. Uloží SVG, nic nevrací."""
    s = Svg(400, 280)
    s.obd(10, 120, 380, 100, "#eef3fa")
    for x in (10, 320):
        s.obd(x, 120, 70, 68, ZLUTA)
        s.text(x + 35, 160, "STI", 17, b=True)
    s.obd(82, 120, 84, 30, SVMODRA)
    s.obd(234, 120, 84, 30, SVMODRA)
    s.text(124, 141, "source", 15)
    s.text(276, 141, "drain", 15)
    s.obd(166, 84, 68, 30, SVCERV)
    s.text(200, 105, "hradlo", 15, b=True)
    s.sipka(84, 170, 150, 170)
    s.sipka(316, 170, 250, 170)
    s.text(200, 176, "tlak", 17, c=CERVENA, b=True)
    s.text(200, 208, "křemík", 15)
    for a, b, n in ((80, 166, "SA"), (234, 320, "SB")):
        s.cara(a, 58, a, 118, c=MODRA, s=1.5, d="4 3")
        s.cara(b, 58, b, 82, c=MODRA, s=1.5, d="4 3")
        s.sipka((a + b) / 2, 66, a + 4, 66, MODRA, 2)
        s.sipka((a + b) / 2, 66, b - 4, 66, MODRA, 2)
        s.text((a + b) / 2, 54, n, 17, c=MODRA, b=True)
    s.text(200, 26, "vzdálenost hradla od okraje difúze", 16, b=True)
    s.text(200, 246, "NMOS: proud klesá, PMOS: proud roste", 16, b=True)
    s.text(200, 268, "obrana: SA, SB ≥ 2,5 µm", 16, c=ZELENA, b=True)
    s.uloz("lod", "karta-")


def prsty():
    """Jeden široký tranzistor proti čtyřem prstům se sdílenou difúzí. Uloží SVG, nic nevrací."""
    s = Svg(400, 330)
    s.text(75, 24, "1 × W", 18, b=True)
    s.obd(30, 50, 90, 240, SVMODRA)
    s.obd(66, 38, 18, 264, SVCERV)
    s.text(48, 176, "S", 18, b=True)
    s.text(102, 176, "D", 18, b=True)
    s.text(75, 322, "dlouhé hradlo", 15)
    s.text(270, 24, "4 × W/4", 18, b=True)
    s.obd(165, 90, 210, 60, SVMODRA)
    s.obd(180, 60, 180, 14, SVCERV)
    for i in range(4):
        s.obd(196 + 40 * i, 72, 14, 90, SVCERV)
    for i, n in enumerate("SDSDS"):
        s.text((181, 223, 263, 303, 354)[i], 126, n, 17, b=True, c=CERVENA if n == "D" else CERNA)
    s.text(270, 196, "drain sdílí dva prsty:", 15, c=CERVENA, b=True)
    s.text(270, 216, "menší kapacita drainu", 15, c=CERVENA)
    s.text(270, 246, "krátká hradla paralelně:", 15, b=True)
    s.text(270, 266, "menší odpor hradla", 15)
    s.uloz("prsty", "karta-")


def pelgrom():
    """Dva tranzistory s plochou W·L ve vzdálenosti D a vliv plochy na rozptyl. Uloží SVG, nic nevrací."""
    s = Svg(400, 330)
    s.text(200, 22, "Co je ve vztahu", 17, b=True)
    for x in (60, 270):
        s.obd(x, 50, 70, 60, SVMODRA)
        s.text(x + 35, 86, "W·L", 17, b=True)
    s.cara(95, 112, 95, 142, c=CERVENA, s=1.5, d="4 3")
    s.cara(305, 112, 305, 142, c=CERVENA, s=1.5, d="4 3")
    s.sipka(200, 134, 100, 134)
    s.sipka(200, 134, 300, 134)
    s.text(200, 126, "vzdálenost D", 16, c=CERVENA, b=True)
    s.cara(20, 164, 380, 164, c=SEDA)
    s.text(200, 190, "Čtyřnásobná plocha → poloviční σ", 17, b=True)
    s.obd(75, 236, 40, 40, SVMODRA)
    s.obd(240, 206, 80, 80, SVMODRA)
    s.sipka(140, 254, 215, 254, c=CERNA)
    s.text(95, 304, "plocha 1", 15)
    s.text(95, 323, "σ", 17, c=MODRA, b=True)
    s.text(280, 304, "plocha 4", 15)
    s.text(280, 323, "σ/2", 17, c=MODRA, b=True)
    s.uloz("pelgrom", "karta-")


def proudy_oz():
    """Závislost zisku, GB, SR a výkonu OZ na proudu v logaritmických osách. Uloží SVG, nic nevrací."""
    s = Svg(400, 340)
    x0, y0, k = 180, 170, 88
    for i in (-1, 1):
        s.cara(x0 + i * k, 40, x0 + i * k, 300, c=SEDA, s=1)
        s.cara(60, y0 - i * k, 300, y0 - i * k, c=SEDA, s=1)
    s.sipka(60, 300, 330, 300, c=CERNA, s=2)
    s.sipka(60, 300, 60, 30, c=CERNA, s=2)
    for i, n in ((-1, "0,1×"), (0, "1×"), (1, "10×")):
        s.text(x0 + i * k, 320, n, 15)
        s.text(54, y0 - i * k + 5, n, 15, "end")
    s.text(336, 306, "proud I", 15, "start")
    s.text(70, 28, "změna (log)", 15, "start")
    for m, c, n, dy in ((1, CERVENA, "SR a výkon", 0), (.5, ZELENA, "GB", 4), (-1, MODRA, "zisk", 0)):
        s.cara(x0 - 1.2 * k, y0 + m * 1.2 * k, x0 + 1.2 * k, y0 - m * 1.2 * k, c=c, s=3.5)
        s.text(x0 + 1.28 * k, y0 - m * 1.2 * k + 6 + dy, n, 16, "start", c, True)
    s.bod(x0, y0, 5)
    s.uloz("proudy-oz", "karta-")


def preslech():
    """Vazební kapacita mezi agresorem a obětí a uzemněné stínění. Uloží SVG, nic nevrací."""
    s = Svg(400, 350)
    s.text(200, 22, "Bez stínění", 17, b=True)
    s.obd(110, 50, 190, 14, SVCERV)
    s.obd(110, 116, 190, 14, SVMODRA)
    s.text(100, 63, "agresor", 16, "end", CERVENA, True)
    s.text(100, 129, "oběť", 16, "end", MODRA, True)
    s.cara(205, 64, 205, 86)
    s.cara(188, 86, 222, 86, s=3)
    s.cara(188, 94, 222, 94, s=3)
    s.cara(205, 94, 205, 116)
    s.text(232, 96, "C vazební", 15, "start")
    s.cara(320, 68, 342, 68, 342, 42, 384, 42, c=CERVENA, s=2.5)
    s.cesta("M320,132 H342 L346,106 Q352,130 384,132", c=MODRA, s=2.5)
    s.text(352, 156, "rušivý impulz", 15)
    s.cara(20, 176, 380, 176, c=SEDA)
    s.text(200, 202, "Se stíněním", 17, b=True)
    s.obd(110, 226, 190, 14, SVCERV)
    s.obd(110, 262, 190, 14, "#ddd")
    s.obd(110, 298, 190, 14, SVMODRA)
    s.text(100, 239, "agresor", 16, "end", CERVENA, True)
    s.text(100, 275, "stínění", 16, "end", b=True)
    s.text(100, 311, "oběť", 16, "end", MODRA, True)
    s.cara(300, 269, 336, 269, 336, 280)
    s.zem(336, 280)
    s.cara(320, 306, 384, 306, c=MODRA, s=2.5)
    s.text(200, 338, "proud agresora odteče do země", 15)
    s.uloz("preslech", "karta-")


def sea_of_gates():
    """Hradlové pole s propojovacími kanály proti sea-of-gates. Uloží SVG, nic nevrací."""
    s = Svg(400, 290)
    for x0, n, plne in ((10, "Hradlové pole", False), (210, "Sea-of-gates", True)):
        s.text(x0 + 90, 24, n, 17, b=True)
        s.obd(x0, 40, 180, 180, "#fff")
        for r in range(6):
            if not plne and r % 2:
                for j in (8, 15, 22):
                    s.cara(x0 + 4, 40 + 30 * r + j, x0 + 176, 40 + 30 * r + j, c=CERVENA, s=1.5)
                continue
            for q in range(6):
                s.obd(x0 + 30 * q + 2, 42 + 30 * r, 26, 26, SVMODRA, s=1.5)
        if plne:
            s.cara(x0 + 15, 55, x0 + 105, 55, x0 + 105, 145, x0 + 165, 145, c=CERVENA, s=3)
            s.cara(x0 + 45, 205, x0 + 45, 115, x0 + 75, 115, c=CERVENA, s=3)
    s.text(100, 244, "spoje v kanálech", 16, c=CERVENA, b=True)
    s.text(100, 264, "mezi řadami buněk", 15)
    s.text(300, 244, "spoje nad tranzistory", 16, c=CERVENA, b=True)
    s.text(300, 264, "bez kanálů, větší hustota", 15)
    s.uloz("sea-of-gates", "karta-")


def litografie():
    """Šest kroků fotolitografického cyklu (pozitivní rezist) v řezu. Uloží SVG, nic nevrací."""
    s = Svg(400, 492)
    kroky = ("1. oxidace", "2. rezist", "3. expozice", "4. vyvolání", "5. leptání", "6. bez rezistu, mytí")
    for i, n in enumerate(kroky):
        x, y = 15 + 195 * (i % 2), 155 * (i // 2)
        s.text(x + 87, y + 22, n, 16, b=True)
        s.obd(x, y + 112, 175, 28, SEDA)
        diry = ((x, 60), (x + 115, 60))
        for a, w in (diry if i >= 4 else ((x, 175),)):
            s.obd(a, y + 98, w, 14, SVMODRA)
        if i in (1, 2):
            s.obd(x, y + 80, 175, 18, ZLUTA)
        if i in (3, 4):
            for a, w in diry:
                s.obd(a, y + 80, w, 18, ZLUTA)
        if i == 2:
            s.obd(x + 60, y + 80, 55, 18, "#fbe6b8")
            for a, w in diry:
                s.obd(a, y + 54, w, 7, "#333")
            for a in (72, 87, 102):
                s.sipka(x + a, y + 38, x + a, y + 74, "#7b3fa0", 2)
            s.text(x + 30, y + 48, "maska", 14)
            s.text(x + 145, y + 48, "UV", 14, c="#7b3fa0", b=True)
    for q, (c, n) in enumerate(((ZLUTA, "rezist"), (SVMODRA, "oxid"), (SEDA, "křemík"))):
        s.obd(60 + 105 * q, 468, 16, 14, c)
        s.text(82 + 105 * q, 481, n, 15, "start")
    s.uloz("litografie", "karta-")


def prubeh(s, x0, y, v, k, h=22, c=CERNA):
    """Logický průběh: v = řetězec 0/1 po taktech šířky k od x0, y = nulová úroveň, h: výška, c: barva. Nic nevrací."""
    b = []
    for i, z in enumerate(v):
        q = y - h * (z == "1")
        b += [x0 + i * k, q, x0 + (i + 1) * k, q]
    s.cara(*b, c=c, s=2.5)


def assert_fifo():
    """Průběhy clk, write, full a místo, kde assertion ohlásí chybu. Uloží SVG, nic nevrací."""
    s = Svg(400, 270)
    x0, k = 80, 60  # k: perioda hodin
    for i in range(5):
        x = x0 + i * k + 30
        s.cara(x, 30, x, 205, c=CERVENA if i == 3 else SEDA, s=2 if i == 3 else 1.5, d="5 4")
    for y, n in ((60, "clk"), (115, "write"), (170, "full")):
        s.text(68, y - 5, n, 17, "end", b=True)
    prubeh(s, x0, 60, "0101010101", k / 2)
    prubeh(s, x0, 115, "0110001100", k / 2, c=MODRA)
    prubeh(s, x0, 170, "0000011111", k / 2, c=ZELENA)
    for i in range(5):
        s.text(x0 + i * k + 30, 224, "chyba" if i == 3 else "ok", 16, c=CERVENA if i == 3 else ZELENA, b=True)
    s.text(200, 256, "kontroluje se jen na náběžné hraně", 16)
    s.uloz("assert-fifo", "karta-")


def psl_opakovani():
    """Tři druhy opakování v PSL na průběhu signálu a. Uloží SVG, nic nevrací."""
    s = Svg(400, 330)
    x0, k = 90, 42
    for y, n, v, a, b, p in ((70, "a[*3]", "0111000", 1, 4, "třikrát hned po sobě"),
                             (170, "a[=3]", "0101100", 0, 7, "třikrát, mezery kdekoli"),
                             (270, "a[->3]", "0101100", 0, 5, "končí třetím výskytem")):
        s.obd(x0 + a * k, y - 34, (b - a) * k, 42, SVZEL, "none", 0)
        prubeh(s, x0, y, v, k, 24)
        s.text(80, y - 6, n.replace(">", "&gt;"), 18, "end", b=True)
        j = 0
        for i, z in enumerate(v):
            if z == "1":
                j += 1
                s.text(x0 + (i + .5) * k, y - 6, j, 16, c=CERVENA, b=True)
        s.text(x0 + 3.5 * k, y + 30, p, 16)
    s.text(200, 22, "zeleně: takty, které výraz pokryje", 15, c=ZELENA)
    s.uloz("psl-opakovani", "karta-")


def prenos(f, poly, nula=0):
    """Zisk v dB a fáze ve stupních OZ s danými póly.

    f: kmitočty v Hz, poly: velikosti pólů v Hz, nula: kmitočet nuly (kladný = vpravo, záporný = vlevo, 0 = není).
    Vrací dvojici polí (dB, stupně); fáze je součet arkustangent, takže neskáče o 360°.
    """
    f = np.asarray(f, float)
    db, fi = np.full(f.shape, 20 * np.log10(AV)), np.zeros(f.shape)
    for p in poly:
        db = db - 10 * np.log10(1 + (f / p) ** 2)
        fi = fi - np.degrees(np.arctan(f / p))
    if nula:
        db = db + 10 * np.log10(1 + (f / nula) ** 2)
        fi = fi - np.degrees(np.arctan(f / nula))
    return db, fi


def tranzitni(poly, nula=0):
    """Tranzitní kmitočet v Hz (zisk 0 dB) a fáze v něm; poly, nula jako v prenos(). Vrací dvojici čísel."""
    f = np.logspace(5, 9, 40001)
    db, fi = prenos(f, poly, nula)
    i = int(np.argmax(db < 0))
    return f[i], fi[i]


def bode(krivky, dek, db, fi):
    """Osy a křivky Bodeho grafu: nahoře zisk, dole fáze, s vyznačenou úrovní 0 dB a −180°.

    krivky: seznam (póly, nula, barva), dek: první a poslední dekáda, db, fi: rozsahy (min, max, krok).
    Vrací plátno a funkce X(f), Y(dB), P(stupně) pro přepočet na body.
    """
    s = Svg(440, 560)

    def X(f):
        """Kmitočet f v Hz na vodorovnou souřadnici."""
        return round(58 + (np.log10(f) - dek[0]) / (dek[1] - dek[0]) * 366, 1)

    def Y(v):
        """Zisk v dB na svislou souřadnici."""
        return round(36 + (db[1] - v) / (db[1] - db[0]) * 200, 1)

    def P(v):
        """Fáze ve stupních na svislou souřadnici."""
        return round(282 + (fi[1] - v) / (fi[1] - fi[0]) * 200, 1)

    for d in range(dek[0], dek[1] + 1):
        x = X(10.0 ** d)
        s.cara(x, 36, x, 236, c="#e4e4e4", s=1)
        s.cara(x, 282, x, 482, c="#e4e4e4", s=1)
        n = {1: "10", 2: "100", 3: "1k", 4: "10k", 5: "100k", 6: "1M", 7: "10M", 8: "100M", 9: "1G", 10: "10G"}[d]
        s.text(x, 500, n, 13)
    for g, (a, b, k) in ((Y, db), (P, fi)):
        for v in range(a, b + 1, k):
            s.cara(58, g(v), 424, g(v), c="#e4e4e4", s=1)
            s.text(52, g(v) + 5, str(v).replace("-", "−"), 13, "end")
    s.cara(58, Y(0), 424, Y(0), s=1.5)
    s.cara(58, P(-180), 424, P(-180), c=CERVENA, s=2, d="7 4")
    f = np.logspace(dek[0], dek[1], 400)
    for poly, nula, c in krivky:
        a, b = prenos(f, poly, nula)
        for g, v, m in ((Y, a, db), (P, b, fi)):
            q = (v >= m[0]) & (v <= m[1])
            s.cara(*[w for t, u in zip(f[q], v[q]) for w in (X(t), g(u))], c=c, s=3)
    s.text(58, 24, "zisk (dB)", 15, "start", b=True)
    s.text(58, 272, "fáze (°)", 15, "start", b=True)
    s.text(424, 518, "f (Hz)", 14, "end")
    return s, X, Y, P


def pm_bode():
    """Odečet fázové bezpečnosti z Bodeho grafu ve třech krocích. Uloží SVG, nic nevrací."""
    s, X, Y, P = bode([(S_CC, NULA, MODRA)], (1, 9), (-60, 90, 30), (-270, 0, 45))
    ft, fi = tranzitni(S_CC, NULA)
    x = X(ft)
    s.cara(x, Y(0), x, P(fi), c=FIALOVA, s=2, d="5 4")
    s.sipka(x, P(-180), x, P(fi) + 5, ZELENA, 5)
    s.bod(x, Y(0), 5, FIALOVA, FIALOVA)
    s.bod(x, P(fi), 5, MODRA, MODRA)
    for i, (cx, cy) in enumerate(((x + 20, Y(0) - 16), (x + 22, P(fi) - 12), (x - 82, P(-150) + 6))):
        s.bod(cx, cy, 11, CERVENA, CERVENA)
        s.text(cx, cy + 5, i + 1, 15, c="#fff", b=True)
    s.text(x - 8, Y(0) + 22, "f_{T}", 17, "end", FIALOVA, True)
    s.text(x + 38, P(fi) - 6, "−114°", 16, "start", MODRA, True)
    s.text(x - 10, P(-150) + 12, "PM 66°", 17, "end", ZELENA, True)
    s.text(64, P(-180) + 18, "−180° = hranice kmitání", 14, "start", CERVENA, True)
    s.text(220, 546, "① zisk 0 dB   ② fáze tam   ③ kolik chybí do −180°", 15, b=True)
    s.uloz("pm-bode", "karta-")


def pm_komplex():
    """Fázová bezpečnost v komplexní rovině: úhel mezi −1 a průsečíkem s jednotkovou kružnicí. Uloží SVG, nic nevrací."""
    s = Svg(440, 440)
    x0, y0, r = 235, 190, 125
    s.cara(20, y0, 425, y0, s=1.5)
    s.cara(x0, 20, x0, 385, s=1.5)
    ft, fi = tranzitni(S_CC, NULA)
    u = np.radians(fi)
    bx, by = x0 + r * np.cos(u), y0 - r * np.sin(u)
    s.cesta(f"M{x0},{y0} L{x0 - r},{y0} A{r},{r} 0 0 0 {bx:.1f},{by:.1f} Z", SVZEL, "none", 0)
    s.o.append(f'<circle cx="{x0}" cy="{y0}" r="{r}" fill="none" stroke="#888" stroke-width="2" stroke-dasharray="6 4"/>')
    f = np.logspace(6, 9.5, 500)
    a, b = prenos(f, S_CC, NULA)
    m, b = 10 ** (a / 20) * r, np.radians(b)
    px, py = x0 + m * np.cos(b), y0 - m * np.sin(b)
    q = py < 385
    s.cara(*[round(w, 1) for t in zip(px[q], py[q]) for w in t], c=MODRA, s=3)
    s.cara(x0, y0, round(bx, 1), round(by, 1), c=ZELENA, s=2.5)
    s.bod(x0 - r, y0, 6, CERVENA, CERVENA)
    s.bod(round(bx, 1), round(by, 1), 6, FIALOVA, FIALOVA)
    s.text(x0 - r - 10, y0 - 12, "−1", 19, "end", CERVENA, True)
    s.text(x0 - r - 10, y0 + 24, "kmitání", 14, "end", CERVENA)
    s.text(x0 - 86, y0 + 26, "PM 66°", 17, c=ZELENA, b=True)
    s.text(round(bx - 12), round(by + 24), "f_{T}: |A| = 1", 16, "end", FIALOVA, True)
    s.text(x0 + 8, 372, "A(jω), kmitočet roste k nule", 14, "start", MODRA, True)
    s.text(x0 + 94, y0 - 102, "kružnice |A| = 1", 14, "start", "#666")
    s.text(422, y0 + 20, "Re", 15, "end")
    s.text(x0 + 10, 32, "Im", 15, "start")
    s.text(220, 412, "PM = úhel od bodu −1 k průsečíku s kružnicí", 16, b=True)
    s.uloz("pm-komplex", "karta-")


def poly_bode():
    """Bodeho graf OZ bez C_C (červeně) a s C_C (zeleně) s vyznačenými póly a PM. Uloží SVG, nic nevrací."""
    s, X, Y, P = bode([(BEZ_CC, 0, CERVENA), (S_CC, NULA, ZELENA)], (1, 9), (-60, 90, 30), (-270, 0, 45))
    for poly, nula, c, z in ((BEZ_CC, 0, CERVENA, 1), (S_CC, NULA, ZELENA, -1)):
        for i, p in enumerate(poly):
            x, y = X(p), Y(prenos(p, poly, nula)[0])
            for k in (-1, 1):
                s.cara(x - 6, y - 6 * k, x + 6, y + 6 * k, c=c, s=3.5)
            n = f"p_{{{i + 1}}}" + ("'" if z > 0 else "")
            s.text(x + 12 * z, y + (-6 if z > 0 else 20), n, 17, "start" if z > 0 else "end", c, True)
        ft, fi = tranzitni(poly, nula)
        s.bod(X(ft), Y(0), 4, c, c)
        s.cara(X(ft), Y(0), X(ft), P(fi), c=c, s=1.5, d="4 4")
        s.bod(X(ft), P(fi), 4, c, c)
    x, fi = X(tranzitni(S_CC, NULA)[0]), tranzitni(S_CC, NULA)[1]
    s.sipka(x, P(-180), x, P(fi) + 5, ZELENA, 4)
    s.text(x - 6, P(-180) + 20, "PM 66°", 16, "end", ZELENA, True)
    s.text(X(tranzitni(BEZ_CC)[0]) + 8, P(-180) - 8, "PM 2°", 16, "start", CERVENA, True)
    s.text(110, 544, "bez C_{C}", 17, c=CERVENA, b=True)
    s.text(300, 544, "s C_{C} = 3 pF", 17, c=ZELENA, b=True)
    s.uloz("poly-bode", "karta-")


def poly_rovina():
    """Rovina s: póly na záporné ose před kompenzací a po ní, nula vpravo. Osy nejsou v měřítku. Uloží SVG, nic nevrací."""
    s = Svg(440, 470)
    x0 = 300
    s.obd(12, 34, x0 - 12, 380, "#eaf6ea", "none", 0)
    s.obd(x0, 34, 128, 380, "#fbeaea", "none", 0)
    s.text(150, 26, "levá polorovina: stabilní", 15, c=ZELENA, b=True)
    s.text(364, 26, "pravá", 15, c=CERVENA, b=True)
    s.cara(x0, 34, x0, 414, s=1.5)
    s.text(x0 + 8, 52, "jω", 16, "start", b=True)
    for y, n, c, body in ((130, "bez C_{C}", CERVENA, ((195, "p_{1}'", "136 kHz"), (125, "p_{2}'", "1,07 MHz"))),
                          (310, "s C_{C}", ZELENA, ((272, "p_{1}", "640 Hz"), (48, "p_{2}", "14 MHz")))):
        s.cara(12, y, 428, y, s=1.5)
        s.text(422, y - 8, "σ", 16, "end", b=True)
        s.text(24, y - 62, n, 18, "start", c, True)
        for x, p, h in body:
            for k in (-1, 1):
                s.cara(x - 8, y - 8 * k, x + 8, y + 8 * k, c=c, s=4)
            s.text(x, y - 18, p, 18, c=c, b=True)
            s.text(x, y + 28, h, 14, c=c)
    s.bod(364, 310, 8, "#fff", FIALOVA)
    s.text(364, 292, "z_{1}", 18, c=FIALOVA, b=True)
    s.text(364, 338, "50 MHz", 14, c=FIALOVA)
    for a, b in ((195, 268), (125, 54)):
        s.sipka(a, 172, b, 278, "#777", 2.5)
    s.text(160, 232, "póly se rozejdou", 16, b=True)
    s.text(150, 374, "p_{1} dolů k nule, p_{2} nahoru od nuly", 15, b=True)
    s.text(220, 438, "× pól    ○ nula", 16, b=True)
    s.text(220, 460, "vzdálenosti nejsou v měřítku, čísla jsou |p|/2π", 14)
    s.uloz("poly-rovina", "karta-")


def nula_bode(rz=False):
    """Vliv nuly na 50 MHz: bez nuly, nula vpravo a vlevo. Uloží SVG, nic nevrací.

    rz: True = popsat křivky velikostí R_Z (2/g_{m6} dá nulu vlevo na stejném kmitočtu).
    """
    s, X, Y, P = bode([(S_CC, 0, "#888"), (S_CC, NULA, CERVENA), (S_CC, -NULA, ZELENA)], (5, 10), (-90, 60, 30), (-270, 0, 45))
    s.cara(X(NULA), 36, X(NULA), 482, c=FIALOVA, s=1.5, d="5 4")
    s.text(X(NULA) - 6, 54, "nula 50 MHz", 15, "end", FIALOVA, True)
    s.text(X(1.2e9), Y(-32), "s nulou", 15, "start", b=True)
    s.text(X(4e8), Y(-80), "bez nuly", 15, "end", "#666", True)
    n = ("R_{Z} = 0", "R_{Z} = 2/g_{m6}", "R_{Z} = 1/g_{m6}") if rz else ("nula vpravo", "nula vlevo", "bez nuly")
    s.text(424, P(-228), n[0], 15, "end", CERVENA, True)
    s.text(424, P(-76), n[1], 15, "end", ZELENA, True)
    s.text(424, P(-160), n[2], 15, "end", "#666", True)
    s.text(220, 546, "zisk zvednou obě nuly stejně, liší se fáze", 16, b=True)
    s.uloz("rz-bode" if rz else "nula-bode", "karta-")


def nula_schema(rz=False):
    """Druhý stupeň OZ se dvěma cestami signálu z v_1 na výstup: přes M6 a přes C_C. Uloží SVG, nic nevrací.

    rz: True = do cesty s C_C přidat odpor R_Z.
    """
    s = Svg(440, 500)
    s.cara(200, 34, 330, 34, s=3)
    s.text(265, 24, "V_{DD}", 16)
    d = pmos(s, 200, 130, 1, "")
    s.text(d + 10, 116, "M6", 16, "start", b=True)
    s.cara(d, 98, d, 34)
    s.cara(d, 162, d, 338)
    svorka(s, 60, 130, 200)
    s.bod(130, 130, 3)
    s.cara(130, 130, 130, 220, 170, 220)
    if rz:
        s.obd(152, 212, 40, 16, "#f1e6f7", FIALOVA)
        s.text(172, 204, "R_{Z}", 16, c=FIALOVA, b=True)
        s.cara(192, 220, 206, 220)
    else:
        s.cara(170, 220, 206, 220)
    s.cara(206, 206, 206, 234, c=FIALOVA, s=3)
    s.cara(214, 206, 214, 234, c=FIALOVA, s=3)
    s.text(212, 198, "C_{C}", 16, c=FIALOVA, b=True)
    s.cara(214, 220, d, 220)
    s.bod(d, 220, 3)
    svorka(s, 400, 220, d)
    s.nmos(200, 370, 1, "M7")
    s.nmos(170, 370, -1, "M8")
    s.cara(170, 370, 200, 370)
    s.cara(185, 370, 185, 326, 128, 326)
    s.cara(128, 338, 128, 290)
    svorka(s, 128, 286)
    s.sipka(128, 294, 128, 314)
    s.text(138, 312, "I_{ref}", 16, "start", CERVENA, True)
    s.bod(185, 370, 3)
    s.bod(128, 326, 3)
    for a in (d, 128, 400, 60):
        s.zem(a, 402)
    napeti(s, 60, 138, 60, 396, "v_{1}", 50, 240, "end")
    napeti(s, 400, 228, 400, 396, "v_{out}", 392, 290, "end")
    s.sipka(d, 206, d, 176, MODRA, 4)
    s.text(d + 12, 184, "① přes M6: g_{m6}v_{1}", 16, "start", MODRA, True)
    s.sipka(136, 246, 216, 246, CERVENA, 4)
    s.text(74, 270, "② přímo přes C_{C}", 16, "start", CERVENA, True)
    s.text(220, 448, "② proud na výstup přivádí, ① ho odvádí", 15, b=True)
    s.text(220, 478, "R_{Z} omezí proud cesty ②" if rz else "nula: kmitočet, kde by se proudy ① a ② vyrušily", 15, c=FIALOVA, b=True)
    s.uloz("rz-schema" if rz else "nula-schema", "karta-")


def rz_rovina():
    """Rovina s: poloha nuly pro tři velikosti R_Z při nezměněných pólech. Osy nejsou v měřítku. Uloží SVG, nic nevrací."""
    s = Svg(440, 470)
    x0 = 250
    s.obd(12, 34, x0 - 12, 366, "#eaf6ea", "none", 0)
    s.obd(x0, 34, 178, 366, "#fbeaea", "none", 0)
    s.text(131, 26, "levá polorovina", 15, c=ZELENA, b=True)
    s.text(339, 26, "pravá polorovina", 15, c=CERVENA, b=True)
    s.cara(x0, 34, x0, 400, s=1.5)
    for y, n, c, z, t in ((110, "R_{Z} = 0", CERVENA, 350, "ubírá fázi"), (230, "R_{Z} = 1/g_{m6}", "#666", None, "nula zmizí"),
                          (350, "R_{Z} = 2/g_{m6}", ZELENA, 60, "přidává fázi")):
        s.cara(12, y, 428, y, s=1.5)
        s.text(20, y - 44, n, 17, "start", c, True)
        for x, p in ((222, "p_{1}"), (150, "p_{2}")):
            for k in (-1, 1):
                s.cara(x - 7, y - 7 * k, x + 7, y + 7 * k, s=3.5)
            s.text(x, y - 16, p, 17, b=True)
        if z:
            s.bod(z, y, 8, "#fff", FIALOVA)
            s.text(z, y - 16, "z", 18, c=FIALOVA, b=True)
        s.text(20 if z == 60 else z or 340, y + 30, t, 15, "start" if z == 60 else "middle", c, True)
    s.sipka(366, 110, 420, 110, FIALOVA, 4)
    s.sipka(14, 350, 46, 350, FIALOVA, 4)
    s.text(220, 424, "s rostoucím R_{Z} nula utíká vpravo a vrátí se zleva", 15, c=FIALOVA, b=True)
    s.text(220, 450, "× pól    ○ nula    vzdálenosti nejsou v měřítku", 14)
    s.uloz("rz-rovina", "karta-")


def zrcadlo4(wilson):
    """Celé kaskodové (wilson=False) nebo Wilsonovo (True) zrcadlo se šipkami napětí a proudů. Uloží SVG, nic nevrací."""
    s = Svg(420, 400)
    for g, z, a, b in ((180, -1, "M3", "M1"), (240, 1, "M4", "M2")):
        s.nmos(g, 120, z, a)
        s.nmos(g, 230, z, b)
        x = g + 42 * z
        s.cara(x, 152, x, 198)
        s.cara(x, 88, x, 44)
        s.cara(x, 262, x, 290)
        svorka(s, x, 40)
        s.sipka(x, 50, x, 68)
        s.text(x - 10 * -z, 66, "I_{REF}" if z < 0 else "I_{OUT}", 16, "end" if z < 0 else "start", CERVENA, True)
    s.cara(110, 290, 390, 290, s=3)
    s.zem(210, 290)
    for y in (120, 230):
        s.cara(180, y, 240, y)
        s.bod(210, y, 3)
    s.cara(210, 120, 210, 80, 138, 80)
    s.bod(138, 80, 3)
    k = 282 if wilson else 138
    s.cara(210, 230, 210, 176, k, 176)
    s.bod(k, 176, 3)
    napeti(s, 210, 238, 210, 282, "V_{GS}", 218, 268)
    s.cara(286, 40, 370, 40)
    svorka(s, 370, 40)
    napeti(s, 370, 48, 370, 284, "V_{OUT}", 362, 180, "end")
    s.text(210, 336, "dioda M2 měří výstupní proud, M1 ho opravuje" if wilson else "M4 drží stálé napětí na drainu M2", 16, b=True)
    s.text(210, 360, "V_{OUT,min} = V_{T} + 2(V_{GS} − V_{T})", 16, c=ZELENA, b=True)
    legenda(s, 386)
    s.uloz("wilson" if wilson else "kaskoda4", "karta-")


def oz_chyby():
    """Statické neideálnosti OZ jako prvky u ideálního zesilovače. Uloží SVG, nic nevrací."""
    s = Svg(440, 380)
    s.cesta("M270,90 L270,250 L390,170 Z", "#eaf1f8", CERNA, 2.5)
    s.text(284, 136, "+", 22, "start", b=True)
    s.text(284, 220, "−", 22, "start", b=True)
    s.text(326, 176, "A_{0}", 18, b=True)
    s.cara(390, 170, 420, 170)
    svorka(s, 420, 170)
    s.zem(420, 290)
    napeti(s, 420, 178, 420, 284, "V_{OUT}", 412, 262, "end")
    for y, n in ((130, "I_{B1}"), (210, "I_{B2}")):
        svorka(s, 30, y, 270)
        s.sipka(158, y, 182, y)
        s.text(170, y - 12 if y < 200 else y + 24, n, 16, c=CERVENA, b=True)
    s.bod(90, 130, 18, "#fff")
    s.text(90, 136, "+ −", 15)
    napeti(s, 66, 98, 116, 98, "V_{OS}", 90, 88, "middle")
    s.bod(222, 130, 3)
    s.bod(222, 210, 3)
    odpor(s, 222, 130, 210, "R_{id}", -1)
    s.bod(130, 210, 3)
    s.cara(130, 210, 130, 262)
    s.obd(122, 240, 16, 34)
    s.cara(130, 274, 130, 290)
    s.zem(130, 290)
    s.text(114, 264, "R_{icm}", 16, "end")
    s.text(220, 336, "ideálně: A_{0}, R_{id}, R_{icm} → ∞,  V_{OS} = 0,  I_{B} = 0", 15, b=True)
    legenda(s, 364)
    s.uloz("oz-chyby", "karta-")


def rovnovaha():
    """Rovnovážná podmínka OZ: schéma příkladu z přednášky s vyznačeným M4, V_SG4 = V_SG6 a I_6 = I_7. Uloží SVG, nic nevrací."""
    with open(os.path.join(IMG, "oz-prednaska.svg"), encoding="utf-8") as h:
        telo = h.read().split('fill="#fff"/>', 1)[1].rsplit("<text", 1)[0]
    s = Svg(860, 540)
    s.obd(436, 58, 72, 84, "#fff3b8", "#d9a300", 2)
    s.o.append(telo)
    for i, n in enumerate(("M4 =", "výstup", "zrcadla")):
        s.text(516, 74 + 18 * i, n, 15, "start", "#8a6500", True)
    napeti(s, 418, 54, 418, 98, "V_{SG4}", 410, 84, "end")
    napeti(s, 606, 54, 606, 112, "V_{SG6}", 598, 140, "end")
    s.sipka(486, 142, 486, 164)
    s.text(496, 163, "I_{4} = I_{5}/2", 15, "start", CERVENA)
    s.sipka(676, 302, 676, 326)
    s.text(686, 322, "I_{7} = I_{6}", 15, "start", CERVENA)
    s.text(430, 482, "V_{SG4} = V_{SG6}  a  I_{6} = I_{7}  →  M4 je v saturaci", 18, b=True)
    s.text(430, 506, "modrá čísla: S = W/L", 14, c="#1c5aa0")
    legenda(s, 528)
    s.uloz("rovnovaha", "karta-")


def main():
    """Nakreslí všechny obrázky ke kartičkám. Nic nevrací."""
    for d in ("cs", "cd", "cg"):
        stupen(d)
    stupne_prehled()
    for d in ("cg", "kaskoda", "cmrr"):
        plovouci_nahradni(d)
    oz2(True)
    oz_nahradni()
    oz_kompenzace()
    stupne_nahradni()
    zrcadlo(False)
    zrcadlo(True)
    for f in (par_plny_zisk, ota5, kaskoda, oz2, cmrr_sipky, par_odpory, zateze, lod, prsty, pelgrom, proudy_oz, preslech, sea_of_gates, litografie,
              assert_fifo, psl_opakovani, pm_bode, pm_komplex, poly_bode, poly_rovina, nula_bode, nula_schema, rz_rovina):
        f()
    nula_bode(True)
    zrcadlo4(False)
    zrcadlo4(True)
    oz_chyby()
    rovnovaha()
    nula_schema(True)


if __name__ == "__main__":
    main()
