"""Vlastní SVG obrázky AMP ke kapitolám 1, 3, 4, 7, 8, 10–13. Spouští se přes obrazky_amp.py, samostatně nic nedělá."""
import math

from obrazky_amp import (BILA, CERV, INK, KRESBY, MODRA, ORANZ, RUZOVA, SEDA, TMAVA, ZELENA, obr, pila)  # noqa: F401


# ---------- kapitola 1 ----------
@obr("s01-hazard", 200)
def _(o):
    """Zákmity mezi hranami hodin a vzorkování ustálené hodnoty."""
    o.t(74, 38, "hodiny", "end", b=True); o.dig(80, 46, 26, ((20, 0), (60, 1), (60, 0), (60, 1), (60, 0), (30, 1)))
    o.t(74, 92, "logika", "end", b=True); o.dig(80, 98, 26, ((34, 0), (8, 1), (8, 0), (12, 1), (8, 0), (70, 1), (14, 1), (8, 0), (8, 1), (10, 0), (8, 1), (102, 0)), c=TMAVA)
    o.t(74, 142, "registr Q", "end", b=True); o.dig(80, 150, 26, ((26, 0), (120, 0), (120, 1), (24, 0)))
    for x in (100, 220, 340):
        o.li((x, 14), (x, 156), c=CERV, d="4 3", s=1.1)
    o.t(132, 116, "zákmity", c=CERV, v=12); o.t(190, 176, "zákmity skončí před další hranou,", v=12); o.t(190, 192, "registr uloží až ustálenou hodnotu", v=12)


@obr("s01-setup-hold", 262)
def _(o):
    """Cesta mezi dvěma registry a časová osa se setup a hold."""
    o.box(20, 14, 70, 44, "*registr 1\nD → Q", MODRA, v=12); o.box(145, 14, 90, 44, "logika\nt_{comb}", ORANZ); o.box(290, 14, 70, 44, "*registr 2\nD → Q", MODRA, v=12)
    o.ar((90, 36), (145, 36)); o.ar((235, 36), (290, 36)); o.li((55, 58), (55, 74), (325, 74), (325, 58)); o.t(190, 70, "společné hodiny", v=12)
    o.t(4, 104, "CLK", "start", b=True, v=12); o.dig(40, 112, 22, ((10, 0), (120, 1), (120, 0), (90, 1)))
    o.t(4, 148, "D reg. 2", "start", b=True, v=11); o.box(50, 130, 180, 24, "mění se", SEDA, v=12); o.box(230, 130, 114, 24, "", ZELENA); o.t(260, 146, "nová data", v=11.5)
    for x in (50, 290):
        o.li((x, 88), (x, 224), c=CERV, d="4 3", s=1.1)
    o.dim(50, 90, 178, "t_{cq}"); o.dim(90, 230, 178, "t_{comb,max}"); o.dim(230, 290, 178, "≥ t_{su}"); o.dim(290, 326, 178, "t_{h}")
    o.dim(50, 290, 208, "T_{clk} ≥ t_{cq} + t_{comb,max} + t_{su}"); o.t(190, 236, "setup: delší T_{clk} pomůže", v=12); o.t(190, 254, "hold: t_{cq} + t_{comb,min} ≥ t_{h}, T_{clk} v podmínce není", v=12, c=CERV)


@obr("s01-synchronizer", 186)
def _(o):
    """Dvoustupňový synchronizér a ustálení metastability."""
    o.t(38, 44, "asynchr.", v=12); o.t(38, 58, "vstup", v=12)
    o.box(100, 22, 80, 56, "*KO 1\nD → Q", ORANZ); o.box(240, 22, 80, 56, "*KO 2\nD → Q", ZELENA); o.ar((66, 50), (100, 50)); o.ar((180, 50), (240, 50)); o.ar((320, 50), (370, 50)); o.t(210, 40, "Q1", c=CERV); o.t(346, 40, "Q2")
    o.li((140, 78), (140, 90), (280, 90), (280, 78)); o.t(210, 104, "společné hodiny", v=12)
    o.t(66, 142, "Q1", "end", b=True); o.li((74, 150), (110, 150), (122, 138), (180, 137), (200, 122), (370, 122), c=CERV, s=2)
    for x in (110, 300):
        o.li((x, 112), (x, 158), c="#999", d="4 3")
    o.dim(110, 300, 168, "", pod=False); o.t(205, 182, "celá perioda na ustálení", v=12); o.t(128, 154, "mezi 0 a 1", "start", c=CERV, v=11.5)


@obr("s01-moore-mealy", 226)
def _(o):
    """Bloková schémata Mooreova a Mealyho automatu."""
    for y, s, m in ((0, "Moore: výstup jen ze stavu", 0), (112, "Mealy: výstup ze stavu i vstupu", 1)):
        o.t(8, y + 16, s, "start", b=True)
        o.box(70, y + 36, 84, 40, "příští stav\ng(x, z)", MODRA, v=12); o.box(186, y + 36, 60, 40, "registr\nstavu", ORANZ, v=12); o.box(280, y + 36, 60, 40, "výstup\n" + ("f(z, x)" if m else "f(z)"), ZELENA, v=12)
        o.t(8, y + 52, "vstup x", "start", v=11.5); o.ar((8, y + 58), (70, y + 58)); o.ar((154, y + 56), (186, y + 56)); o.ar((246, y + 56), (280, y + 56)); o.ar((340, y + 56), (374, y + 56)); o.t(358, y + 50, "y")
        o.li((262, y + 56), (262, y + 90), (112, y + 90)); o.tecka(262, y + 56); o.ar((112, y + 90), (112, y + 76)); o.t(190, y + 104, "stav z", v=12)
        if m:
            o.li((57, y + 58), (57, y + 26), (310, y + 26), c=CERV); o.ar((310, y + 26), (310, y + 36), c=CERV); o.tecka(57, y + 58, 3, CERV)


