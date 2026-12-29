"""Nakreslí vlastní SVG obrázky ke kontrolním otázkám ze skript AMP do magistr/B2M37AMP/img/.

Použití: python tools/obrazky_amp.py [začátek názvu…]   (bez parametru nakreslí všechny)
Obrázky jsou 380 px široké, aby byly čitelné na mobilu. Kresby kapitol 1, 3, 4, 7, 8, 10–13 jsou v obrazky_amp2.py.
"""
import html
import math
import re
import sys
from pathlib import Path

IMG = Path(__file__).resolve().parent.parent / "magistr" / "B2M37AMP" / "img"
MODRA, ORANZ, ZELENA, SEDA, BILA, RUZOVA = "#dbe8ff", "#ffe6c7", "#dff2df", "#ececec", "#fff", "#ffdcdc"
CERV, TMAVA, INK = "#b00020", "#1f5fbf", "#111"
KRESBY = {}


class Platno:
    """Jednoduché plátno: sbírá prvky SVG a uloží je do souboru."""

    def __init__(self, vyska, sirka=380):
        """Založí prázdné plátno. vyska, sirka: rozměry v px."""
        self.h, self.w, self.p = vyska, sirka, []

    def t(self, x, y, s, a="middle", b=False, c=INK, v=12.5):
        """Napíše text s na x, y (účaří). a: zarovnání, b: tučně, c: barva, v: velikost; `_{…}` je dolní index."""
        s = html.escape(s, quote=False)
        s = re.sub(r"_\{([^}]*)\}", lambda m: f'<tspan dy="3" font-size="{v - 2.5}">{m[1]}</tspan><tspan dy="-3">&#8203;</tspan>', s)
        self.p.append(f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{v}" fill="{c}"'
                      f'{" font-weight=" + chr(34) + "bold" + chr(34) if b else ""}>{s}</text>')

    def box(self, x, y, w, h, s="", f=MODRA, c=INK, b=False, v=12.5):
        """Nakreslí obdélník s textem s uprostřed (řádky dělí \\n, řádek s * na začátku je tučně). f: výplň, c: obrys."""
        self.p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{c}" stroke-width="1.2"/>')
        r = s.split("\n") if s else []
        for i, q in enumerate(r):
            self.t(x + w / 2, y + h / 2 + 4.3 + (i - (len(r) - 1) / 2) * 15, q.lstrip("*"), b=b or q.startswith("*"), v=v)

    def li(self, *b, c=INK, s=1.4, d="", f="none", konec=""):
        """Nakreslí lomenou čáru body b = (x, y), …. c: barva, s: tloušťka, d: čárkování, f: výplň, konec: atributy šipek."""
        body = " ".join(f"{round(x, 1)},{round(y, 1)}" for x, y in b)
        self.p.append(f'<polyline points="{body}" fill="{f}" stroke="{c}" stroke-width="{s}"'
                      f'{" stroke-dasharray=" + chr(34) + d + chr(34) if d else ""}{konec}/>')

    def ar(self, *b, c=INK, d="", s=1.4, obe=False):
        """Nakreslí lomenou čáru se šipkou na konci (obe=True i na začátku). Ostatní jako li."""
        for (x1, y1), (x2, y2) in ([(b[-2], b[-1])] + ([(b[1], b[0])] if obe else [])):
            u = math.atan2(y2 - y1, x2 - x1)
            hrot = [(x2 - 8 * math.cos(u + k), y2 - 8 * math.sin(u + k)) for k in (0.42, -0.42)]
            self.li(hrot[0], (x2, y2), hrot[1], (hrot[0]), c=c, s=0.5, f=c)
        self.li(*b, c=c, d=d, s=s)

    def dim(self, x1, x2, y, s, c=INK, pod=False):
        """Nakreslí vodorovnou kótu od x1 do x2 ve výšce y s popisem s nad čarou (pod=True pod ní)."""
        self.ar((x1, y), (x2, y), c=c, s=1.1, obe=True)
        self.t((x1 + x2) / 2, y + (14 if pod else -5), s, c=c, v=12)

    def dig(self, x, y, h, kroky, c=TMAVA, s=1.8):
        """Nakreslí číslicový průběh. x, y: začátek a úroveň 0; h: výška 1; kroky: (délka, úroveň 0–1), …"""
        b = []
        for dx, u in kroky:
            b += [(x, y - h * u), (x + dx, y - h * u)]
            x += dx
        self.li(*b, c=c, s=s)

    def tecka(self, x, y, r=3, c=INK):
        """Nakreslí plný kroužek (uzel). x, y: střed, r: poloměr, c: barva."""
        self.p.append(f'<circle cx="{round(x, 1)}" cy="{round(y, 1)}" r="{r}" fill="{c}"/>')

    def gnd(self, x, y):
        """Nakreslí značku země pod bodem x, y."""
        for i, w in enumerate((9, 6, 3)):
            self.li((x - w, y + 4 * i), (x + w, y + 4 * i))

    def odpor(self, x, y, d, s="", svisle=True, a="start"):
        """Nakreslí odpor délky d od bodu x, y dolů (svisle) nebo doprava. s: popis, a: zarovnání popisu."""
        if svisle:
            self.li((x, y), (x, y + 6)); self.li((x, y + d - 6), (x, y + d))
            self.box(x - 6, y + 6, 12, d - 12, f=BILA)
            self.t(x + (11 if a == "start" else -11), y + d / 2 + 4, s, a, v=12)
        else:
            self.li((x, y), (x + 6, y)); self.li((x + d - 6, y), (x + d, y))
            self.box(x + 6, y - 6, d - 12, 12, f=BILA)
            self.t(x + d / 2, y - 11, s, v=12)

    def uloz(self, jmeno):
        """Zapíše obrázek jmeno.svg do složky img. Nevrací nic."""
        (IMG / f"{jmeno}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
            f'font-family="Arial, sans-serif">\n<rect width="{self.w}" height="{self.h}" fill="#fff"/>\n'
            + "\n".join(self.p) + "\n</svg>\n", encoding="utf-8", newline="\n")


def obr(jmeno, vyska):
    """Dekorátor: zaregistruje funkci f(plátno) jako obrázek jmeno s výškou vyska (px). Vrací dekorátor."""
    def uvnitr(f):
        """Uloží kreslicí funkci f do seznamu KRESBY a vrátí ji beze změny."""
        KRESBY[jmeno] = (vyska, f)
        return f
    return uvnitr


def pila(o, x, y, w, h, n, c=TMAVA):
    """Nakreslí n period pilovitého čítače od x, y. w: perioda, h: výška, c: barva."""
    for i in range(n):
        o.li((x + i * w, y), (x + (i + 1) * w, y - h), (x + (i + 1) * w, y), c=c, s=1.8)


# ---------- kapitola 2 ----------
@obr("s02-pll", 176)
def _(o):
    """Řetězec děliček a násobičky PLL s frekvencemi pro HSE 8 MHz."""
    for x, s, f in ((6, "*HSE\n8 MHz", SEDA), (102, "*: M = 8\n1 MHz", MODRA), (198, "*× N = 336\n336 MHz", ORANZ), (294, "*: P = 2\n168 MHz", MODRA)):
        o.box(x, 24, 80, 44, s, f)
    for x in (86, 182, 278):
        o.ar((x, 46), (x + 16, 46))
    o.t(334, 16, "SYSCLK", b=True)
    o.ar((238, 68), (238, 132), (294, 132)); o.box(294, 110, 80, 44, "*: Q = 7\n48 MHz", ZELENA); o.t(334, 170, "USB", b=True)
    o.t(142, 86, "vstup PLL", v=12); o.t(142, 101, "1 až 2 MHz", v=12)
    o.t(230, 104, "VCO", "end", v=12); o.t(230, 119, "192 až 432 MHz", "end", v=12)


