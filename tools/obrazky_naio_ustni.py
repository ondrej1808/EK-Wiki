"""Nakreslí obrázky k ústním otázkám NAIO (magistr/B2M34NAIO/12-ustni-otazky.md).

Použití (z kořene repa): python tools/obrazky_naio_ustni.py
Výstup: magistr/B2M34NAIO/img/ustni-*.svg
"""
from math import sqrt

from obrazky_naio_nis import CERNA, CERVENA, MODRA, SEDA, ZLUTA, Svg

ZELENA, SVMODRA, SVCERV = "#2e7d32", "#bcd6f0", "#f3c5bf"
SLABA, SILNA = 25, 8  # gm/ID ve slabé a silné inverzi [1/V]


def panel(s, y0, zrcadlo):
    """Graf chyba proudu / rozdíl napětí hradel se dvěma přímkami o sklonu gm/ID.

    s: plátno, y0: horní okraj panelu, zrcadlo: True = zadané napětí 1 mV, False = zadaný proud 2 %.
    Nic nevrací.
    """
    x0, yd, kx, ky = 62, y0 + 232, 88, 27  # počátek os, body na 1 mV, body na 1 %
    s.text(200, y0 + 18, "Zrcadlo: stejné V_{GS}, liší se proud" if zrcadlo
           else "Pár: stejný proud, liší se V_{GS}", 17, b=True)
    for i in range(1, 4):
        s.cara(x0 + i * kx, yd, x0 + i * kx, y0 + 48, c=SEDA, s=1)
        s.text(x0 + i * kx, yd + 20, i, 15)
    for i in range(1, 7):
        s.cara(x0, yd - i * ky, x0 + 3.3 * kx, yd - i * ky, c=SEDA, s=1)
        if i % 2 == 0:
            s.text(x0 - 8, yd - i * ky + 5, i, 15, "end")
    s.sipka(x0, yd, x0 + 3.45 * kx, yd, c=CERNA, s=2)
    s.sipka(x0, yd, x0, y0 + 44, c=CERNA, s=2)
    s.text(x0 + 10, y0 + 50, "ΔI/I [%]", 15, "start")
    s.text(x0 + 3.45 * kx, yd + 40, "ΔV [mV]", 15, "end")
    for g, c, n in ((SLABA, MODRA, "slabá: 25 V⁻¹"), (SILNA, CERVENA, "silná: 8 V⁻¹")):
        x = min(3.2, 6.3 / (g / 10))
        s.cara(x0, yd, x0 + x * kx, yd - x * g / 10 * ky, c=c, s=3)
        if g == SLABA:
            s.text(x0 + x * kx - 128, yd - 6.3 * ky - 5 + 14, n, 15, "start", c, True)
        else:
            s.text(x0 + 3.3 * kx, yd - 3.3 * ky, n, 15, "end", c, True)
        a, b = (1, g / 10) if zrcadlo else (20 / g, 2)
        if zrcadlo:
            s.cara(x0 + kx, yd, x0 + kx, yd - b * ky, c=CERNA, s=2, d="5 4")
            s.cara(x0 + kx, yd - b * ky, x0, yd - b * ky, c=c, s=2, d="5 4")
            s.text(x0 + kx + 14, yd - (2.15 * ky if g == SLABA else 5), f"{b:.1f} %".replace(".", ","), 16, "start", c, True)
        else:
            s.cara(x0, yd - 2 * ky, x0 + a * kx, yd - 2 * ky, c=CERNA, s=2, d="5 4")
            s.cara(x0 + a * kx, yd - 2 * ky, x0 + a * kx, yd, c=c, s=2, d="5 4")
            s.text(*((x0 + 5, yd - 2 * ky - 8) if g == SLABA else (x0 + a * kx + 6, yd - 8)), f"{a:.1f} mV".replace(".", ","), 16, "start", c, True)
        s.bod(x0 + a * kx, yd - b * ky, f=c, c=c)


def zrcadlo_a_par():
    """Stejný graf čtený dvěma směry: zrcadlo od napětí k proudu, pár od proudu k napětí. Uloží SVG, nic nevrací."""
    s = Svg(400, 575)
    panel(s, 8, True)
    panel(s, 296, False)
    s.uloz("zrcadlo-par", "ustni-")