@obr("s01-datova-cesta", 206)
def _(o):
    """Řadič řídí datovou cestu; dohromady tvoří procesor."""
    o.box(8, 14, 106, 176, "*řadič\n\nfetch\ndecode\nexecute", ORANZ); o.box(170, 14, 202, 176, "", BILA, "#999"); o.t(271, 30, "datová cesta", b=True)
    o.box(182, 42, 82, 36, "registry\nPC, SP"); o.box(282, 42, 80, 36, "ALU"); o.box(182, 138, 180, 36, "paměť: program a data", SEDA)
    o.ar((264, 54), (282, 54)); o.ar((322, 78), (322, 100), (244, 100), (244, 78)); o.t(284, 95, "výsledek", v=11.5); o.ar((204, 78), (204, 138), obe=True)
    o.ar((114, 60), (170, 60), c=CERV); o.t(142, 52, "řídicí", c=CERV, v=11.5); o.t(142, 74, "signály", c=CERV, v=11.5); o.ar((182, 156), (114, 156)); o.t(142, 148, "instrukce", v=11.5); o.ar((170, 112), (114, 112)); o.t(142, 106, "příznaky", v=11.5)


@obr("s01-handshake", 190)
def _(o):
    """Čtyřfázový handshake req/ack."""
    o.t(48, 40, "data", "end", b=True); o.li((56, 36), (90, 36)); o.box(90, 24, 190, 24, "platná data", MODRA, v=12); o.li((280, 36), (370, 36))
    o.t(48, 84, "req", "end", b=True); o.dig(56, 90, 28, ((60, 0), (120, 1), (134, 0))); o.t(48, 134, "ack", "end", b=True); o.dig(56, 140, 28, ((120, 0), (120, 1), (74, 0)), c=CERV)
    for x, y, n in ((116, 60, "1"), (176, 154, "2"), (236, 60, "3"), (296, 154, "4")):
        o.t(x, y, n, b=True)
    o.ar((118, 76), (174, 122), d="3 3", s=1.1); o.ar((178, 118), (234, 82), d="3 3", s=1.1); o.ar((238, 78), (294, 120), d="3 3", s=1.1)
    o.t(190, 176, "každá změna čeká na odpověď druhé strany", v=12)


@obr("s01-vnorene-volani", 214)
def _(o):
    """Obsah LR a zásobníku při vnořeném volání."""
    for i, (a, l, s, f) in enumerate((("*main: BL A", "návrat do main", "prázdný", 0), ("*A: PUSH {LR}", "návrat do main", "návrat do main", 0), ("*A: BL B", "návrat do A", "návrat do main", 1), ("*B: BX LR", "návrat do A", "návrat do main", 0), ("*A: POP {PC}", "návrat do A", "prázdný", 0))):
        y = 28 + 30 * i
        o.box(8, y, 116, 26, a, SEDA, v=12); o.box(136, y, 112, 26, l, RUZOVA if f else MODRA, v=12); o.box(260, y, 112, 26, s, ORANZ if s != "prázdný" else BILA, v=12)
    o.t(66, 18, "instrukce", b=True); o.t(192, 18, "LR", b=True); o.t(316, 18, "zásobník", b=True)
    o.t(190, 194, "BL B přepíše LR, návrat do main zůstal na zásobníku", c=CERV, v=12); o.t(190, 210, "stav je po provedení instrukce", v=11.5)


@obr("s01-bus-matrix", 252)
def _(o):
    """Bus matrix: souběžné přenosy a kolize na jednom slave."""
    ms, ss = (("jádro", 76), ("DMA1", 190), ("DMA2", 304)), (("Flash", 60), ("SRAM1", 146), ("SRAM2", 232), ("AHB, GPIO", 318))
    for s, x in ms:
        o.box(x - 42, 12, 84, 30, s, ORANZ, b=True); o.li((x, 42), (x, 58))
    o.box(20, 58, 340, 74, "", BILA); o.t(133, 74, "bus matrix", "middle", b=True, v=12)
    for s, x in ss:
        o.box(x - 40, 150, 80, 30, s, MODRA, v=12); o.li((x, 132), (x, 150))
    o.ar((76, 58), (60, 131), c=TMAVA, s=2.2); o.ar((190, 58), (232, 131), c=TMAVA, s=2.2); o.ar((304, 58), (240, 131), c=CERV, d="5 3", s=1.8)
    o.t(110, 116, "současně", c=TMAVA, v=12); o.t(284, 116, "čeká", c=CERV, v=12)
    o.ar((318, 180), (318, 206)); o.box(262, 206, 112, 32, "most → APB\nUART, TIM, SPI", SEDA, v=11.5)
    o.t(8, 206, "různé cíle: přenosy běží současně", "start", c=TMAVA, v=12); o.t(8, 224, "stejný cíl: jeden master čeká", "start", c=CERV, v=12)


# ---------- kapitola 3 ----------
@obr("s03-preklad", 232)
def _(o):
    """Fáze překladu od .c po .elf."""
    for i, (a, b, c) in enumerate(((".c, .h", "*preprocesor", "vloží hlavičky, rozvine makra"), (".i", "*překladač", "C → assembler, optimalizace"), (".s", "*assembler", "strojový kód, tabulka symbolů"), (".o + knihovny", "*linker", "spojí moduly, přidělí adresy"))):
        y = 22 + 48 * i
        o.box(8, y, 96, 28, b, ORANZ, v=12); o.t(112, y + 18, c, "start", v=12); o.ar((56, y - 20), (56, y)); o.t(64, y - 6, a, "start", c=TMAVA, v=12)
    o.ar((56, 194), (56, 214)); o.t(64, 210, ".elf → .bin / .hex → Flash", "start", c=TMAVA, v=12, b=True)


@obr("s03-ramec-funkce", 220)
def _(o):
    """Rámec funkce na zásobníku od vyšších adres."""
    for i, (s, f) in enumerate((("argumenty 5 a další", SEDA), ("LR (návratová adresa)", ORANZ), ("callee-saved R4–R11", ORANZ), ("lokální proměnné", MODRA), ("hlubší volání", BILA), ("strážní vzorek", RUZOVA))):
        o.box(40, 26 + 28 * i, 160, 28, s, f, v=12)
    o.t(120, 18, "vyšší adresy", v=12); o.t(120, 210, "dno zásobníku (nižší adresy)", v=12); o.ar((22, 30), (22, 192)); o.t(210, 44, "patří volajícímu", "start", v=12)
    o.li((204, 56), (210, 56), (210, 136), (204, 136)); o.t(216, 100, "rámec funkce", "start", b=True); o.ar((234, 140), (201, 140)); o.t(238, 144, "SP", "start", b=True)
    o.t(210, 178, "přepsaný vzorek nebo", "start", c=CERV, v=12); o.t(210, 193, "zásah do MPU = přetečení", "start", c=CERV, v=12)