@obr("s02-gpio", 250)
def _(o):
    """Bloky GPIO pinu a registry, které je nastavují."""
    o.box(6, 14, 92, 36, "*ODR, BSRR\ndata", SEDA); o.box(6, 68, 92, 36, "*TIM, UART…\nčíslo AF: AFR", ORANZ)
    o.box(128, 26, 66, 66, "výběr\n*MODER")
    o.ar((98, 32), (128, 42)); o.ar((98, 86), (128, 76))
    o.box(222, 28, 96, 62, "výstupní budič\n*OTYPER\n*OSPEEDR"); o.ar((194, 59), (222, 59)); o.ar((318, 59), (344, 59))
    o.box(222, 108, 96, 36, "*PUPDR\npull-up / down"); o.li((318, 126), (354, 126))
    o.li((354, 69), (354, 226)); o.p.append(f'<circle cx="354" cy="59" r="10" fill="{ZELENA}" stroke="{INK}" stroke-width="1.4"/>'); o.t(354, 40, "pin", b=True)
    o.box(222, 160, 96, 34, "Schmittův\nobvod"); o.ar((354, 177), (318, 177)); o.ar((222, 177), (98, 177)); o.box(6, 160, 92, 34, "*IDR\nčtení", SEDA)
    o.ar((354, 226), (98, 226)); o.box(6, 209, 92, 34, "ADC / DAC", SEDA); o.t(226, 220, "analogový režim", v=12)


@obr("s02-push-pull", 236)
def _(o):
    """Push-pull budič proti open-drain se společným pull-upem a dvěma zařízeními."""
    o.t(76, 16, "Push-pull", b=True); o.t(280, 16, "Open-drain (I²C)", b=True)
    o.t(60, 36, "VDD", v=12); o.li((60, 40), (60, 52)); o.box(34, 52, 52, 34, "spínač\nP"); o.li((60, 86), (60, 122))
    o.box(34, 122, 52, 34, "spínač\nN"); o.li((60, 156), (60, 172)); o.gnd(60, 172); o.tecka(60, 104); o.ar((60, 104), (138, 104)); o.t(112, 98, "výstup", v=12)
    o.li((164, 26), (164, 226), c="#999", d="4 4", s=1)
    o.t(212, 36, "VDD", v=12); o.odpor(212, 40, 48, "pull-up"); o.li((186, 88), (372, 88)); o.tecka(212, 88); o.t(340, 82, "SDA", v=12)
    for x, s in ((244, "A"), (330, "B")):
        o.tecka(x, 88); o.li((x, 88), (x, 112)); o.box(x - 36, 112, 72, 44, f"zařízení {s}\nspínač N", ORANZ); o.li((x, 156), (x, 172)); o.gnd(x, 172)
    o.t(76, 202, "budí 1 i 0", v=12); o.t(272, 202, "zařízení budí jen 0,", v=12); o.t(272, 218, "jedničku dělá pull-up", v=12)


def prepis(o, leva, prava, radky, zaver):
    """Nakreslí souběh čti–uprav–zapiš. leva, prava: názvy sloupců; radky: (sloupec 0/1, text, hodnota v paměti, chyba); zaver: text dole."""
    o.t(70, 16, leva, b=True); o.t(204, 16, prava, b=True); o.t(328, 16, "v paměti", b=True)
    for i, (k, s, h, z) in enumerate(radky):
        y = 26 + i * 46
        o.box((8, 142)[k], y, 124, 36, s, (MODRA, ORANZ)[k], v=12); o.box(284, y, 88, 36, h, RUZOVA if z else SEDA, CERV if z else INK, b=True)
        if i:
            o.ar((328, y - 10), (328, y), s=1)
    y = 26 + len(radky) * 46
    for i, s in enumerate(zaver.split("\n")):
        o.t(190, y + 10 + 16 * i, s, c=CERV if not i else INK, b=not i)


@obr("s02-odr-soubeh", 262)
def _(o):
    """Ztráta změny z ISR při ODR |= … v hlavní smyčce."""
    prepis(o, "hlavní smyčka", "přerušení (ISR)", ((0, "LDR: přečte ODR\nbity 5 a 0 jsou 0", "0 … 0", 0), (1, "nastaví bit 0", "0 … 1", 0),
           (0, "ORR: ve staré kopii\nnastaví bit 5", "0 … 1", 0), (0, "STR: zapíše\nstarou kopii", "1 … 0", 1)),
           "změna bitu 0 z přerušení se ztratila\nBSRR: jediný zápis bez čtení, není co přerušit")


@obr("s09-count-soubeh", 246)
def _(o):
    """Ztracené zvýšení při count++ ve dvou úlohách."""
    prepis(o, "úloha A", "úloha B", ((0, "LDR: přečte 5", "5", 0), (1, "celé count++\n5 → 6", "6", 0), (0, "ADD: 5 + 1 = 6\n(stará kopie)", "6", 0),
           (0, "STR: zapíše 6", "6", 1)), "mělo vyjít 7, jedno zvýšení se ztratilo")


@obr("s02-ramec-vyjimky", 300)
def _(o):
    """Rámec výjimky na zásobníku: část uložená hardwarem a část uložená softwarem."""
    for i, s in enumerate(("xPSR", "PC (kam se vrátit)", "LR", "R12", "R3", "R2", "R1", "R0")):
        o.box(30, 24 + i * 24, 150, 24, s, MODRA, v=12)
    o.box(30, 216, 150, 46, "R4 až R11", ORANZ, b=True)
    o.t(105, 16, "vyšší adresy", v=12); o.t(105, 278, "nižší adresy", v=12)
    o.li((190, 26), (196, 26), (196, 214), (190, 214)); o.t(204, 104, "uloží sám hardware", "start", b=True)
    for i, s in enumerate(("při každém přerušení", "(registry, které smí", "C funkce přepsat)")):
        o.t(204, 122 + 16 * i, s, "start", v=12)
    o.li((190, 218), (196, 218), (196, 260), (190, 260)); o.t(204, 228, "uloží software", "start", b=True)
    o.t(204, 244, "ISR: překladač, jen použité", "start", v=12); o.t(204, 260, "přepnutí úlohy: PendSV", "start", v=12)
    o.ar((12, 30), (12, 258)); o.t(190, 295, "zásobník roste dolů", v=12)


@obr("s02-nvic", 296)
def _(o):
    """Preempce, tail-chaining a late-arrival na časové ose."""
    o.t(8, 16, "Preempce", "start", b=True)
    o.box(8, 72, 60, 24, "main", SEDA); o.box(68, 48, 70, 24, "ISR nízká", MODRA, v=12); o.box(138, 24, 96, 24, "ISR vysoká", ORANZ, v=12); o.box(234, 48, 60, 24, "ISR nízká", MODRA, v=12); o.box(294, 72, 78, 24, "main", SEDA)
    o.t(8, 122, "Tail-chaining", "start", b=True)
    for x, w, s, f in ((8, 50, "uložení\n12", SEDA), (58, 90, "ISR 1", MODRA), (148, 40, "6", RUZOVA), (188, 90, "ISR 2", ORANZ), (278, 94, "obnovení", SEDA)):
        o.box(x, 130, w, 34, s, f, v=12)
    o.t(168, 180, "místo 12 + 12 taktů", v=12)
    o.t(8, 208, "Late-arrival", "start", b=True)
    for x, w, s, f in ((8, 90, "uložení", SEDA), (98, 100, "ISR vysoká", ORANZ), (198, 28, "6", RUZOVA), (226, 80, "ISR nízká", MODRA), (306, 66, "obnovení", SEDA)):
        o.box(x, 216, w, 30, s, f, v=12)
    o.ar((20, 262), (20, 247), c=TMAVA); o.ar((66, 262), (66, 247), c=CERV)
    o.t(8, 276, "žádost nízké", "start", c=TMAVA, v=12); o.t(66, 292, "vysoká přijde během ukládání, jde první", "start", c=CERV, v=12)