def eeprom_bunka():
    """Buňka EEPROM: výběrový tranzistor nad paměťovým s plovoucím hradlem. Uloží SVG, nic nevrací."""
    s = Svg(400, 330)
    x = s.nmos(170, 110)
    s.nmos(170, 210)
    s.cara(180, 210, 187, 210, c="#fff", s=4)
    s.cara(188, 194, 188, 226, c=CERVENA, s=3.5)
    s.cara(181, 194, 181, 226, s=2.5)
    s.cara(x, 78, x, 34)
    s.cara(x, 142, x, 178)
    s.cara(x, 242, x, 276)
    s.zem(x, 276)
    s.text(x, 24, "bitový vodič (čtení)", 16, b=True)
    s.cara(120, 110, 170, 110)
    s.cara(120, 210, 170, 210)
    s.text(112, 106, "výběr", 16, "end")
    s.text(112, 124, "řádku", 16, "end")
    s.text(112, 206, "řídicí", 16, "end")
    s.text(112, 224, "hradlo", 16, "end")
    s.text(x + 14, 106, "výběrový", 16, "start", MODRA, True)
    s.text(x + 14, 125, "odpojí buňku", 15, "start")
    s.text(x + 14, 206, "paměťový", 16, "start", MODRA, True)
    s.text(x + 14, 225, "náboj mění V_{T}", 15, "start")
    s.sipka(160, 262, 186, 234)
    s.text(136, 279, "plovoucí hradlo", 15, "middle", CERVENA)
    s.uloz("eeprom-bunka", "ustni-")


def soi():
    """Řez MOSFETem na běžném křemíku a na izolantu (SOI). Uloží SVG, nic nevrací."""
    s = Svg(400, 470)
    for y, je in ((0, False), (235, True)):
        s.text(200, y + 22, "SOI: křemík na izolantu" if je else "Běžný čip: tranzistor v substrátu", 17, b=True)
        s.obd(20, y + 100, 360, 100, "#e8e8e8")
        if je:
            s.obd(20, y + 100, 360, 26, "#fff")
            s.obd(20, y + 126, 360, 34, ZLUTA)
            s.text(200, y + 149, "izolant SiO₂", 16, b=True)
            s.obd(70, y + 100, 80, 26, SVMODRA)
            s.obd(150, y + 100, 100, 26, SVCERV)
            s.obd(250, y + 100, 80, 26, SVMODRA)
        else:
            s.cesta(f"M70 {y+100} v34 q0 16 16 16 h48 q16 0 16 -16 v-34 z", SVMODRA)
            s.cesta(f"M250 {y+100} v34 q0 16 16 16 h48 q16 0 16 -16 v-34 z", SVMODRA)
            s.sipka(110, y + 152, 110, y + 174)
            s.sipka(290, y + 152, 290, y + 174)
            s.text(200, y + 170, "kapacita a svod", 15, c=CERVENA)
        s.text(110, y + 119, "n+", 16)
        s.text(290, y + 119, "n+", 16)
        s.obd(145, y + 92, 110, 8, ZLUTA)
        s.obd(145, y + 68, 110, 24, "#d98b7f")
        s.text(200, y + 86, "hradlo", 15)
        s.text(110, y + 90, "source", 15)
        s.text(290, y + 90, "drain", 15)
        s.text(200, y + 192, "substrát (oddělený)" if je else "substrát P", 15)
    s.uloz("soi", "ustni-")


def opc():
    """Maska a výsledný tvar bez korekce OPC a s ní. Uloží SVG, nic nevrací."""
    s = Svg(400, 330)
    s.text(110, 24, "maska", 17, b=True)
    s.text(290, 24, "tvar na čipu", 17, b=True)
    for y, je in ((50, False), (195, True)):
        s.text(200, y + 112, "s OPC: výsledek odpovídá návrhu" if je else "bez OPC: zakulacené a kratší konce", 16, c=ZELENA if je else CERVENA, b=True)
        s.sipka(196, y + 45, 212, y + 45, c=CERNA)
        s.obd(50, y + 28, 120, 34, SVMODRA)
        if je:
            for x, yy in ((42, 20), (160, 20), (42, 54), (160, 54)):
                s.obd(x, y + yy, 18, 16, SVMODRA)
        s.o.append(f'<rect x="230" y="{y+28}" width="120" height="34" fill="none" stroke="{CERNA}" stroke-width="1.5" stroke-dasharray="5 4"/>')
        o, r = (3, 7) if je else (13, 16)
        s.o.append(f'<rect x="{230+o}" y="{y+29}" width="{120-2*o}" height="32" rx="{r}" fill="{SVCERV}" stroke="{CERVENA}" stroke-width="2"/>')
    s.text(200, 325, "čárkovaně = navržený tvar", 14)
    s.uloz("opc", "ustni-")