# ---------- kapitola 4 ----------
@obr("s04-data-bss", 214)
def _(o):
    """Kopie .data z Flash do RAM a nulování .bss."""
    o.t(80, 16, "Flash (trvalá)", b=True); o.t(300, 16, "RAM (po zapnutí náhodná)", b=True, v=11.5)
    for y, s, f in ((24, "tabulka vektorů", SEDA), (54, ".text (kód)", SEDA), (84, "hodnoty .data", ORANZ)):
        o.box(14, y, 132, 30, s, f)
    for y, s, f in ((24, "zásobník", SEDA), (74, ".bss", MODRA), (104, ".data", ORANZ)):
        o.box(234, y, 132, 30, s, f)
    o.box(234, 54, 132, 20, "", BILA); o.ar((146, 99), (234, 119), c=TMAVA, s=2); o.t(188, 96, "1. kopie", c=TMAVA, v=12); o.ar((190, 76), (232, 86), c=TMAVA); o.t(184, 72, "2. nuly", c=TMAVA, v=12)
    o.t(80, 132, "LMA: kde je uložená", v=12); o.t(300, 150, "VMA: kde ji program používá", v=11.5)
    o.t(190, 178, "Reset_Handler: kopie → nulování → SystemInit → main", b=True, v=12); o.t(190, 198, "adresy dodá linker script (_sidata, _sdata, _edata)", v=12)


@obr("s04-ahb", 160)
def _(o):
    """Zřetězení adresní a datové fáze na AHB."""
    for i in range(5):
        o.t(98 + 64 * i, 18, f"takt {i + 1}", v=12); o.li((66 + 64 * i, 24), (66 + 64 * i, 116), c="#bbb", d="3 3", s=1)
    o.t(60, 50, "adresa", "end", b=True); o.t(60, 96, "data", "end", b=True)
    for i, f in enumerate((MODRA, ORANZ, ZELENA)):
        o.box(66 + 64 * i, 30, 64, 32, f"A{i + 1}", f); o.box(130 + 64 * i, 76, 64, 32, f"D{i + 1}", f)
    o.t(190, 134, "adresa dalšího přenosu jde současně s daty předchozího,", v=12); o.t(190, 150, "takže každý takt projde jedno slovo", v=12)


@obr("s04-fragmentace", 170)
def _(o):
    """Volné paměti je dost, ale ne v jednom kuse."""
    x = 14
    for w, s in ((60, "obsaz."), (40, "2 kB"), (50, "obsaz."), (40, "2 kB"), (70, "obsaz."), (40, "2 kB"), (52, "obsaz.")):
        o.box(x, 34, w, 38, s, SEDA if s == "obsaz." else ZELENA, v=12); x += w
    o.t(190, 20, "halda po delším běhu", b=True); o.t(190, 92, "volno celkem 6 kB, největší kus 2 kB", v=12)
    o.t(14, 128, "malloc(4 kB):", "start", b=True); o.box(120, 110, 80, 28, "4 kB", RUZOVA, CERV); o.t(210, 128, "nikam se nevejde → NULL", "start", c=CERV, v=12); o.t(190, 160, "pool s bloky stejné velikosti tenhle problém nemá", v=12)


# ---------- kapitola 7 ----------
@obr("s07-pipeline", 226)
def _(o):
    """Pětistupňové zřetězení tří instrukcí a význam fází."""
    fz, bar = ("F", "D", "E", "M", "W"), (MODRA, ORANZ, ZELENA, RUZOVA, SEDA)
    for i in range(7):
        o.t(94 + 42 * i, 16, str(i + 1), v=12)
    o.t(62, 16, "takt", "end", v=12)
    for k in range(3):
        o.t(8, 43 + 32 * k, f"instrukce {k + 1}", "start", v=11.5)
        for i in range(5):
            o.box(74 + 42 * (i + k), 24 + 32 * k, 42, 28, fz[i], bar[i], b=True)
    for i, s in enumerate(("F fetch: načtení instrukce podle PC", "D decode: dekódování, čtení registrů", "E execute: výpočet v ALU", "M memory: čtení nebo zápis paměti", "W writeback: zápis výsledku do registru")):
        o.t(60, 144 + 17 * i, s, "start", v=12)


@obr("s07-hazard", 220)
def _(o):
    """Load-use stall a jeho odstranění přeskupením."""
    def blok(y, nadpis, k, c):
        """Nakreslí jednu variantu. y: horní okraj, nadpis, k: (text, posun, výplň), c: barva nadpisu."""
        o.t(8, y, nadpis, "start", b=True, c=c)
        for i, (s, p, f) in enumerate(k):
            o.t(8, y + 23 + 24 * i, s, "start", v=11.5)
            for j, q in enumerate("FDEMW"):
                o.box(166 + 25 * (i + j + (p if j > 1 else 0)), y + 7 + 24 * i, 25, 22, q, f, v=11.5)
            if p and i == 1:
                o.box(166 + 25 * (i + 2), y + 7 + 24 * i, 25, 22, "–", RUZOVA, CERV)
    blok(16, "Bez přeskupení: ADD čeká", (("LDR R1, [R0]", 0, MODRA), ("ADD R2, R1, R3", 1, ORANZ)), CERV)
    blok(100, "Po přeskupení: bez čekání", (("LDR R1, [R0]", 0, MODRA), ("SUB R4, R5, R6", 0, ZELENA), ("ADD R2, R1, R3", 0, ORANZ)), TMAVA)
    o.t(190, 196, "R1 je hotový až po fázi M instrukce LDR,", v=12); o.t(190, 212, "mezeru vyplní nezávislá instrukce SUB", v=12)