@obr("s02-exti", 196)
def _(o):
    """Cesta události z pinu přes EXTI do NVIC a smazání příznaku."""
    o.box(8, 14, 104, 44, "*pin\nzměna úrovně", SEDA); o.box(138, 14, 104, 44, "*EXTICR\nvýběr portu"); o.box(268, 14, 104, 44, "*RTSR / FTSR\ndetekce hrany")
    o.ar((112, 36), (138, 36)); o.ar((242, 36), (268, 36)); o.ar((320, 58), (320, 92))
    o.box(268, 92, 104, 44, "*PR\npříznak = 1", ORANZ); o.box(138, 92, 104, 44, "*IMR\nmaska"); o.box(8, 92, 104, 44, "*NVIC → ISR\npriorita", SEDA)
    o.ar((268, 114), (242, 114)); o.ar((138, 114), (112, 114))
    o.ar((60, 136), (60, 164), (320, 164), (320, 136), c=CERV); o.t(190, 182, "ISR smaže příznak zápisem 1", c=CERV)


@obr("s02-citac", 190)
def _(o):
    """Čítač čítá od 0 do ARR; perioda přetečení."""
    pila(o, 60, 140, 95, 100, 3); o.li((60, 26), (60, 140), (372, 140)); o.li((56, 40), (365, 40), c="#999", d="4 4", s=1)
    o.t(54, 44, "ARR", "end"); o.t(54, 144, "0", "end"); o.t(30, 92, "CNT", b=True)
    for x in (155, 250, 345):
        o.ar((x, 14), (x, 36), c=CERV)
    o.t(250, 11, "update (přetečení)", c=CERV, v=12)
    o.dim(155, 250, 160, "T_{upd} = (ARR + 1) kroků", pod=True); o.t(68, 160, "krok 1 / f_{CNT}", "start", v=12)


@obr("s02-pwm", 214)
def _(o):
    """Porovnání čítače s CCR a výstup PWM (mód 1)."""
    pila(o, 60, 120, 100, 90, 3); o.li((60, 20), (60, 120), (372, 120))
    o.li((56, 30), (366, 30), c="#999", d="4 4", s=1); o.li((56, 84), (366, 84), c=CERV, d="5 3")
    o.t(54, 34, "ARR", "end"); o.t(54, 88, "CCR", "end", c=CERV); o.t(54, 124, "0", "end")
    o.dig(60, 180, 34, ((40, 1), (60, 0)) * 3)
    for i in range(3):
        o.li((100 + 100 * i, 84), (100 + 100 * i, 180), c="#999", d="3 3", s=1)
    o.t(54, 168, "PWM", "end", b=True); o.dim(60, 100, 196, "CCR", pod=True); o.dim(160, 260, 196, "ARR + 1", pod=True); o.t(272, 211, "D = CCR / (ARR + 1)", "start", v=11)


@obr("s02-pwm-stred", 220)
def _(o):
    """Hranově a středově zarovnaná PWM pro dva kanály."""
    o.t(95, 16, "hranově", b=True); o.t(288, 16, "středově", b=True)
    pila(o, 30, 94, 70, 62, 2); o.li((30, 26), (30, 94), (180, 94))
    o.li((214, 26), (214, 94), (374, 94)); o.li((214, 94), (290, 32), (366, 94), c=TMAVA, s=1.8)
    for y, k, c in ((140, 0.3, TMAVA), (190, 0.6, CERV)):
        o.li((30, 94 - 62 * k), (170, 94 - 62 * k), c=c, d="4 3", s=1); o.li((214, 94 - 62 * k), (366, 94 - 62 * k), c=c, d="4 3", s=1)
        o.dig(30, y, 28, ((70 * k, 1), (70 * (1 - k), 0)) * 2, c=c); o.dig(214, y, 28, ((76 * k, 1), (152 - 152 * k, 0), (76 * k, 1)), c=c)
    o.t(24, 130, "K1", "end", c=TMAVA, v=12); o.t(24, 180, "K2", "end", c=CERV, v=12)
    o.t(100, 212, "zapnou se současně", v=12); o.t(290, 212, "spínají v různý čas, souměrně", v=11.5)
    o.li((30, 100), (30, 196), c="#999", d="3 3", s=1); o.li((290, 32), (290, 196), c="#999", d="3 3", s=1)


@obr("s02-dead-time", 188)
def _(o):
    """Mrtvý čas mezi sepnutím horního a dolního tranzistoru."""
    for y, k, s in ((60, ((20, 0), (90, 1), (110, 0), (70, 1)), "horní"), (120, ((0, 0), (0, 0), (128, 0), (74, 1), (88, 0)), "dolní")):
        o.t(72, y - 14, s, "end", b=True); o.dig(80, y, 34, k)
    for x, w in ((190, 18), (282, 18)):
        o.box(x, 16, w, 112, f="none", c=CERV); o.p[-1] = o.p[-1].replace('fill="none"', f'fill="{CERV}" fill-opacity="0.15"')
        o.ar((x + w / 2, 150), (x + w / 2, 130), c=CERV)
    o.t(245, 164, "mrtvý čas: oba tranzistory vypnuté", c=CERV); o.t(245, 181, "bez něj by oba krátce vedly a zkratovaly napájení", v=11.5, a="middle")


@obr("s02-capture", 210)
def _(o):
    """Input capture: na hraně se čítač uloží do CCR."""
    o.t(60, 34, "vstup", "end", b=True); o.dig(70, 46, 28, ((30, 0), (60, 1), (80, 0), (60, 1), (50, 0)))
    o.t(60, 104, "CNT", "end", b=True); o.li((70, 60), (70, 160), (372, 160)); o.li((70, 154), (350, 70), c=TMAVA, s=1.8)
    for x, s in ((100, "CCR_{1}"), (240, "CCR_{2}")):
        y = 154 - (x - 70) * 0.3
        o.li((x, 18), (x, 160), c=CERV, d="4 3", s=1.1); o.tecka(x, y, 4, CERV); o.t(x + 8, y + 15, s, "start", c=CERV)
    o.dim(100, 240, 178, "perioda T"); o.t(190, 203, "T = (CCR_{2} − CCR_{1}) / f_{CNT}", b=True)


@obr("s02-trgo", 176)
def _(o):
    """Signál TRGO spouští další periferie bez procesoru."""
    o.box(10, 58, 110, 52, "*master časovač\nupdate / compare", ORANZ)
    for y, s in ((12, "*slave časovač\nstart, reset, takt"), (62, "*ADC\nzačátek převodu"), (112, "*DAC\nnový vzorek")):
        o.box(240, y, 130, 44, s); o.li((180, 84), (180, y + 22)); o.ar((180, y + 22), (240, y + 22))
    o.li((120, 84), (180, 84)); o.tecka(180, 84); o.t(150, 78, "TRGO", b=True); o.t(120, 168, "procesor se neúčastní", v=12)


@obr("s02-enkoder", 206)
def _(o):
    """Kvadraturní signály A a B a směr čítání."""
    o.t(200, 14, "vpřed: A předbíhá B", c=TMAVA, v=12)
    o.dig(44, 54, 26, ((20, 0), (40, 1), (40, 0), (40, 1), (40, 0), (40, 1), (40, 0), (60, 0)))
    o.dig(44, 98, 26, ((40, 0), (40, 1), (40, 0), (40, 1), (40, 0), (40, 1), (80, 0)))
    o.t(34, 46, "A", "end", b=True); o.t(34, 90, "B", "end", b=True); o.t(34, 140, "CNT", "end", b=True)
    for i in range(12):
        x = 64 + 20 * i
        o.li((x, 24), (x, 126), c="#bbb", d="2 3", s=0.8); o.t(x + 10, 140, str(i + 1), v=11)
    o.dim(64, 84, 158, "¼ periody = 90°", pod=True); o.t(210, 172, "každá hrana A i B = 1 krok (×4)", "start", v=11)
    o.t(190, 200, "opačné pořadí hran: čítá dolů", c=CERV, v=12)


