"""Nakreslí obrázky ke kartičkám NAIO (json/magistr-naio.json).

Použití (z kořene repa): python tools/obrazky_naio_karty.py
Výstup: magistr/B2M34NAIO/img/karta-*.svg
"""
from obrazky_naio_nis import CERNA, CERVENA, MODRA, SEDA, ZLUTA, Svg
from obrazky_naio_ustni import SVCERV, SVMODRA, ZELENA, odpor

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


def stupen(druh):
    """Zesilovací stupeň se šipkami napětí a proudu; druh: cs, cd nebo cg. Uloží SVG, nic nevrací."""
    s = Svg(400, 390)
    x, dno = 200, 326
    s.cara(120, 40, 280, 40, s=3)
    s.text(x, 28, "V_{DD}", 16)
    if druh == "cs":
        pmos(s, x - 42, 100, 1, "M2")
        s.cara(x, 68, x, 40)
        s.cara(x, 132, x, 208)
        svorka(s, x - 76, 100, x - 42)
        s.text(x - 86, 106, "V_{B}", 16, "end")
        s.nmos(x - 42, 240, 1, "M1")
        svorka(s, 90, 240, x - 42)
        s.zem(90, dno)
        napeti(s, 90, 249, 90, dno - 5, "v_{in} = v_{gs}", 82, 226, "middle")
        s.cara(x, 272, x, dno)
        s.zem(x, dno)
        s.sipka(x, 184, x, 204)
        s.text(x - 10, 202, "g_{m1}v_{in}", 16, "end", CERVENA, True)
        y = 170
        t = "v_{in} kladné → v_{out} záporné (obrací fázi)"
    elif druh == "cd":
        s.nmos(x - 42, 110, 1, "M1")
        s.cara(x, 78, x, 40)
        svorka(s, 70, 110, x - 42)
        s.zem(70, dno)
        napeti(s, 70, 119, 70, dno - 5, "v_{in}", 80, 230)
        napeti(s, x - 36, 128, x - 8, 160, "v_{gs}", x - 34, 158, "end")
        s.cara(x, 142, x, 218)
        s.nmos(x - 42, 250, 1, "M2")
        svorka(s, x - 66, 250, x - 42)
        s.text(x - 72, 274, "V_{B}", 16, "middle")
        s.cara(x, 282, x, dno)
        s.zem(x, dno)
        proud_vetve(s, x, 188, "I_{D}", -1)
        y = 180
        t = "v_{out} = v_{in} − v_{gs}, proto je zisk pod 1"
    else:
        odpor(s, x, 40, 108, "R_{L}")
        s.cara(x, 108, x, 138)
        s.nmos(x - 42, 170, 1, "M1")
        svorka(s, x - 66, 170, x - 42)
        s.text(x - 74, 176, "V_{B}", 16, "end")
        s.cara(x, 202, x, 236)
        s.bod(x, 236, 3)
        zdroj_proudu(s, x, 250, "I")
        s.cara(x, 236, x, 250)
        svorka(s, 70, 236, x)
        s.zem(70, dno)
        napeti(s, 70, 245, 70, dno - 5, "v_{in}", 80, 292)
        s.sipka(96, 226, 128, 226)
        s.text(112, 216, "i_{in}", 16, "middle", CERVENA, True)
        y = 124
        t = "r_{in} = v_{in} / i_{in}, výstup je ve fázi se vstupem"
    s.bod(x, y, 3)
    vystup(s, 340, y, x, dno)
    s.text(200, 358, t, 15, b=True)
    legenda(s, 382)
    s.uloz(druh, "karta-")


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
    s = Svg(640, 506)
    s.cara(90, 40, 510, 40, s=3)
    s.text(300, 28, "V_{DD}", 16)
    x = 180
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
    zdroj_proudu(s, x, 298, "")
    s.text(x + 24, 340, "I_{5} (M5)", 16, "start", CERVENA, True)
    for z, n in ((-1, "−"), (1, "+")):
        svorka(s, x + 130 * z, 250, x + 104 * z)
        s.text(x + 126 * z, 238, n, 20, b=True)
        if not vstupy:
            s.cara(x + 130 * z, 258, x + 130 * z, 402, c=ZELENA, s=1.2, d="4 4")
    if not vstupy:
        napeti(s, x + 126, 396, x - 124, 396, "v_{id} (od hradla M2 k hradlu M1)", x, 418, "middle")
    d = pmos(s, 440, 160, 1, "M6")
    s.cara(d, 128, d, 40)
    s.cara(x + 62, 160, 440, 160)
    s.cara(d, 192, d, 290)
    s.sipka(d, 100, d, 122)
    s.text(d + 10, 118, "I_{6}", 16, "start", CERVENA, True)
    s.nmos(440, 322, 1, "M7")
    svorka(s, 420, 322, 440)
    s.text(412, 344, "V_{B}", 15)
    s.cara(d, 354, d, 366)
    s.zem(d, 366)
    s.bod(d, 236, 3)
    proud_vetve(s, x - 62, 176, "I_{1} = I_{3}", -1)
    proud_vetve(s, x + 62, 124, "I_{4}")
    proud_vetve(s, x + 62, 180, "I_{2}")
    proud_vetve(s, d, 258, "I_{7}")
    proud_vetve(s, 552, 246, "I_{L}")
    kompenzace(s, 385, 160, 236, d, 346, 172, 112, 84)
    s.bod(385, 160, 3)
    s.bod(330, 160, 3)
    s.zem(330, 330)
    napeti(s, 330, 168, 330, 324, "v_{1}", 338, 300)
    vystup(s, 614, 236, d, 366)
    s.bod(552, 236, 3)
    odpor(s, 552, 236, 366, "R_{L}", -1)
    s.zem(552, 366)
    if vstupy:
        for q, (cx, cy) in enumerate(((x + 108, 276), (x + 40, 192), (312, 190), (d + 48, 113), (594, 296))):
            s.bod(cx, cy, 12, CERVENA, CERVENA)
            s.text(cx, cy + 6, q + 1, 16, c="#fff", b=True)
        for q, r in enumerate(("① hradlo M2 stoupne", "② proud I_{2} vzroste", "③ v_{1} klesne")):
            s.text(30, 416 + 24 * q, r, 17, "start", b=True)
        for q, r in enumerate(("④ proud I_{6} (M6) vzroste", "⑤ v_{out} stoupne")):
            s.text(320, 416 + 24 * q, r, 17, "start", b=True)
        s.text(320, 464, "vstup + je hradlo M2", 17, "start", ZELENA, True)
    else:
        s.text(320, 452, "1. stupeň: v_{1} / v_{id},   2. stupeň: v_{out} / v_{1}", 16, b=True)
        s.text(320, 476, "I_{1} + I_{2} = I_{5},   I_{6} = I_{7} + I_{L}", 16, c=CERVENA, b=True)
    legenda(s, 496)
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
    s = Svg(400, 470)
    data = (("odpory", "malý zisk"), ("PMOS diody", "malý zisk, stabilní bod"),
            ("PMOS zdroje", "velký zisk, nutná CMFB"), ("PMOS zrcadlo", "jednoduchý výstup"))
    for i, (n, p) in enumerate(data):
        x0, y0 = 200 * (i % 2), 235 * (i // 2)
        s.text(x0 + 100, y0 + 22, n, 17, b=True)
        s.cara(x0 + 40, y0 + 42, x0 + 160, y0 + 42, s=3)
        l, r, y = x0 + 60, x0 + 140, y0 + 96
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
                    pmos(s, x0 + 100 - 2 * z, y, z)
                s.cara(x, y - 32, x, y0 + 42)
            if i == 2:
                s.cara(x0 + 100, y, x0 + 100, y + 26)
                s.text(x0 + 100, y + 44, "V_{B}", 15)
            if i == 3:
                s.cara(x0 + 100, y, x0 + 100, y + 44, l, y + 44)
                s.bod(l, y + 44, 3)
        for x in (l, r):
            s.cara(x, y + 32, x, y + 78)
        vy = (r,) if i == 3 else (l, r)
        for x in vy:
            z = 1 if x == r else -1
            s.cara(x, y + 62, x + 26 * z, y + 62)
            s.bod(x + 30 * z, y + 62, 4, "#fff")
        s.text(x0 + 100, y + 98, "k páru M1, M2", 14, c="#555")
        s.text(x0 + 100, y + 119, p, 15, c=MODRA, b=True)
    s.cara(200, 12, 200, 456, c=SEDA)
    s.cara(10, 232, 390, 232, c=SEDA)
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


def main():
    """Nakreslí všechny obrázky ke kartičkám. Nic nevrací."""
    for d in ("cs", "cd", "cg"):
        stupen(d)
    for d in ("cg", "kaskoda", "cmrr"):
        plovouci_nahradni(d)
    oz2(True)
    oz_nahradni()
    oz_kompenzace()
    stupne_nahradni()
    zrcadlo(False)
    zrcadlo(True)
    for f in (par_plny_zisk, ota5, kaskoda, oz2, cmrr_sipky, par_odpory, zateze, lod, prsty, pelgrom, proudy_oz, preslech, sea_of_gates, litografie,
              assert_fifo, psl_opakovani):
        f()


if __name__ == "__main__":
    main()