# ---------- kapitola 8 ----------
@obr("s08-amdahl", 230)
def _(o):
    """Zrychlení podle Amdahla pro p = 0,9."""
    x, y = (lambda n: 46 + 5 * n), (lambda s: 180 - 14 * s)
    o.li((46, 14), (46, 180), (372, 180)); s = lambda n: 1 / (0.1 + 0.9 / n)
    o.li(*[(x(n), y(s(n))) for n in range(1, 65)], c=TMAVA, s=2.2); o.li((46, y(10)), (370, y(10)), c=CERV, d="6 3"); o.li((x(1), y(1)), (x(11), y(11)), c="#999", d="3 3")
    for n in (8, 16, 32, 64):
        o.tecka(x(n), y(s(n)), 3.5, TMAVA); o.t(x(n), 196, str(n), v=12); o.t(x(n) + (0 if n < 64 else -4), y(s(n)) + 18, f"{s(n):.1f}".replace(".", ","), v=12, c=TMAVA, a="middle" if n < 64 else "end")
    for v in (5, 10):
        o.t(40, y(v) + 4, str(v), "end", v=12)
    o.t(250, y(10) - 6, "strop 1 / (1 − p) = 10", c=CERV, v=12); o.t(108, 22, "ideál", "start", c="#777", v=12); o.t(210, 212, "počet jader N", v=12); o.t(8, 100, "S", "start", b=True); o.t(210, 227, "p = 0,9: sériových 10 % zůstane", v=12)


@obr("s08-mesi", 226)
def _(o):
    """Tři kroky protokolu MESI při zápisu do sdíleného řádku."""
    o.t(150, 16, "cache jádra 1", b=True, v=12); o.t(256, 16, "cache jádra 2", b=True, v=12); o.t(342, 16, "paměť", b=True, v=12)
    for i, (n, a, b, m, fa, fb, fm) in enumerate((("oba čtou", "S: 5", "S: 5", "5", ZELENA, ZELENA, SEDA), ("jádro 1\nzapíše 7", "M: 7", "I: neplatné", "5", ORANZ, RUZOVA, RUZOVA), ("jádro 2\nčte znovu", "S: 7", "S: 7", "7", ZELENA, ZELENA, SEDA))):
        y = 26 + 52 * i
        for j, q in enumerate(n.split("\n")):
            o.t(8, y + 20 + 15 * j - 7 * n.count("\n"), q, "start", v=12)
        o.box(100, y, 98, 34, a, fa); o.box(208, y, 98, 34, b, fb, v=12); o.box(316, y, 54, 34, m, fm)
    o.t(256, 74, "↑ invalidace", c=CERV, v=11.5); o.t(150, 126, "↓ zapíše řádek zpět", c=TMAVA, v=11.5)
    for i, s in enumerate(("M: jen zde, změněný", "E: jen zde, shodný s pamětí")):
        o.t(8, 190 + 17 * i, s, "start", v=12)
    o.t(200, 190, "S: i jinde, shodný s pamětí", "start", v=12); o.t(200, 207, "I: neplatný, musí se načíst", "start", v=12)


@obr("s08-false-sharing", 214)
def _(o):
    """Dvě proměnné v jednom řádku cache a jejich oddělení."""
    o.t(8, 16, "Špatně: jeden řádek cache", "start", b=True, c=CERV); o.box(60, 24, 100, 30, "a (jádro 1)", MODRA, v=12); o.box(160, 24, 100, 30, "b (jádro 2)", ORANZ, v=12); o.box(260, 24, 60, 30, "…", SEDA)
    o.dim(60, 320, 68, "řádek 32 B (M7)", pod=True); o.t(190, 104, "zápis do a zneplatní u druhého jádra i b,", v=12); o.t(190, 120, "řádek se mezi jádry přehazuje", v=12)
    o.t(8, 146, "Správně: každá proměnná má svůj řádek", "start", b=True, c=TMAVA)
    for x, s, f in ((14, "a", MODRA), (194, "b", ORANZ)):
        o.box(x, 154, 50, 28, s, f); o.box(x + 50, 154, 122, 28, "výplň", SEDA, v=12)
    o.t(190, 204, "alignas(32)", b=True)


@obr("s08-systolic", 224)
def _(o):
    """Systolické pole s vahami uloženými v buňkách."""
    for r in range(3):
        o.t(8, 57 + 54 * r, f"x{r + 1}", "start", b=True); o.ar((28, 53 + 54 * r), (60, 53 + 54 * r), c=TMAVA)
        for c in range(3):
            x, y = 60 + 84 * c, 34 + 54 * r
            o.box(x, y, 56, 38, f"MAC\nw{r + 1}{c + 1}", ORANZ, v=12)
            if c < 2:
                o.ar((x + 56, y + 19), (x + 84, y + 19), c=TMAVA)
            o.ar((x + 28, y + 38), (x + 28, y + 54), c=CERV)
    for c in range(3):
        o.t(88 + 84 * c, 210, f"y{c + 1}", b=True, c=CERV)
    o.t(294, 60, "→ aktivace", "start", c=TMAVA, v=12); o.t(294, 78, "↓ součty", "start", c=CERV, v=12); o.t(294, 104, "váhy zůstávají", "start", v=12); o.t(294, 119, "v buňkách", "start", v=12); o.t(172, 20, "každá buňka přičte w · x a pošle dál", v=12)


# ---------- kapitola 10 ----------
@obr("s10-profil", 212)
def _(o):
    """Profil proudu pracovního cyklu 900 s (mimo měřítko)."""
    o.li((46, 16), (46, 146), (372, 146)); o.t(40, 28, "I", "end", b=True)
    o.li((46, 142), (70, 142), (70, 90), (96, 90), (96, 40), (190, 40), (190, 90), (226, 90), (226, 142), (366, 142), c=TMAVA, s=2, f=MODRA)
    o.t(66, 84, "5 mA", v=11.5); o.t(143, 34, "10 mA", v=12); o.t(212, 84, "5 mA", v=11.5); o.t(296, 134, "spánek 1 µA", v=12)
    o.t(83, 162, "start", v=11.5); o.t(143, 162, "vzorkování 1 s", v=11.5); o.t(212, 162, "výpočet", v=11.5); o.t(300, 162, "898,85 s", v=11.5); o.t(143, 100, "86 % náboje", b=True, v=12)
    o.li((46, 122), (366, 122), c=CERV, d="6 3"); o.t(300, 116, "průměr 12,9 µA", c=CERV, v=12); o.t(190, 186, "plocha pod křivkou = náboj; výdrž určuje průměr", v=12); o.t(190, 204, "osy nejsou v měřítku", v=11.5)