def osy(s, x0, y0, w, h, tx, ty):
    """Osy grafu s počátkem x0, y0, délkami w, h a popisky tx, ty. Kreslí do plátna s, nic nevrací."""
    s.sipka(x0, y0, x0 + w, y0, c=CERNA, s=2)
    s.sipka(x0, y0, x0, y0 - h, c=CERNA, s=2)
    s.text(x0 + w, y0 + 38, tx, 15, "end")
    s.text(x0 + 10, y0 - h + 8, ty, 15, "start")


def zisk_proud():
    """Vlastní zisk podle proudu při stálém IC a při stálém W/L (model EKV). Uloží SVG, nic nevrací."""
    s = Svg(400, 330)
    x0, y0 = 56, 262
    osy(s, x0, y0, 322, 225, "I_{D} / I_{D}(IC = 1)", "vlastní zisk [% maxima]")
    for i in range(5):
        x = x0 + 75 * i
        s.cara(x, y0, x, y0 - 200, c=SEDA, s=1)
        s.text(x, y0 + 19, ("0,01", "0,1", "1", "10", "100")[i], 14)
    for k in (50, 100):
        s.cara(x0, y0 - 1.8 * k, x0 + 300, y0 - 1.8 * k, c=SEDA, s=1)
        s.text(x0 - 7, y0 - 1.8 * k + 5, k, 14, "end")
    b = []
    for i in range(61):
        ic = 10 ** (-2 + 4 * i / 60)
        b += [round(x0 + 5 * i, 1), round(y0 - 180 * 2 / (1 + sqrt(1 + 4 * ic)), 1)]
    s.cara(*b, c=CERVENA, s=3)
    y = y0 - 180 * 2 / (1 + sqrt(1 + 0.4))
    s.cara(x0, y, x0 + 300, y, c=MODRA, s=3)
    s.text(x0 + 298, y - 9, "stálé IC (W roste s proudem)", 15, "end", MODRA, True)
    s.text(x0 + 12, y0 - 40, "stálé W/L:", 15, "start", CERVENA, True)
    s.text(x0 + 12, y0 - 21, "víc proudu = větší IC", 15, "start", CERVENA)
    s.uloz("zisk-proud", "ustni-")


def pomer_delek():
    """Proč nesedí poměr dělaný délkou: od obou délek se odečte stejné ΔL. Uloží SVG, nic nevrací."""
    s = Svg(400, 330)
    s.text(200, 24, "Poměr délkou L: chyba", 17, c=CERVENA, b=True)
    for y, d in ((42, 1), (96, 2)):
        w = 140 * d
        s.obd(30, y, w, 32, SVMODRA)
        s.obd(30 + w - 14, y, 14, 32, CERVENA)
        s.text(30 + w / 2 - 7, y + 22, f"{d} − 0,1 = {d-0.1:.1f} µm".replace(".", ","), 15 if d > 1 else 14)
    s.text(188, 64, "ΔL = 0,1 µm", 15, "start", CERVENA)
    s.text(200, 158, "1,9 : 0,9 = 2,11 místo 2", 17, b=True)
    s.cara(20, 178, 380, 178, c=SEDA)
    s.text(200, 206, "Poměr počtem jednotek: sedí", 17, c=ZELENA, b=True)
    for i in range(6):
        x = 24 + 58 * i + (14 if i else 0)
        s.obd(x, 222, 48, 40, ZLUTA if i == 0 else SVMODRA)
        s.obd(x + 40, 222, 8, 40, CERVENA)
        s.text(x + 20, 248, "R" if i == 0 else "O", 16, b=True)
    s.text(200, 290, "každá jednotka má stejnou chybu", 15)
    s.text(200, 316, "5 : 1 = přesně 5", 17, b=True)
    s.uloz("pomer-delek", "ustni-")