# ---------- kapitola 5 ----------
@obr("s05-pingpong", 232)
def _(o):
    """Cirkulární buffer s přerušením v polovině a na konci."""
    o.box(20, 24, 170, 34, "polovina A"); o.box(190, 24, 170, 34, "polovina B", ORANZ); o.t(190, 16, "buffer v RAM", b=True)
    o.ar((350, 58), (350, 76), (30, 76), (30, 59)); o.t(190, 91, "po konci se adresa i NDTR samy vrátí na začátek", v=12)
    o.t(8, 124, "DMA", "start", b=True); o.t(8, 164, "CPU", "start", b=True)
    for i, (d, c) in enumerate((("plní A", "čte B"), ("plní B", "čte A"), ("plní A", "čte B"))):
        x, f = 54 + i * 106, (MODRA, ORANZ)
        o.box(x, 106, 106, 28, d, f[i % 2]); o.box(x, 146, 66, 28, c, f[1 - i % 2], v=12)
        o.li((x + 106, 102), (x + 106, 188), c=CERV, d="5 3"); o.t(x + 100, 202, ("HT", "TC", "HT")[i], b=True, c=CERV)
    o.t(190, 224, "CPU musí polovinu stihnout dřív, než se tam DMA vrátí", v=12)


@obr("s05-r2r", 232)
def _(o):
    """Čtyřbitový převodník R-2R."""
    o.li((36, 60), (36, 66)); o.odpor(36, 66, 52, "2R"); o.li((36, 118), (36, 124)); o.gnd(36, 124)
    o.li((36, 60), (76, 60)); xs = (76, 156, 236, 316)
    for i, x in enumerate(xs):
        o.tecka(x, 60); o.odpor(x, 60, 58, "2R"); o.box(x - 26, 118, 52, 34, f"bit {i}\n0 / 1", ORANZ, v=12); o.li((x, 152), (x, 166))
        if i < 3:
            o.odpor(x, 60, 80, "R", svisle=False)
    o.ar((316, 60), (366, 60)); o.t(346, 50, "U_{výst}", b=True); o.li((76, 166), (316, 166)); o.t(196, 182, "každý bit přepíná 2R na U_{ref}, nebo na zem", v=12)
    o.t(76, 34, "LSB", v=12); o.t(316, 34, "MSB", v=12); o.t(190, 206, "stačí dvě hodnoty odporů: R a 2R", b=True)
    o.t(190, 224, "každý další bit má dvojnásobnou váhu", v=12)


@obr("s05-glitch", 214)
def _(o):
    """Krátká špička při přechodu 0111 na 1000."""
    o.t(190, 16, "kód 0111 → 1000: MSB sepne o chvíli dřív", b=True)
    o.li((50, 26), (50, 150), (372, 150)); o.t(44, 40, "U", "end", b=True)
    o.li((50, 104), (180, 104), (184, 34), (200, 34), (206, 96), (372, 96), c=TMAVA, s=2)
    o.t(110, 98, "0111 (7)", v=12); o.t(300, 90, "1000 (8)", v=12); o.t(212, 42, "glitch: chvíli platí 1111 (15)", "start", c=CERV, v=12)
    o.ar((206, 46), (200, 56), c=CERV); o.t(360, 166, "čas", v=12)
    o.t(8, 190, "Teploměrový kód:", "start", b=True)
    for i in range(8):
        o.box(136 + i * 22, 176, 18, 20, "1", ZELENA if i < 7 else ORANZ, v=11)
    o.t(320, 190, "8. přidán", "start", v=11); o.t(190, 211, "prvky se jen přidávají, výstup nemůže klesnout", v=12)


@obr("s05-rekonstrukce", 206)
def _(o):
    """Schody z DAC a vyhlazený průběh po filtru; symetrie s ADC."""
    f = lambda x: 62 - 36 * math.sin((x - 30) / 340 * 4 * math.pi)
    o.li((30, 14), (30, 110), (372, 110)); b = []
    for i in range(20):
        b += [(30 + 17 * i, f(30 + 17 * i)), (47 + 17 * i, f(30 + 17 * i))]
    o.li(*b, c="#888", s=1.4); o.li(*[(x + 8, f(x)) for x in range(30, 363, 3)], c=TMAVA, s=2.2)
    o.t(150, 28, "schody z DAC", "start", c="#555", v=12); o.t(212, 100, "za filtrem", "start", c=TMAVA, v=12)
    for y, r in ((122, (("DAC", ORANZ), ("dolní propust", MODRA), ("hladký signál", BILA))), (164, (("vstupní signál", BILA), ("dolní propust", MODRA), ("ADC", ORANZ)))):
        for i, (s, c) in enumerate(r):
            o.box(8 + 128 * i, y, 108, 28, s, c, v=12)
            if i:
                o.ar((128 * i - 12, y + 14), (8 + 128 * i, y + 14))
    o.t(190, 203, "filtr je vždy na analogové straně", v=12)


@obr("s05-dac-retez", 176)
def _(o):
    """Generování průběhu tabulka–DMA–DAC taktované časovačem."""
    for x, s, c in ((8, "*tabulka\nN_{tab} vzorků", SEDA), (104, "*DMA\ncirkulárně", MODRA), (200, "*DAC\n12 bitů", ORANZ), (296, "*filtr\nvýstup", BILA)):
        o.box(x, 14, 76, 48, s, c, v=12)
    for x in (84, 180, 276):
        o.ar((x, 38), (x + 20, 38))
    o.box(182, 98, 112, 40, "*časovač\nperioda = 1 / f_{s}", ZELENA, v=12); o.ar((238, 98), (238, 63)); o.t(246, 84, "TRGO", "start", v=12)
    o.ar((200, 54), (190, 78), (142, 78), (142, 63), d="4 3"); o.t(120, 93, "žádost o další vzorek", v=11.5)
    o.t(190, 164, "f_{výst} = f_{s} / N_{tab}: měním jen časovač", b=True)


@obr("s05-sar", 236)
def _(o):
    """Půlení intervalu u čtyřbitového SAR převodníku."""
    o.li((56, 16), (56, 176), (350, 176)); o.t(50, 26, "U_{ref}", "end", v=12); o.t(50, 180, "0", "end", v=12); y = lambda u: 176 - 152 * u
    o.li((56, y(0.65)), (350, y(0.65)), c=CERV, d="6 3"); o.t(352, y(0.65) + 4, "U_{vst}", "start", c=CERV, v=12)
    for i, (u, b) in enumerate(((0.5, 1), (0.75, 0), (0.625, 1), (0.6875, 0))):
        x = 62 + i * 72
        o.li((x, y(u)), (x + 66, y(u)), c=TMAVA, s=2.6); o.t(x + 33, y(u) + (16 if b else -6), ("menší" if b else "větší"), v=11.5)
        o.t(x + 33, 194, ("bit 3 (MSB)", "bit 2", "bit 1", "bit 0")[i], v=11.5); o.t(x + 33, 212, f"= {b}", b=True)
        if i:
            o.li((x - 6, y((0.5, 0.75, 0.625)[i - 1])), (x, y(u)), c=TMAVA, d="2 2", s=1)
    o.t(204, 230, "4 bity = 4 porovnání, výsledek 1010", v=12)