@obr("s10-break-even", 206)
def _(o):
    """Energie dvou režimů spánku v závislosti na délce spánku."""
    o.li((40, 16), (40, 156), (372, 156)); o.t(34, 28, "E", "end", b=True); o.t(330, 172, "délka spánku", v=12)
    o.li((40, 146), (360, 30), c=CERV, s=2.2); o.li((40, 96), (360, 72), c=TMAVA, s=2.2); xs = 40 + 50 / (116 / 320 - 24 / 320)
    ys = 146 - (xs - 40) * 116 / 320; o.tecka(xs, ys, 4); o.li((xs, ys), (xs, 156), d="4 3", s=1.1); o.t(xs, 172, "t_{BE}", b=True)
    o.t(300, 32, "Stop", c=CERV, b=True); o.t(330, 92, "Standby", c=TMAVA, b=True); o.ar((52, 144), (52, 97), obe=True, s=1); o.t(48, 82, "Standby má dražší probuzení", "start", v=12)
    o.t(118, 195, "kratší: Stop", c=CERV, v=12); o.t(300, 195, "delší: Standby", c=TMAVA, v=12)


@obr("s10-race", 204)
def _(o):
    """Race-to-sleep: rychlejší běh má menší plochu proudu."""
    for y, s, w, a, b, c in ((92, "80 MHz, 1 ms", 40, 64, 16, "málo"), (180, "8 MHz, 10 ms", 230, 11, 16, "hodně")):
        o.li((40, y - 78), (40, y), (372, y)); o.t(34, y - 66, "I", "end", b=True)
        o.box(40, y - b, w, b, "", RUZOVA, CERV); o.box(40, y - a - b, w, a, "", MODRA); o.t(48 + w if w < 99 else 160, y - 40, s, "start" if w < 99 else "middle", b=True)
    o.t(100, 82, "pak spánek 999 ms", "start", v=12); o.t(282, 172, "pak spánek", "start", v=12)
    o.box(250, 20, 14, 12, "", MODRA); o.t(270, 30, "roste s taktem", "start", v=11.5); o.box(250, 38, 14, 12, "", RUZOVA, CERV); o.t(270, 48, "stálý proud", "start", v=11.5); o.t(190, 200, "stálý proud teče kratší dobu, náboj je menší (bez měřítka)", v=11.5)


@obr("s10-pvd-bor", 208)
def _(o):
    """Pokles napájení: PVD přeruší, software uloží data, BOR resetuje."""
    o.li((50, 14), (50, 160), (372, 160)); o.t(44, 26, "VDD", "end", b=True, v=12); o.li((50, 34), (120, 34), (270, 130), (366, 130), c=TMAVA, s=2.4)
    for y, s, c in ((66, "PVD", ORANZ), (108, "BOR", RUZOVA)):
        o.li((50, y), (366, y), c=CERV, d="5 3"); o.t(44, y + 4, s, "end", c=CERV, v=12)
    for x, y in ((170, 66), (235.6, 108)):
        o.tecka(x, y, 4, CERV); o.li((x, y), (x, 176), c="#999", d="3 3", s=1)
    o.t(180, 60, "1. přerušení", "start", v=12); o.t(248, 102, "2. reset", "start", v=12); o.dim(170, 235, 176, "čas na uložení", pod=True); o.t(316, 150, "MCU stojí v resetu", v=11.5)
    o.t(190, 206, "PVD musí být výš než BOR", b=True, v=12)


@obr("s10-wwdg", 196)
def _(o):
    """Okno WWDG: brzké, správné a pozdní obnovení."""
    o.li((60, 14), (60, 130), (372, 130)); o.t(54, 30, "0x7F", "end", v=12); o.t(54, 74, "W", "end", b=True, v=12); o.t(54, 118, "0x3F", "end", v=12)
    o.box(60, 26, 144, 104, "", RUZOVA, "none"); o.box(204, 26, 144, 104, "", ZELENA, "none"); o.li((60, 26), (348, 114), c=TMAVA, s=2.4); o.li((60, 70), (366, 70), c="#777", d="4 3"); o.li((60, 114), (366, 114), c="#777", d="4 3")
    o.t(132, 110, "moc brzo = reset", c=CERV, v=12); o.t(284, 46, "tady obnovit", b=True, v=12); o.ar((348, 146), (348, 116), c=CERV); o.t(372, 160, "nestihl = reset", "end", c=CERV, v=12); o.t(132, 146, "čítač čítá dolů", v=12)
    o.t(190, 186, "IWDG okno nehlídá, odhalí jen pozdní obnovení", v=12)


@obr("s10-tickless", 178)
def _(o):
    """Buzení tikem proti tickless idle."""
    o.t(8, 18, "S tikem: probuzení každou 1 ms", "start", b=True, c=CERV); o.li((20, 66), (372, 66))
    for i in range(12):
        o.box(24 + 29 * i, 36, 8, 30, "", RUZOVA, CERV)
    o.t(8, 96, "Tickless idle: tik se zastaví", "start", b=True, c=TMAVA); o.li((20, 144), (372, 144)); o.box(24, 114, 12, 30, "", MODRA); o.box(340, 114, 16, 30, "", MODRA)
    o.dim(38, 338, 134, "jeden dlouhý spánek, čas měří LPTIM nebo RTC"); o.t(190, 168, "po probuzení se čas RTOS posune o prospanou dobu", v=12)