def icmr():
    """Napěťový žebřík: co ubírá ze souhlasného rozsahu, čísla z příkladu [6, s. 9-12]. Uloží SVG, nic nevrací."""
    s = Svg(400, 440)

    def y(v):
        """Převede napětí v [V] na svislou souřadnici, kterou vrátí."""
        return 215 - 72 * v

    s.text(200, 20, "Rozsah vstupu páru NMOS", 17, b=True)
    for a, b, f, t in ((2.0, 2.5, SVCERV, "|V_{GS3}| − V_{T1} = 0,5 V"), (-1, 2, "#cfe8cf", "vstup smí být tady"),
                       (-2.15, -1, SVMODRA, "V_{GS1} = 1,15 V"), (-2.5, -2.15, ZLUTA, "V_{DS5(sat)} = 0,35 V")):
        s.obd(110, y(b), 190, 72 * (b - a), f)
        s.text(205, y((a + b) / 2) + 6, t, 15 if b - a < 0.6 else 16)
    for v, t in ((2.5, "V_{DD}"), (2, "max"), (-1, "min"), (-2.5, "V_{SS}")):
        s.cara(100, y(v), 110, y(v))
        s.text(94, y(v) + (4 if v != 2 else 9), t, 16, "end", b=True)
        s.text(308, y(v) + (4 if v != 2 else 9), f"{v:g} V".replace(".", ",").replace("-", "−"), 16, "start")
    s.text(200, 425, "páru NMOS zbyde rozsah posunutý k V_{DD}", 15)
    s.uloz("icmr", "ustni-")


def odpor(s, x, y1, y2, t, strana=1):
    """Svislý odpor mezi y1 a y2 na x s popiskem t; strana 1 = popis vpravo, -1 vlevo. Nic nevrací."""
    m = (y1 + y2) / 2
    s.cara(x, y1, x, y2)
    s.obd(x - 8, m - 20, 16, 40)
    s.text(x + 15 * strana, m + 6, t, 16, "start" if strana > 0 else "end")


def cmrr():
    """Polovina páru pro rozdílový a pro souhlasný signál. Uloží SVG, nic nevrací."""
    s = Svg(400, 350)
    for x, je in ((40, False), (240, True)):
        s.text(x + 50, 22, "souhlasný" if je else "rozdílový", 17, b=True)
        s.text(x + 50, 42, "signál", 17, b=True)
        d = s.nmos(x, 170)
        odpor(s, d, 66, 138, "R")
        s.cara(d - 14, 66, d + 14, 66)
        s.bod(d, 128, 3)
        s.cara(d, 128, d + 34, 128)
        s.text(d + 40, 133, "v_{o}", 16, "start")
        s.text(x - 4, 160, "v_{cm}" if je else "v_{id}/2", 16, "middle")
        if je:
            odpor(s, d, 202, 266, "2R_{ss}")
            s.zem(d, 266)
        else:
            s.zem(d, 214)
            s.cara(d, 202, d, 214)
            s.text(d, 250, "střídavá zem", 15)
    s.text(90, 318, "zisk = R·g_{m}", 16, c=MODRA, b=True)
    s.text(290, 318, "zisk ≈ R / 2R_{ss}", 16, c=CERVENA, b=True)
    s.cara(200, 14, 200, 330, c=SEDA)
    s.uloz("cmrr", "ustni-")


def bode_cl():
    """Vliv desetkrát větší zátěže C_L na jednostupňový a dvoustupňový zesilovač. Uloží SVG, nic nevrací."""
    s = Svg(400, 560)
    for y0, n, a0, v in ((236, "Jednostupňový: PM roste", 60, ((2, 7), (1, 7))), (516, "Dvoustupňový: PM klesá", 80, ((2, 7), (2, 6)))):
        x0, kx, ky = 40, 42, 1.75
        s.text(200, y0 - 212, n, 17, b=True)
        osy(s, x0, y0 - 20, 345, 170, "kmitočet", "zisk [dB]")
        s.text(x0 - 8, y0 - 15, "0", 14, "end")
        for (p1, p2), c, d in zip(v, (MODRA, CERVENA), ("", "8 5")):
            gb = p1 + a0 / 20
            b = [(0, a0), (p1, a0)] + ([(p2, a0 - 20 * (p2 - p1))] if p2 < gb + 0.01 else [(gb, 0)])
            s.cara(*[k for f, m in b for k in (x0 + kx * f, y0 - 20 - ky * m)], c=c, s=3, d=d)
            t = "p_{1}" if a0 == 60 else "p_{2}"
            f = p1 if a0 == 60 else p2
            s.bod(x0 + kx * f, y0 - 20 - ky * max(0, a0 if a0 == 60 else 0), 5, c, c)
            s.text(x0 + kx * f, y0 - 20 - (ky * 60 + 10 if a0 == 60 else 12), t, 15, c=c, b=True)
        if a0 == 60:
            s.bod(x0 + kx * 7, y0 - 20, 5)
            s.text(x0 + kx * 7, y0 - 32, "další pól", 15)
            s.sipka(x0 + kx * 5 - 4, y0 - 6, x0 + kx * 4 + 4, y0 - 6, c=CERNA)
            s.text(x0 + kx * 4.5, y0 + 14, "GB klesá", 15)
        else:
            s.sipka(x0 + kx * 7 - 6, y0 - 50, x0 + kx * 6 + 12, y0 - 50, c=CERNA)
            s.text(x0 + kx * 6.6, y0 - 60, "p_{2} jde k GB", 15)
            s.text(x0 + kx * 5.6, y0 + 2, "GB stejné", 15)
    s.text(40, 552, "plná = C_{L}, čárkovaná = 10× větší C_{L}", 15, "start")
    s.uloz("bode-cl", "ustni-")