@obr("s05-aliasing", 206)
def _(o):
    """Signál 900 Hz vzorkovaný 1 kHz má stejné vzorky jako 100 Hz."""
    x = lambda t: 20 + 34 * t
    o.li((20, 80), (372, 80), s=1)
    o.li(*[(x(t / 40), 80 + 50 * math.sin(2 * math.pi * 0.9 * t / 40)) for t in range(401)], c="#888", s=1.2)
    o.li(*[(x(t / 10), 80 - 50 * math.sin(2 * math.pi * 0.1 * t / 10)) for t in range(101)], c=TMAVA, s=2.2)
    for t in range(11):
        o.tecka(x(t), 80 - 50 * math.sin(2 * math.pi * 0.1 * t), 4, CERV)
    for yy, c, s in ((152, "#888", "skutečný signál 900 Hz"), (170, TMAVA, "co z něj vidí ADC: 100 Hz")):
        o.li((40, yy - 4), (70, yy - 4), c=c, s=2.2); o.t(78, yy, s, "start", v=12)
    o.tecka(55, 184, 4, CERV); o.t(78, 188, "vzorky po 1 ms (f_{s} = 1 kHz)", "start", v=12); o.t(378, 188, "|900 − 1000| = 100", "end", b=True, v=12)


@obr("s05-adc-vstup", 224)
def _(o):
    """Náhradní obvod vstupu ADC a nabíjení vzorkovacího kondenzátoru."""
    o.box(8, 34, 52, 36, "zdroj\nU", SEDA, v=12); o.li((60, 52), (72, 52)); o.odpor(72, 52, 74, "R_{src}", svisle=False); o.li((146, 52), (166, 52))
    o.li((166, 52), (190, 38), s=2); o.li((192, 52), (204, 52)); o.t(180, 30, "SMPR", v=12); o.odpor(204, 52, 70, "R_{ADC}", svisle=False); o.li((274, 52), (310, 52), (310, 66))
    o.li((294, 66), (326, 66), s=2.4); o.li((294, 73), (326, 73), s=2.4); o.li((310, 73), (310, 88)); o.gnd(310, 88); o.t(334, 74, "C_{ADC}", "start")
    o.box(156, 14, 218, 94, f="none", c="#999"); o.t(166, 102, "uvnitř ADC", "start", v=11.5)
    o.li((40, 118), (40, 200), (372, 200)); o.li((40, 126), (366, 126), c="#999", d="4 3", s=1); o.t(34, 130, "U", "end", v=12)
    for tau, c in ((26, TMAVA), (90, CERV)):
        o.li(*[(40 + t, 200 - 74 * (1 - math.exp(-t / tau))) for t in range(0, 327, 4)], c=c, s=2)
    o.li((170, 120), (170, 204), d="4 3", s=1); o.t(170, 217, "konec vzorkování", v=12); o.t(84, 122, "malý R_{src}", c=TMAVA, v=11.5); o.t(200, 172, "velký R_{src}: chyba", "start", c=CERV, v=12)


@obr("s05-adc-retez", 170)
def _(o):
    """Řetězec časovač–ADC–DMA–buffer a role producenta a konzumenta."""
    for x, s, c in ((6, "*časovač\nurčí f_{s}", ZELENA), (102, "*ADC\npřevod", MODRA), (198, "*DMA\npřenos", MODRA), (294, "*buffer\nv RAM", SEDA)):
        o.box(x, 28, 80, 46, s, c)
    for x, s in ((86, ""), (182, ""), (278, "")):
        o.ar((x, 51), (x + 16, 51))
    o.t(94, 20, "TRGO", v=12); o.t(190, 20, "DR, EOC", v=12)
    o.li((104, 82), (104, 88), (276, 88), (276, 82)); o.t(190, 104, "producent", b=True)
    o.ar((334, 74), (334, 116)); o.t(326, 104, "HT / TC", "end", v=12); o.box(268, 116, 106, 40, "*CPU\nkonzument", ORANZ)
    o.t(8, 132, "Vzorky jdou do bufferu", "start", v=12); o.t(8, 148, "bez účasti procesoru.", "start", v=12)


@obr("s05-cache", 210)
def _(o):
    """DMA zapisuje do SRAM mimo D-cache, procesor čte starou kopii."""
    o.box(20, 20, 100, 40, "*CPU (M7)", SEDA); o.box(20, 90, 100, 44, "*D-cache\nstará data", RUZOVA, CERV); o.box(140, 150, 110, 44, "*SRAM\nnová data", ZELENA); o.box(270, 20, 100, 40, "*DMA\npříjem", MODRA)
    o.ar((70, 90), (70, 60), c=CERV); o.t(78, 80, "CPU čte jen odtud", "start", c=CERV, v=12)
    o.ar((320, 60), (320, 172), (250, 172)); o.t(312, 112, "zápis mimo cache", "end", v=12); o.li((70, 134), (70, 172), (140, 172), d="5 4"); o.t(8, 190, "nenačte se znovu", "start", v=12)
    o.t(190, 208, "náprava: před čtením invalidate", b=True, v=12)