# ---------- kapitola 11 ----------
@obr("s11-float", 164)
def _(o):
    """Rozdělení bitů čísla float32 na příkladu −3,5."""
    o.box(8, 30, 34, 34, "1", RUZOVA, b=True); o.box(42, 30, 110, 34, "1000 0000", ORANZ, b=True); o.box(152, 30, 220, 34, "110 0000 0000 … 0000", MODRA, b=True)
    o.t(25, 22, "31", v=11.5); o.t(97, 22, "30 až 23", v=11.5); o.t(262, 22, "22 až 0", v=11.5); o.t(6, 82, "znam.", "start", v=12); o.t(97, 82, "exponent (8 b)", v=12); o.t(262, 82, "mantisa (23 b)", v=12)
    o.t(25, 98, "−", b=True); o.t(97, 98, "128 − 127 = 1", v=12); o.t(262, 98, "1,75 (jednička před čárkou je skrytá)", v=12)
    o.t(190, 128, "−1,75 · 2^1 = −3,5", b=True); o.t(190, 150, "rozlišení je relativní: 2^−23 z hodnoty čísla", v=12)


@obr("s11-saturace", 190)
def _(o):
    """Přetečení s přeskočením (wrap-around) proti saturaci."""
    for x0, s, sat in ((14, "wrap-around", 0), (204, "saturace", 1)):
        o.t(x0 + 82, 16, s, b=True, c=TMAVA if sat else CERV); o.li((x0, 84), (x0 + 164, 84), s=1)
        for y in (44, 124):
            o.li((x0, y), (x0 + 164, y), c="#999", d="4 3", s=1)
        b = []
        for i in range(165):
            u = 1.4 * math.sin(2 * math.pi * i / 164)
            b.append((x0 + i, 84 - 40 * (max(-1, min(1, u)) if sat else (u + 1) % 2 - 1)))
        o.li(*b, c=TMAVA if sat else CERV, s=2)
    o.t(190, 38, "max", v=11.5); o.t(190, 138, "min", v=11.5); o.t(96, 152, "špička skočí", v=12); o.t(96, 167, "na opačný konec", v=12); o.t(286, 152, "špička se jen", v=12); o.t(286, 167, "ořízne", v=12)


@obr("s11-fir", 206)
def _(o):
    """Struktura FIR filtru se zpožďovací linkou."""
    o.t(8, 36, "x[n]", "start", b=True); xs = (70, 160, 250, 340); o.li((40, 32), (70, 32))
    for i, x in enumerate(xs):
        o.tecka(x, 32); o.ar((x, 32), (x, 72)); o.p.append(f'<circle cx="{x}" cy="86" r="14" fill="{ORANZ}" stroke="{INK}" stroke-width="1.2"/>'); o.t(x, 91, "×", b=True, v=15); o.t(x + (18 if i < 3 else -18), 80, f"h[{i}]", "start" if i < 3 else "end", v=12)
        o.ar((x, 100), (x, 126))
        if i < 3:
            o.box(x + 27, 18, 38, 28, "z^−1", MODRA, v=12); o.li((x, 32), (x + 27, 32)); o.li((x + 65, 32), (x + 90, 32))
    o.box(50, 126, 310, 30, "součet", ZELENA, b=True); o.ar((205, 156), (205, 180)); o.t(213, 178, "y[n]", "start", b=True); o.t(190, 200, "N koeficientů = N operací MAC na vzorek", v=12)


@obr("s11-butterfly", 162)
def _(o):
    """Motýlek FFT radix-2."""
    o.t(16, 36, "a", b=True); o.t(16, 106, "b", b=True); o.ar((28, 32), (260, 32)); o.li((28, 102), (70, 102)); o.box(70, 86, 56, 32, "× W", ORANZ, b=True); o.ar((126, 102), (260, 102)); o.ar((170, 32), (260, 92), c=CERV); o.ar((170, 102), (260, 42), c=TMAVA)
    o.tecka(170, 32); o.tecka(170, 102)
    for y, s in ((32, "+"), (102, "−")):
        o.p.append(f'<circle cx="274" cy="{y}" r="13" fill="{ZELENA}" stroke="{INK}" stroke-width="1.2"/>'); o.t(274, y + 5, s, b=True, v=15)
    o.t(294, 36, "a + W·b", "start", b=True); o.t(294, 106, "a − W·b", "start", b=True); o.t(190, 138, "jedno komplexní násobení dá dva výsledky", v=12); o.t(190, 155, "N = 1024: 10 stupňů po 512 motýlcích", v=12)


@obr("s11-okno", 216)
def _(o):
    """Skok na hranici bloku a jeho odstranění okénkem."""
    s = lambda t: math.sin(2 * math.pi * 1.6 * t + 0.35)
    for y, nadpis, okno, c in ((52, "Bez okna: na hranici bloku je skok", 0, CERV), (152, "S oknem: okraje klesnou k nule", 1, TMAVA)):
        o.t(8, y - 36, nadpis, "start", b=True, c=c); o.li((20, y + 8), (360, y + 8), s=0.8, c="#999"); b = []
        for i in range(341):
            t = (i % 170) / 170
            b.append((20 + i, y + 8 - 32 * s(t) * (0.5 - 0.5 * math.cos(2 * math.pi * t) if okno else 1)))
        o.li(*b, c=c, s=1.8); o.li((190, y - 28), (190, y + 44), d="4 3", s=1.1)
    o.t(105, 210, "blok N vzorků", v=12); o.t(275, 210, "jeho opakování", v=12)


@obr("s11-cordic", 226)
def _(o):
    """Natáčení vektoru CORDIC k cílovému úhlu."""
    x0, y0, r = 30, 196, 168; o.li((x0, 20), (x0, y0), (x0 + 190, y0)); cil = math.radians(35); z = 0.0
    o.li((x0, y0), (x0 + 1.1 * r * math.cos(cil), y0 - 1.1 * r * math.sin(cil)), c=CERV, d="6 3", s=1.8); o.t(x0 + 1.12 * r * math.cos(cil), y0 - 1.12 * r * math.sin(cil) - 6, "cíl 35°", c=CERV, v=12)
    radky = []
    for i in range(4):
        u = math.degrees(math.atan(2.0 ** -i)); d = 1 if z < 35 else -1; z += d * u
        q = math.radians(z); o.ar((x0, y0), (x0 + r * math.cos(q) * (0.7 + 0.08 * i), y0 - r * math.sin(q) * (0.7 + 0.08 * i)), c=TMAVA, s=1.4)
        o.t(x0 + r * math.cos(q) * (0.77 + 0.08 * i), y0 - r * math.sin(q) * (0.77 + 0.08 * i) + 4, str(i + 1), c=TMAVA, b=True, v=11.5)
        radky.append(f"{i + 1}: {'+' if d > 0 else '−'}{u:.1f}° → {z:.1f}°".replace(".", ","))
    for i, s in enumerate(radky):
        o.t(236, 60 + 20 * i, s, "start", v=12)
    o.t(236, 36, "krok a úhel", "start", b=True, v=12); o.t(236, 150, "úhly arctan(2^−i)", "start", v=12); o.t(236, 166, "stačí posun a součet", "start", v=12); o.t(190, 219, "každý krok je menší a blíží se k cíli", v=12)