def wpe():
    """Odraz iontů od rezistu u hrany jámy a posun prahu podle vzdálenosti [15, s. 32-33]. Uloží SVG, nic nevrací."""
    s = Svg(400, 440)
    s.text(200, 20, "Implantace jámy", 17, b=True)
    s.obd(20, 130, 360, 80, "#eee")
    s.cesta("M120 130 h260 v50 h-240 q-20 0 -20 -20 z", SVMODRA)
    s.obd(20, 62, 100, 68, ZLUTA)
    s.text(70, 102, "rezist", 16)
    s.cesta("M120 130 h60 v18 h-60 z", CERVENA, CERVENA, 1)
    s.text(192, 146, "víc příměsí u hrany", 15, "start", CERVENA)
    s.text(270, 172, "jáma", 16)
    s.text(200, 200, "substrát", 15)
    for x in (250, 300, 350):
        s.sipka(x, 40, x, 118, c=MODRA)
    s.text(196, 48, "ionty", 15, c=MODRA)
    for a, b in ((60, 150), (84, 168)):
        s.cara(b - 14, 36, 122, a, c=MODRA)
        s.sipka(122, a, b, 122, c=CERVENA)
    x0, y0 = 60, 390
    osy(s, x0, y0, 310, 145, "vzdálenost od hrany jámy [µm]", "posun V_{TH} [mV]")
    b = []
    for i in range(57):
        d = 0.2 + 3.3 * i / 56
        b += [round(x0 + 80 * d, 1), round(y0 - 2 * 50 * 2.718 ** (-(d - 0.2) / 0.7), 1)]
    s.cara(*b, c=CERVENA, s=3)
    s.text(x0 - 6, y0 - 95, "50", 14, "end")
    s.text(x0 - 6, y0 + 5, "0", 14, "end")
    for d in (1, 2, 3):
        s.cara(x0 + 80 * d, y0, x0 + 80 * d, y0 + 5)
        s.text(x0 + 80 * d, y0 + 20, d, 14)
    s.text(x0 + 200, y0 - 45, "nad 3 µm skoro nula", 15, c=ZELENA, b=True)
    s.uloz("wpe", "ustni-")


def drc():
    """Pět základních pravidel DRC jako malé náčrty. Uloží SVG, nic nevrací."""
    s = Svg(400, 500)
    m, z, k = SVMODRA, "#bfe3bf", SVCERV
    popis = (("width", "nejmenší šířka"), ("space", "nejmenší mezera"), ("enclosure", "kov kolem kontaktu"),
             ("overlap", "překryv dvou vrstev"), ("extension", "poly za difúzi"))
    for i, (a, b) in enumerate(popis):
        y = 8 + 98 * i
        s.text(186, y + 40, a, 18, "start", b=True)
        s.text(186, y + 62, b, 16, "start")
        if i:
            s.cara(14, y - 4, 386, y - 4, c=SEDA, s=1)
        if i == 0:
            s.obd(20, y + 26, 130, 34, m)
            kota(s, 85, y + 26, 85, y + 60)
        elif i == 1:
            s.obd(20, y + 12, 130, 22, m)
            s.obd(20, y + 58, 130, 22, m)
            kota(s, 85, y + 34, 85, y + 58)
        elif i == 2:
            s.obd(40, y + 10, 90, 72, m)
            s.obd(68, y + 30, 34, 32, "#333")
            kota(s, 102, y + 46, 130, y + 46)
        elif i == 3:
            s.obd(20, y + 26, 84, 40, m)
            s.o.append(f'<rect x="66" y="{y+18}" width="84" height="56" fill="{k}" fill-opacity="0.7" stroke="{CERNA}" stroke-width="2"/>')
            kota(s, 66, y + 46, 104, y + 46)
        else:
            s.obd(20, y + 32, 130, 30, z)
            s.obd(70, y + 8, 28, 78, k)
            kota(s, 84, y + 62, 84, y + 86)
    s.uloz("drc", "ustni-")