# ---------- kapitola 6 ----------
@obr("s06-diferencial", 208)
def _(o):
    """Rušení na obou vodičích se v rozdílu odečte."""
    k = (0, 1, 1, 0, 1, 0, 0, 1); r = lambda x: 13 * math.exp(-((x - 200) / 9) ** 2) + 9 * math.exp(-((x - 292) / 7) ** 2)
    def prubeh(y, a, c, rus):
        """Nakreslí bitový průběh kolem y s rozkmitem a (záporný = opačný), barvou c, s rušením (rus=1)."""
        o.li(*[(x, y - a * (2 * k[min(7, (x - 70) // 37)] - 1) - rus * r(x)) for x in range(70, 366)], c=c, s=1.8)
    prubeh(46, 12, TMAVA, 1); prubeh(100, -12, CERV, 1); prubeh(164, 22, INK, 0)
    o.t(60, 50, "vodič A", "end", c=TMAVA); o.t(60, 104, "vodič B", "end", c=CERV); o.t(60, 168, "A − B", "end", b=True)
    o.t(190, 14, "stejné rušení na obou vodičích", v=12); o.li((200, 18), (200, 134), c="#999", d="3 3", s=1); o.li((292, 18), (292, 134), c="#999", d="3 3", s=1)
    o.t(218, 204, "v rozdílu se rušení odečte", v=12)


@obr("s06-spi", 220)
def _(o):
    """SPI: společné SCK, MOSI, MISO a samostatný CS pro každé zařízení."""
    o.box(8, 20, 84, 186, "*master", ORANZ)
    for i in range(3):
        o.box(276, 20 + i * 66, 96, 54, f"*slave {i + 1}\nCS aktivní v 0")
        o.ar((92, 66 + i * 66 - 4), (276, 66 + i * 66 - 4), c=CERV); o.t(120, 58 + i * 66, f"CS{i + 1}", c=CERV)
    for j, (s, x) in enumerate((("SCK", 172), ("MOSI", 204), ("MISO", 236))):
        o.li((92, 28 + j * 9), (x, 28 + j * 9), s=1.1); o.li((x, 28 + j * 9), (x, 160 + j * 9), s=1.1)
        for i in range(3):
            o.li((x, 28 + j * 9 + 66 * i), (276, 28 + j * 9 + 66 * i), s=1.1); o.tecka(x, 28 + j * 9 + 66 * i, 2.2)
    o.t(150, 16, "SCK, MOSI, MISO společné", v=12); o.t(190, 217, "každé další zařízení = další vodič CS", v=12)


@obr("s06-i2c-ack", 212)
def _(o):
    """Devátý takt I2C s ACK a podržení SCL pomalým zařízením."""
    o.t(38, 44, "SCL", "end", b=True); o.t(38, 98, "SDA", "end", b=True)
    o.dig(44, 50, 26, ((10, 0), (14, 1), (14, 0), (14, 1), (14, 0), (14, 1), (18, 0), (16, 1), (18, 0), (86, 0), (16, 1), (14, 0), (16, 1), (14, 0)))
    for i, s in enumerate(("6", "7", "8")):
        o.t(61 + i * 28, 16, s, v=12)
    o.t(150, 16, "9", b=True, v=12); o.t(284, 16, "1", v=12)
    o.box(48, 74, 82, 28, "data od vysílače", MODRA, v=11); o.box(130, 74, 40, 28, "ACK", ZELENA, b=True, v=12); o.box(272, 74, 82, 28, "další bajt", MODRA, v=12)
    o.li((170, 102), (272, 102), c=TMAVA, s=1.8)
    o.t(150, 122, "přijímač stáhne SDA do 0", v=12); o.t(150, 138, "NACK: SDA zůstane v 1", c=CERV, v=12)
    o.box(182, 46, 82, 10, "", ORANZ); o.ar((223, 168), (223, 58), c=CERV, d="4 3"); o.t(223, 184, "clock stretching: pomalý slave drží SCL v 0,", v=12); o.t(223, 200, "master čeká", v=12)


@obr("s06-1wire", 264)
def _(o):
    """1-Wire: napájení z linky a kódování bitů délkou pulsu."""
    o.t(36, 16, "VDD", v=12); o.odpor(36, 20, 40, "pull-up"); o.tecka(36, 60); o.li((20, 60), (250, 60)); o.t(156, 53, "jeden vodič + zem", v=12)
    o.box(214, 14, 158, 112, f="none", c="#999"); o.t(293, 28, "zařízení", b=True)
    o.li((250, 60), (262, 60)); o.li((262, 52), (262, 68), (276, 60), (262, 52), f=INK); o.li((276, 52), (276, 68), s=2); o.li((276, 60), (312, 60), (312, 78)); o.t(270, 46, "dioda", v=11.5)
    o.li((298, 78), (326, 78), s=2.4); o.li((298, 85), (326, 85), s=2.4); o.li((312, 85), (312, 102)); o.gnd(312, 102); o.t(332, 86, "zásoba", "start", v=11.5); o.ar((312, 60), (352, 60)); o.t(344, 52, "čip", v=11.5)
    o.t(8, 160, "bit 1", "start", b=True); o.dig(60, 172, 26, ((14, 1), (14, 0), (136, 1))); o.t(230, 164, "krátký puls do 0, asi 6 µs", "start", v=11.5)
    o.t(8, 208, "bit 0", "start", b=True); o.dig(60, 220, 26, ((14, 1), (112, 0), (38, 1))); o.t(230, 212, "dlouhý puls, asi 60 µs", "start", v=11.5)
    o.t(190, 242, "v klidu je linka v 1 a nabíjí zásobní kondenzátor,", v=12); o.t(190, 258, "z něj čip běží během pulsů", v=12)


@obr("s06-uart", 172)
def _(o):
    """Rámec UART 8N1 se vzorkováním uprostřed bitů."""
    b = (1, 0, 1, 0, 0, 1, 1, 0)  # LSB první
    o.dig(8, 74, 32, ((26, 1), (32, 0)) + tuple((32, u) for u in b) + ((32, 1), (24, 1)))
    o.t(50, 92, "start", v=11.5)
    for i, u in enumerate(b):
        x = 66 + 32 * i
        o.t(x + 16, 92, f"D{i}", v=11.5); o.t(x + 16, 30, str(u), b=True); o.li((x, 38), (x, 80), c="#bbb", d="2 3", s=0.8)
    o.li((322, 38), (322, 80), c="#bbb", d="2 3", s=0.8); o.t(338, 92, "stop", v=11.5); o.t(20, 30, "klid", v=11.5)
    for i in range(10):
        o.ar((50 + 32 * i, 118), (50 + 32 * i, 98), c=CERV, s=1.1)
    o.t(190, 134, "přijímač vzorkuje uprostřed bitu podle vlastních hodin", c=CERV, v=12)
    o.t(190, 152, "synchronizuje se jen na start bit, proto stejný baud", v=12); o.t(190, 168, "příklad: 0x65, nejdřív LSB", v=12)


@obr("s06-zakonceni", 200)
def _(o):
    """Lineární sběrnice zakončená na obou koncích a krátké odbočky."""
    for y in (40, 62):
        o.li((40, y), (340, y), s=2)
    for x, a in ((40, "end"), (340, "start")):
        o.box(x - 6, 43, 12, 16, f=ORANZ)
    o.t(28, 36, "Z_{0}", "middle", b=True); o.t(352, 36, "Z_{0}", b=True); o.t(190, 24, "vedení s impedancí Z_{0} (asi 120 Ω)", v=12)
    for i, x in enumerate((90, 190, 290)):
        o.li((x - 5, 40), (x - 5, 92)); o.li((x + 5, 62), (x + 5, 92)); o.tecka(x - 5, 40); o.tecka(x + 5, 62); o.box(x - 32, 92, 64, 28, f"uzel {i + 1}")
    o.t(240, 82, "krátká odbočka", v=11.5)
    o.t(8, 146, "Se zakončením:", "start", b=True); o.ar((120, 142), (300, 142), c=TMAVA); o.t(306, 146, "pohltí se", "start", v=12)
    o.t(8, 180, "Bez něj:", "start", b=True); o.ar((120, 170), (300, 170), c=TMAVA); o.ar((300, 184), (120, 184), c=CERV, d="5 3"); o.t(306, 181, "odrazí se", "start", c=CERV, v=12)


@obr("s06-level-shift", 226)
def _(o):
    """Převodník úrovní s jedním N-MOSFETem a rozdíl proti galvanické izolaci."""
    o.t(80, 16, "3,3 V", b=True); o.t(300, 16, "5 V", b=True); o.li((80, 20), (80, 28)); o.li((300, 20), (300, 28)); o.odpor(80, 28, 56, "pull-up", a="end"); o.odpor(300, 28, 56, "pull-up")
    o.li((8, 84), (160, 84)); o.li((220, 84), (372, 84)); o.tecka(80, 84); o.tecka(300, 84); o.t(26, 100, "SDA 3,3 V", "start", v=12); o.t(354, 100, "SDA 5 V", "end", v=12)
    o.box(160, 66, 60, 36, "N-MOS", ORANZ, b=True, v=12); o.li((80, 24), (190, 24), (190, 66)); o.t(196, 48, "G", "start", v=12); o.t(152, 78, "S", v=12); o.t(228, 78, "D", v=12)
    o.t(190, 122, "stačí při společné zemi", v=12); o.li((8, 134), (372, 134), c="#999", d="4 4", s=1)
    o.t(190, 152, "Galvanická izolace", b=True); o.box(20, 164, 110, 36, "strana 1\nzem 1"); o.box(250, 164, 110, 36, "strana 2\nzem 2", ORANZ)
    o.box(160, 160, 60, 44, "bariéra", SEDA, v=12); o.ar((130, 182), (160, 182)); o.ar((220, 182), (250, 182)); o.t(190, 221, "nutná, když se potenciály zemí liší", v=12)


@obr("s06-can-arbitraz", 208)
def _(o):
    """Arbitráž dvou uzlů CAN; nižší ID vyhrává."""
    a, b = (0, 1, 0, 0, 1, 0), (0, 1, 0, 1, 1, 1)
    for y, k, s, c in ((50, a, "uzel A", TMAVA), (106, b, "uzel B", CERV), (162, a, "sběrnice", INK)):
        o.t(68, y - 9, s, "end", b=True, c=c)
        o.dig(76, y, 26, tuple((40, u) for u in (k[:4] if c == CERV else k)), c=c)
    o.li((236, 80), (316, 80), c=CERV, d="4 4"); o.t(276, 98, "jen poslouchá", c=CERV, v=11.5)
    for i in range(7):
        o.li((76 + 40 * i, 18), (76 + 40 * i, 166), c="#bbb", d="2 3", s=0.8)
    for i in range(6):
        o.t(96 + 40 * i, 16, str(a[i]), v=12)
    o.box(196, 20, 40, 146, f="none", c=CERV); o.t(322, 40, "vyhrál,", "start", c=TMAVA, v=12); o.t(322, 55, "nižší ID", "start", c=TMAVA, v=12)
    o.t(190, 184, "4. bit: B vyslal 1 (recesivní), ale čte 0 (dominantní)", c=CERV, v=12); o.t(190, 201, "B odstoupí, zpráva A se nepoškodí", v=12)


@obr("s06-ramcovani", 226)
def _(o):
    """Rámcování oddělovačem, délkou a kódem COBS."""
    def rada(y, k):
        """Nakreslí řádek bajtů ve výšce y; k: (text, výplň, šířka), …"""
        x = 8
        for s, f, w in k:
            o.box(x, y, w, 26, s, f, v=11.5); x += w
    o.t(8, 16, "Oddělovač", "start", b=True); rada(22, (("7E", ORANZ, 40), ("data", MODRA, 150), ("CRC", SEDA, 50), ("7E", ORANZ, 40))); o.t(8, 64, "7E v datech se musí nahradit únikovou sekvencí", "start", v=12)
    o.t(8, 90, "Délkový prefix", "start", b=True); rada(96, (("SOF", ORANZ, 40), ("délka", ZELENA, 50), ("data", MODRA, 150), ("CRC", SEDA, 50))); o.t(8, 138, "špatná délka = ztráta začátku dalšího rámce", "start", c=CERV, v=12)
    o.t(8, 164, "COBS", "start", b=True); o.t(112, 164, "data 11 22 00 33:", "start", v=12)
    rada(170, (("03", ZELENA, 40), ("11", MODRA, 40), ("22", MODRA, 40), ("02", ZELENA, 40), ("33", MODRA, 40), ("00", ORANZ, 40))); o.t(262, 187, "00 je jen konec", "start", v=12)
    o.t(8, 214, "zelený bajt = za kolik bajtů je další nula", "start", v=12)


@obr("s06-automat", 206)
def _(o):
    """Stavový automat příjmu rámce s návratem na začátek při chybě."""
    p = ((8, 18, "*START\nhledá značku", ORANZ), (140, 18, "*HLAVIČKA\ntyp", MODRA), (272, 18, "*DÉLKA\n≤ buffer?", MODRA), (272, 92, "*DATA\nčítá bajty", MODRA), (140, 92, "*CRC\nsouhlasí?", MODRA), (8, 92, "*HOTOVO\npředat rámec", ZELENA))
    for x, y, s, f in p:
        o.box(x, y, 100, 42, s, f, v=12)
    o.ar((108, 39), (140, 39)); o.ar((240, 39), (272, 39)); o.ar((322, 60), (322, 92)); o.ar((272, 113), (240, 113)); o.ar((140, 113), (108, 113)); o.ar((40, 92), (40, 60))
    o.li((322, 134), (322, 156), (84, 156), c=CERV, d="5 3"); o.li((190, 134), (190, 156), c=CERV, d="5 3"); o.li((84, 156), (84, 134), c=CERV, d="5 3"); o.ar((84, 92), (84, 60), c=CERV, d="5 3")
    o.t(200, 174, "chyba nebo timeout v kterémkoli stavu", c=CERV, v=12); o.t(200, 190, "→ zpět na START, hledá další začátek", c=CERV, v=12)


# ---------- kapitola 9 ----------
@obr("s09-cas-ulohy", 184)
def _(o):
    """Časová osa periodické úlohy s parametry C, T, D a φ."""
    o.ar((16, 116), (374, 116)); o.t(362, 134, "čas", v=12); o.li((24, 60), (24, 122)); o.t(24, 136, "0")
    for x in (74, 224):
        o.box(x, 90, 44, 26, "C", b=True); o.ar((x, 54), (x, 88), c=TMAVA)
        o.ar((x + 110, 114), (x + 110, 62), c=CERV)
    o.li((364, 54), (364, 116), c=TMAVA, d="3 3", s=1)
    o.t(74, 46, "aktivace", c=TMAVA, v=12); o.t(224, 46, "aktivace", c=TMAVA, v=12); o.t(184, 56, "termín", c=CERV, v=12); o.t(334, 56, "termín", c=CERV, v=12)
    o.dim(24, 74, 80, "φ"); o.dim(74, 184, 142, "D", pod=True); o.dim(74, 224, 26, "T")
    o.t(74, 132, "φ", v=12); o.t(224, 132, "φ + T", v=12); o.t(190, 178, "C se musí vejít mezi aktivaci a termín", v=12)


@obr("s09-rta", 222)
def _(o):
    """Doba odezvy nejnižší úlohy při současné aktivaci (C = 1, 2, 3; T = 4, 6, 12)."""
    x = lambda t: 62 + 25 * t
    bloky = {"1": ((0, 1), (4, 5), (8, 9)), "2": ((1, 3), (6, 8)), "3": ((3, 4), (5, 6), (9, 10))}
    for (u, bb), y, f, p in zip(bloky.items(), (24, 76, 128), (ORANZ, ZELENA, MODRA), (4, 6, 12)):
        o.li((62, y + 30), (374, y + 30)); o.t(8, y + 14, f"úloha {u}", "start", b=True, v=12); o.t(8, y + 29, f"T = {p}", "start", v=11)
        for a, b in bb:
            o.box(x(a), y + 6, 25 * (b - a), 24, "", f)
        for t in range(0, 12, p):
            o.ar((x(t), y - 8), (x(t), y + 5), s=1)
    for t in range(0, 13, 2):
        o.t(x(t), 174, str(t), v=11.5)
    o.li((x(10), 120), (x(10), 184), c=CERV, d="4 3"); o.dim(x(0), x(10), 192, "R_{3} = 10", c=CERV, pod=True); o.t(376, 206, "D_{3} = 12", "end", v=12)
    o.t(62, 220, "šipka = aktivace, C = 1, 2, 3", "start", v=11.5)


@obr("s09-koop-preempt", 242)
def _(o):
    """Reakce důležité úlohy při kooperativním a preemptivním plánování."""
    for y, s, r in ((16, "Kooperativní", ((40, 170, "nízká", MODRA), (210, 70, "vysoká", ORANZ), (280, 80, "další", SEDA))), (136, "Preemptivní", ((40, 70, "nízká", MODRA), (110, 70, "vysoká", ORANZ), (180, 100, "nízká", MODRA), (280, 80, "další", SEDA)))):
        o.t(8, y, s, "start", b=True)
        for x, w, q, f in r:
            o.box(x, y + 26, w, 30, q, f)
        o.ar((110, y + 8), (110, y + 25), c=CERV); o.t(116, y + 17, "událost pro vysokou", "start", c=CERV, v=12)
    o.dim(110, 210, 86, "čeká", c=CERV, pod=True); o.t(190, 118, "úloha se procesoru vzdá, až sama chce", v=12)
    o.t(190, 212, "plánovač procesor odebere hned,", v=12); o.t(190, 228, "nízká úloha pak pokračuje", v=12)


@obr("s09-stavy", 236)
def _(o):
    """Stavy úlohy a přechody mezi nimi."""
    o.box(16, 40, 112, 44, "*Ready\npřipravená"); o.box(252, 40, 112, 44, "*Running\nběží", ZELENA); o.box(134, 142, 112, 44, "*Blocked\nčeká na událost", ORANZ); o.box(8, 150, 96, 40, "*Suspended", SEDA)
    o.ar((128, 52), (252, 52)); o.t(190, 46, "plánovač vybere", v=12); o.ar((252, 74), (128, 74), c=CERV); o.t(190, 90, "preempce", c=CERV, v=12)
    o.ar((320, 84), (320, 164), (246, 164)); o.t(326, 124, "čekání", "start", v=11.5)
    o.ar((160, 142), (104, 84)); o.t(140, 118, "událost / timeout", "start", v=12)
    o.ar((44, 150), (44, 84), obe=True); o.t(190, 212, "Suspended: vTaskSuspend, zpět vTaskResume", v=12)
    o.t(190, 229, "Blocked → Ready u vyšší priority vyvolá preempci", v=12, c=CERV)


def osa3(o, y, radky, k=1.0):
    """Nakreslí osu úloh H, M, L. y: horní okraj; radky: seznam (řádek 0–2, od, do, text, výplň); k: měřítko."""
    for i, s in enumerate("HML"):
        o.t(10, y + 18 + 32 * i, s, "start", b=True); o.li((26, y + 28 + 32 * i), (374, y + 28 + 32 * i), s=0.8, c="#999")
    for r, a, b, s, f in radky:
        o.box(26 + a * k, y + 4 + 32 * r, (b - a) * k, 24, s, f, v=11.5)


@obr("s09-inverze", 204)
def _(o):
    """Inverze priority: M preemptuje L, které drží mutex potřebný pro H."""
    osa3(o, 22, ((2, 0, 50, "zamkne", ORANZ), (0, 50, 84, "běží", MODRA), (2, 84, 116, "", ORANZ), (1, 116, 256, "běží dlouho", SEDA), (2, 256, 300, "uvolní", ORANZ), (0, 300, 346, "běží", MODRA)))
    o.li((110, 38), (326, 38), c=CERV, d="5 3", s=2); o.t(218, 34, "H čeká na mutex", c=CERV, v=12); o.t(212, 110, "L stojí, mutex dál drží", v=12)
    o.ar((26, 126), (374, 126)); o.t(366, 142, "čas", v=12)
    o.t(190, 156, "H = vysoká, M = střední, L = nízká priorita", v=12); o.t(190, 174, "M mutex nepotřebuje, ale nepustí L k procesoru,", v=12); o.t(190, 190, "takže H čeká i na M", b=True)


@obr("s09-dedeni", 292)
def _(o):
    """Dědění priority a strop priority na stejném příkladu."""
    o.t(8, 16, "Dědění priority", "start", b=True)
    osa3(o, 20, ((2, 0, 50, "zamkne", ORANZ), (0, 50, 90, "chce", MODRA), (2, 90, 190, "L s prioritou H", ORANZ), (0, 190, 250, "běží", MODRA), (1, 250, 340, "běží", SEDA)))
    o.t(122, 70, "M čeká, než H skončí", "start", v=11.5); o.t(120, 130, "priorita se zvýší, až když H čeká", "start", c=CERV, v=12)
    o.t(8, 156, "Strop priority", "start", b=True)
    osa3(o, 160, ((2, 0, 110, "zamkne = strop", ORANZ), (0, 110, 200, "běží", MODRA), (1, 200, 300, "běží", SEDA)))
    o.ar((66, 162), (66, 178), c=CERV); o.t(72, 174, "H chce", "start", c=CERV, v=11.5); o.t(140, 268, "priorita se zvýší hned při zamčení", "start", c=CERV, v=12); o.t(190, 288, "v obou případech už M nemůže L zdržet", v=12)


@obr("s09-deadlock", 206)
def _(o):
    """Cyklické čekání dvou úloh na dva mutexy a globální pořadí zámků."""
    o.box(20, 24, 90, 38, "*úloha A"); o.box(270, 24, 90, 38, "*úloha B"); o.box(145, 10, 90, 34, "mutex 1", ORANZ); o.box(145, 104, 90, 34, "mutex 2", ORANZ)
    o.ar((145, 27), (110, 36)); o.t(128, 20, "drží", v=11.5); o.ar((270, 42), (235, 30), c=CERV, d="5 3"); o.t(258, 20, "čeká", c=CERV, v=11.5)
    o.ar((235, 118), (315, 118), (315, 62)); o.t(322, 96, "drží", "start", v=11.5); o.ar((65, 62), (65, 118), (145, 118), c=CERV, d="5 3"); o.t(58, 96, "čeká", "end", c=CERV, v=11.5)
    o.t(190, 78, "kruh: nikdo nepustí", c=CERV, b=True, v=12); o.t(190, 164, "Prevence: všichni zamykají ve stejném pořadí", b=True); o.t(190, 182, "nejdřív mutex 1, potom mutex 2;", v=12); o.t(190, 198, "nebo zámek s timeoutem", v=12)


@obr("s09-odlozene", 178)
def _(o):
    """Odložené zpracování: krátká ISR probudí úlohu."""
    o.t(8, 32, "ISR", "start", b=True); o.t(8, 84, "úloha", "start", b=True); o.t(8, 136, "jiná úloha", "start", b=True, v=12)
    for y in (42, 94, 146):
        o.li((76, y), (374, y), s=0.8, c="#999")
    o.box(76, 122, 60, 24, "běží", SEDA); o.box(136, 18, 44, 24, "krátká", ORANZ, v=11.5); o.box(180, 70, 110, 24, "zpracuje data", MODRA, v=12); o.box(290, 122, 80, 24, "pokračuje", SEDA, v=12)
    o.ar((136, 6), (136, 17), c=CERV); o.t(142, 13, "přerušení", "start", c=CERV, v=12); o.ar((180, 42), (180, 69)); o.t(188, 60, "…GiveFromISR", "start", v=12)
    o.t(190, 168, "ISR jen smaže příznak a pošle signál, nikdy neblokuje", v=12)


@obr("s09-pendsv", 196)
def _(o):
    """SysTick jen nastaví PendSV; přepnutí proběhne až po všech ISR."""
    for i, s in enumerate(("SysTick", "jiná ISR", "PendSV", "úlohy")):
        o.t(8, 32 + 36 * i, s, "start", b=True, v=12); o.li((70, 42 + 36 * i), (374, 42 + 36 * i), s=0.8, c="#999")
    for r, x, w, s, f in ((3, 70, 50, "úloha A", SEDA), (1, 120, 40, "ISR", ORANZ), (0, 160, 50, "tik", MODRA), (1, 210, 40, "ISR", ORANZ), (2, 250, 60, "přepne", ZELENA), (3, 310, 62, "úloha B", SEDA)):
        o.box(x, 18 + 36 * r, w, 24, s, f, v=11.5)
    o.ar((206, 42), (206, 102), (249, 102), c=CERV, d="4 3"); o.t(200, 98, "jen příznak", "end", c=CERV, v=12)
    o.t(190, 174, "PendSV má nejnižší prioritu, proto počká na dokončení", v=12); o.t(190, 190, "všech přerušení a teprve pak přepne kontext", v=12)


def main():
    """Nakreslí vybrané obrázky (začátky názvů v argumentech), bez argumentů všechny. Vypíše počet."""
    import obrazky_amp2
    vse = {**KRESBY, **obrazky_amp2.KRESBY}
    vyber = [j for j in vse if not sys.argv[1:] or j.startswith(tuple(sys.argv[1:]))]
    for j in vyber:
        vyska, f = vse[j]
        o = Platno(vyska)
        f(o)
        o.uloz(j)
    print("nakresleno", len(vyber))


if __name__ == "__main__":
    main()