@obr("s11-pid", 194)
def _(o):
    """Regulační smyčka s členy P, I a D."""
    o.t(6, 78, "žádaná", "start", v=11.5); o.ar((8, 86), (54, 86)); o.p.append(f'<circle cx="66" cy="86" r="12" fill="{BILA}" stroke="{INK}" stroke-width="1.2"/>'); o.t(66, 91, "−", b=True, v=14); o.li((78, 86), (100, 86)); o.t(90, 80, "e", b=True)
    for y, s, f in ((20, "*P: velikost\nodchylky", MODRA), (68, "*I: součet\nodchylek", ORANZ), (116, "*D: rychlost\nzměny", ZELENA)):
        o.box(116, y, 92, 38, s, f, v=12); o.li((100, 86), (100, y + 19)); o.ar((100, y + 19), (116, y + 19)); o.li((208, y + 19), (228, y + 19)); o.li((228, y + 19), (228, 86))
    o.ar((228, 86), (240, 86)); o.p.append(f'<circle cx="252" cy="86" r="12" fill="{BILA}" stroke="{INK}" stroke-width="1.2"/>'); o.t(252, 91, "+", b=True, v=14); o.ar((264, 86), (292, 86)); o.t(278, 80, "u", b=True); o.box(292, 68, 58, 36, "soustava", SEDA, v=11.5)
    o.li((350, 86), (366, 86), (366, 176), (66, 176)); o.ar((66, 176), (66, 98)); o.t(220, 170, "měřená hodnota y", v=12); o.ar((366, 86), (378, 86))


@obr("s11-windup", 236)
def _(o):
    """Překmit při windupu a s anti-windupem (vlastní simulace)."""
    def sim(aw):
        """Odsimuluje PI regulátor soustavy 1. řádu s omezením výstupu. aw: zapnutý anti-windup; vrací (y, I)."""
        y = i = 0.0; ys, js = [], []
        for _k in range(330):
            e = 1 - y; v = 2 * e + i; u = max(0, min(1.3, v))
            if not (aw and v != u):
                i += 0.09 * e
            y += 0.02 * (u - y); ys.append(y); js.append(i)
        return ys, js
    o.li((40, 14), (40, 120), (372, 120)); o.li((40, 50), (370, 50), c="#999", d="5 3"); o.t(34, 54, "cíl", "end", v=12)
    o.li((40, 134), (40, 206), (372, 206)); o.t(34, 172, "I", "end", b=True)
    for aw, c in ((0, CERV), (1, TMAVA)):
        ys, js = sim(aw)
        o.li(*[(40 + k, 120 - 70 * v) for k, v in enumerate(ys)], c=c, s=2); o.li(*[(40 + k, 206 - 14 * v) for k, v in enumerate(js)], c=c, s=2)
    o.t(290, 28, "bez ochrany: překmit", c=CERV, v=12); o.t(290, 78, "s anti-windupem", c=TMAVA, v=12); o.t(210, 226, "integrátor při nasycení dál roste (červeně)", v=12)


# ---------- kapitola 12 ----------
@obr("s12-kvantizace", 222)
def _(o):
    """Symetrická a asymetrická kvantizace na int8."""
    for y, s, a, b, l, p, z in ((16, "Symetrická (váhy), Z = 0", "−a", "+a", "−127", "+127", 190), (118, "Asymetrická (aktivace po ReLU), Z = −128", "0", "max", "−128", "+127", 50)):
        o.t(8, y, s, "start", b=True); o.li((50, y + 24), (330, y + 24), s=2, c=TMAVA); o.li((50, y + 62), (330, y + 62), s=2, c=CERV)
        for x, u, v in ((50, a, l), (330, b, p)):
            o.li((x, y + 24), (x, y + 62), d="3 3", s=1); o.t(x, y + 18, u, c=TMAVA, v=12); o.t(x, y + 78, v, c=CERV, v=12)
        if z == 190:
            o.li((z, y + 24), (z, y + 62), d="3 3", s=1); o.t(z, y + 18, "0", c=TMAVA, v=12); o.t(z, y + 78, "0", c=CERV, v=12)
        o.t(356, y + 28, "r", "start", b=True, c=TMAVA); o.t(356, y + 66, "q", "start", b=True, c=CERV)
    o.t(250, 62, "r = S · (q − Z)", v=12); o.t(190, 164, "využije se celý rozsah čísel q", v=12); o.t(190, 216, "S = velikost jednoho kroku", v=12)


@obr("s12-arena", 202)
def _(o):
    """Životnost tenzorů a velikost tensor areny jako špička."""
    x = lambda k: 76 + 72 * k
    for k in range(4):
        o.t(x(k) + 36, 16, f"vrstva {k + 1}", v=12); o.li((x(k), 22), (x(k), 132), c="#bbb", d="3 3", s=1)
    o.li((x(4), 22), (x(4), 132), c="#bbb", d="3 3", s=1)
    for i, (a, b, kb, f) in enumerate(((0, 1, 10, MODRA), (0, 2, 30, ORANZ), (1, 3, 20, ZELENA), (2, 4, 10, RUZOVA), (3, 4, 2, SEDA))):
        o.box(x(a), 26 + 21 * i, 72 * (b - a), 18, f"{kb} kB", f, v=11.5); o.t(70, 39 + 21 * i, "tenzor " + "ABCDE"[i], "end", v=11.5)
    o.t(70, 152, "současně", "end", b=True, v=12)
    for k, s in enumerate((40, 50, 30, 12)):
        o.t(x(k) + 36, 152, f"{s} kB", b=k == 1, c=CERV if k == 1 else INK, v=12)
    o.t(190, 176, "arena = špička 50 kB, ne součet 72 kB", b=True); o.t(190, 194, "(velikosti jsou smyšlený příklad)", v=11.5)