def kota(s, x1, y1, x2, y2):
    """Oboustranná červená šipka (kóta) mezi dvěma body; s: plátno. Nic nevrací."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    ux, uy = (x2 > x1) - (x2 < x1), (y2 > y1) - (y2 < y1)
    s.sipka(mx, my, x2 - 3 * ux, y2 - 3 * uy)
    s.sipka(mx, my, x1 + 3 * ux, y1 + 3 * uy)


def boxy():
    """Co vidí test typu black box a co white box. Uloží SVG, nic nevrací."""
    s = Svg(400, 370)
    for y, je in ((0, False), (185, True)):
        s.text(200, y + 24, "White box: kontroly i uvnitř" if je else "Black box: vidím jen výstup", 17, b=True)
        s.obd(80, y + 42, 240, 84, "#fff" if je else "#666")
        s.sipka(16, y + 84, 74, y + 84, c=CERNA)
        s.sipka(320, y + 84, 378, y + 84, c=CERNA)
        s.text(44, y + 74, "vstup", 15)
        s.text(352, y + 74, "výstup", 15)
        for x in (100, 172, 244):
            s.obd(x, y + 64, 54, 40, SVMODRA if je else "#888")
        s.cara(154, y + 84, 172, y + 84)
        s.cara(226, y + 84, 244, y + 84)
        s.text(127, y + 90, "✗", 22, c=CERVENA if je else "#fff", b=True)
        if je:
            s.sipka(127, y + 146, 127, y + 108)
            s.text(127, y + 164, "assertion hlásí chybu hned", 15, "middle", CERVENA, True)
        else:
            s.text(200, y + 150, "chyba se musí dostat až ven", 15)
    s.uloz("black-white-box", "ustni-")


def crv():
    """Blokové schéma náhodné verifikace s omezením (constrained random). Uloží SVG, nic nevrací."""
    s = Svg(400, 470)

    def blok(x, y, w, t, f=SVMODRA):
        """Blok šířky w se středem horní hrany x, y a řádky textu t; f: výplň. Nic nevrací."""
        s.obd(x - w / 2, y, w, 22 + 20 * len(t), f)
        for i, r in enumerate(t):
            s.text(x, y + 26 + 20 * i, r, 16, b=i == 0)

    blok(200, 12, 250, ("omezení + semínko", "co je povolené, opakovatelnost"), ZLUTA)
    s.sipka(200, 74, 200, 94, c=CERNA)
    blok(200, 98, 250, ("generátor", "náhodné stimuly"))
    s.cara(200, 160, 200, 174)
    s.cara(100, 174, 300, 174)
    s.sipka(100, 174, 100, 192, c=CERNA)
    s.sipka(300, 174, 300, 192, c=CERNA)
    blok(100, 196, 160, ("návrh", "testovaný obvod"))
    blok(300, 196, 160, ("model", "správné chování"))
    s.cara(100, 258, 100, 276, 170, 276, 170, 290)
    s.sipka(170, 276, 170, 294, c=CERNA)
    s.cara(300, 258, 300, 276, 230, 276, 230, 290)
    s.sipka(230, 276, 230, 294, c=CERNA)
    blok(200, 298, 250, ("komparátor", "liší se? → chyba"), SVCERV)
    s.sipka(200, 360, 200, 380, c=CERNA)
    blok(200, 384, 330, ("funkční pokrytí", "co se ještě nevyzkoušelo → další běh"), "#cfe8cf")
    s.uloz("crv", "ustni-")


def main():
    """Nakreslí všechny obrázky k ústním otázkám. Nic nevrací."""
    for f in (zrcadlo_a_par, eeprom_bunka, soi, opc, zisk_proud, pomer_delek, icmr, cmrr, bode_cl, wpe, drc, boxy, crv):
        f()


if __name__ == "__main__":
    main()