@obr("s12-residual", 206)
def _(o):
    """Inverted residual blok: úzký–široký–úzký se zkratkou."""
    for x, h, s in ((10, 40, "64"), (100, 120, "384"), (222, 120, "384"), (312, 40, "64")):
        o.box(x, 92 - h / 2, 26, h, "", MODRA); o.t(x + 13, 92 + h / 2 + 15, s, v=12)
    for x1, x2, a, b in ((36, 100, "1×1", "expanze"), (126, 222, "3×3", "depthwise"), (248, 312, "1×1", "projekce")):
        o.ar((x1, 92), (x2, 92)); o.t((x1 + x2) / 2, 86, a, b=True, v=12); o.t((x1 + x2) / 2, 108, b, v=11.5)
    o.ar((338, 92), (374, 92)); o.li((23, 72), (23, 16), (356, 16), c=CERV); o.ar((356, 16), (356, 88), c=CERV); o.t(190, 12, "zkratka (přičte vstup)", c=CERV, v=12); o.t(190, 186, "čísla = počet kanálů (příklad pro rozšíření 6×)", v=12); o.t(190, 202, "úzký → široký → úzký", b=True, v=12)


# ---------- kapitola 13 ----------
@obr("s13-preteceni", 236)
def _(o):
    """Přepsání návratové adresy na zásobníku při přetečení pole."""
    for x, nadpis, k in ((14, "normální vstup", (("uložené LR", ORANZ), ("uložené registry", SEDA), ("buf (konec)", MODRA), ("buf (začátek)", MODRA))), (200, "příliš dlouhý vstup", (("adresa útočníka", RUZOVA), ("AAAA", RUZOVA), ("AAAA", RUZOVA), ("AAAA", RUZOVA)))):
        o.t(x + 72, 18, nadpis, b=True)
        for i, (s, f) in enumerate(k):
            o.box(x, 42 + 34 * i, 144, 34, s, f)
    o.t(86, 36, "vyšší adresy", v=11.5); o.t(272, 36, "vyšší adresy", v=11.5); o.ar((358, 176), (358, 46), c=CERV, s=2); o.t(272, 196, "pole se plní nahoru", c=CERV, v=12)
    o.t(190, 216, "POP {…, PC} vezme přepsanou hodnotu", b=True); o.t(190, 232, "a skočí na ni", v=12)


@obr("s13-guard", 206)
def _(o):
    """Guard region MPU pod dnem zásobníku a chráněná oblast klíčů."""
    for y, h, s, f in ((22, 66, "zásobník úlohy", MODRA), (88, 24, "guard: bez přístupu", RUZOVA), (112, 34, "data jiné úlohy", SEDA), (146, 34, "klíče", ORANZ)):
        o.box(20, y, 150, h, s, f)
    o.ar((8, 28), (8, 98), c=CERV, s=2); o.t(95, 14, "vyšší adresy", v=11.5)
    o.t(182, 60, "roste dolů", "start", v=12); o.t(182, 97, "první zápis sem", "start", c=CERV, v=12); o.t(182, 112, "= MemManage fault", "start", c=CERV, b=True, v=12); o.t(182, 132, "zůstanou nepoškozená", "start", v=12); o.t(182, 160, "jen privilegovaný režim,", "start", v=12); o.t(182, 175, "zákaz spouštění (XN)", "start", v=12)
    o.t(190, 200, "regiony hlídá MPU při každém přístupu", v=12)


@obr("s13-canary", 212)
def _(o):
    """Stack canary mezi polem a návratovou adresou."""
    for i, (s, f) in enumerate((("uložené LR", ORANZ), ("canary (náhodná)", ZELENA), ("buf[ ]", MODRA))):
        o.box(24, 28 + 40 * i, 140, 40, s, f)
    o.t(94, 20, "vyšší adresy", v=11.5); o.ar((12, 146), (12, 32), c=CERV, s=2); o.t(94, 166, "přetečení jde nahoru", c=CERV, v=12)
    o.box(196, 28, 176, 34, "před návratem: porovnej"); o.ar((230, 62), (230, 90)); o.ar((340, 62), (340, 90), c=CERV); o.t(224, 80, "sedí", "end", v=12); o.t(334, 80, "změněná", "end", c=CERV, v=12)
    o.box(196, 90, 66, 34, "návrat", ZELENA); o.box(270, 90, 104, 34, "stack_chk_fail", RUZOVA, CERV, v=12)
    o.t(284, 146, "k LR se souvislý zápis", v=12); o.t(284, 161, "dostane jen přes canary", v=12); o.t(190, 200, "kdyby nebyla náhodná, útočník ji do vstupu dopíše", v=12)


@obr("s13-retez-duvery", 190)
def _(o):
    """Řetěz důvěry od ROM k aplikaci."""
    for x, s, f in ((8, "*ROM / OTP\nneměnný kořen", ORANZ), (142, "*bootloader\n+ podpis", MODRA), (276, "*aplikace\n+ podpis", ZELENA)):
        o.box(x, 30, 98, 46, s, f, v=12)
    for x in (106, 240):
        o.ar((x, 53), (x + 36, 53)); o.t(x + 18, 24, "ověří", v=12)
    o.ar((191, 76), (191, 112), c=CERV); o.li((325, 76), (325, 94), (191, 94), c=CERV); o.t(292, 110, "podpis nesedí", c=CERV, v=12); o.box(136, 112, 110, 30, "nespustit", RUZOVA, CERV)
    o.t(190, 164, "každá fáze ověří další, než jí předá řízení", v=12); o.t(190, 181, "kořen už nikdo neověřuje, proto nesmí jít přepsat", v=12)
