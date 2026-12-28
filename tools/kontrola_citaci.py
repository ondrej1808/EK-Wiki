"""Kontrola číselných citací (ČSN ISO 690) v magisterských poznámkách.

Použití (z kořene repa):
    python tools/kontrola_citaci.py IASA                       všechny poznámky předmětu
    python tools/kontrola_citaci.py IASA 27b                   jen soubory, které začínají na 27b
    python tools/kontrola_citaci.py IASA 27b "21."             jen oddíl, jehož nadpis začíná na 21.

Pravidla:
    [[1, s. 8]](adresa) u každého tvrzení; číslo je z magistr/<KÓD>/literatura.md a odkaz vede na tentýž zdroj.
    Tvrzení bez zdroje nese značku [vlastní …] nebo [mimo podklady …].
    Oddíl končí částí **Zdroje k otázce** (v teorii **Zdroje ke kapitole**) se všemi použitými zdroji a stranami.
Skript nepozná, jestli strana tvrzení opravdu dokládá. Návratový kód 1 = našel chybu.
"""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kontrola_odkazu import KODY, KOREN, rozeber  # noqa: E402

CITACE = re.compile(r'\[\[(\d+)(?:, (?:s|kap|obr|tab|sl)\. ?([^\]]+))?\]\]\(([^)\s]+)\)')
ZNACKA = re.compile(r'\[[^\]]*(?:vlastní|mimo podklady)', re.I)
ZDROJE = re.compile(r'^\*\*Zdroje (?:k otázce|ke kapitole)\*\*', re.M)
BEZ_CITACE = ('literatura.md', 'autorska-prava.md')


def zaklad(url):
    """Adresa dokumentu bez strany, aby šly porovnat dva odkazy. url: odkaz. Vrací text."""
    r = rozeber(url)
    return r[0] if r else re.sub(r'[#?].*', '', url)


def literatura(kod):
    """Načte seznam literatury.

    kod: kód předmětu. Vrací: {číslo: (záznam, množina adres dokumentu)}; prázdný slovník, když soubor chybí.
    """
    f = f'magistr/{kod}/literatura.md'
    if not os.path.exists(f):
        return {}
    ven = {}
    for m in re.finditer(r'^\[(\d+)\] (.+)$', open(f, encoding='utf-8').read(), re.M):
        ven[int(m[1])] = m[2], {zaklad(u) for u in re.findall(r'\]\(([^)\s]+)\)', m[2])}
    return ven


def bloky(text):
    """Rozdělí oddíl na tvrzení: odstavce, odrážky, tabulky, vzorce a obrázky.

    text: obsah oddílu bez části Zdroje. Vrací: seznam (druh, text); druh = text | tabulka | vzorec | obrazek.
    """
    ven = []
    text = re.sub(r'```.*?```', '', text, flags=re.S)
    text = re.sub(r'^>[ \t]?', '', text, flags=re.M)
    text = re.sub(r'\$\$.*?\$\$', lambda m: '\n\n' + re.sub(r'\n\s*\n', '\n', m[0]) + '\n\n', text, flags=re.S)
    for odst in re.split(r'\n\s*\n', text):
        odst = odst.strip()
        if not odst or re.match(r'#|---|\*\*Znění|Znění', odst):
            continue
        if odst.startswith('$$'):
            ven.append(('vzorec', odst))
        elif re.match(r'!\[|<img|<iframe', odst):
            ven.append(('obrazek', odst))
        elif odst.startswith('|'):
            ven.append(('tabulka', odst))
        else:
            ven += [('text', x) for x in re.split(r'\n(?=\s*(?:[-*]|\d+\.) )', odst)]
    return ven


def bez_citace(text):
    """Najde tvrzení, která nemají citaci ani značku vlastní/mimo podklady.

    text: obsah oddílu bez části Zdroje. Vzorci, tabulce a obrázku stačí citace v sousedním bloku.
    Vrací: seznam začátků takových tvrzení.
    """
    b = bloky(text)
    ma = [bool(CITACE.search(t) or ZNACKA.search(t)) for _, t in b]
    zle = []
    for i, (druh, t) in enumerate(b):
        cisty = re.sub(r'[*_`>#\s]|\[([^\]]*)\]\([^)]*\)', ' ', t).strip()
        if ma[i] or druh == 'text' and (len(cisty) < 45 or cisty.endswith(':') and len(cisty) < 160):
            continue
        if druh != 'text' and any(ma[max(0, i - 1):i + 2]):
            continue
        zle.append(f'{druh}: {" ".join(t.split())[:110]}')
    return zle


def oddil(misto, text, lit):
    """Zkontroluje jeden oddíl (otázku nebo kapitolu ##).

    misto: soubor › nadpis; text: obsah; lit: výstup literatura().
    Vrací: (chyby, tvrzení bez citace, počet citací).
    """
    chyby = []
    casti = ZDROJE.split(text, maxsplit=1)
    telo, konec = casti[0], casti[1] if len(casti) == 2 else ''
    v_tele, v_konci = set(), set()
    for kde, kam in ((telo, v_tele), (konec, v_konci)):
        for m in CITACE.finditer(kde):
            n = int(m[1])
            kam.add((n, (m[2] or '').strip()))
            if n not in lit:
                chyby.append(f'{misto}: [{n}] není v literatura.md')
            elif lit[n][1] and zaklad(m[3]) not in lit[n][1]:
                chyby.append(f'{misto}: [{n}, s. {m[2]}] vede na jiný dokument: {m[3]}')
    if v_tele and not konec:
        chyby.append(f'{misto}: chybí část Zdroje k otázce / Zdroje ke kapitole')
    elif konec:
        chyby += [f'{misto}: [{n}, s. {s}] je v textu, ale ne v části Zdroje' for n, s in sorted(v_tele - v_konci)]
        chyby += [f'{misto}: [{n}, s. {s}] je v části Zdroje, ale ne v textu' for n, s in sorted(v_konci - v_tele)]
    return chyby, [f'{misto}: {x}' for x in bez_citace(telo)], len(v_tele)


def pododdily(telo):
    """Rozdělí oddíl po otázkách ###, když má víc částí Zdroje; jinak ho nechá vcelku.

    telo: obsah oddílu ##. Vrací: seznam (nadpis ### nebo '', obsah).
    """
    if len(ZDROJE.findall(telo)) < 2:
        return [('', telo)]
    casti = re.split(r'^### (.+)$', telo, flags=re.M)
    return [('', casti[0])] + list(zip(casti[1::2], casti[2::2]))


def main():
    """Zpracuje parametry a vypíše výsledek. Vrací: návratový kód 0 nebo 1."""
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) < 2 or sys.argv[1] not in KODY:
        print(__doc__)
        return 1
    predmet, soubor, nadpis = (sys.argv[1:] + ['', ''])[:3]
    os.chdir(KOREN)
    lit = literatura(KODY[predmet])
    chyby, bez, pocet, oddilu = [] if lit else ['chybí literatura.md'], [], 0, 0
    for f in sorted(glob.glob(f'magistr/{KODY[predmet]}/{soubor}*.md')):
        jmeno = os.path.basename(f)
        if jmeno in BEZ_CITACE:
            continue
        text = open(f, encoding='utf-8').read()
        hranice = [m.start() for m in re.finditer(r'^## ', text, re.M)] + [len(text)]
        for a, b in zip(hranice, hranice[1:]):
            hlavicka, _, telo = text[a + 3:b].partition('\n')
            if not hlavicka.startswith(nadpis):
                continue
            for podnadpis, cast in pododdily(telo):
                c, z, n = oddil(f'{jmeno} › {(podnadpis or hlavicka).strip()[:60]}', cast, lit)
                chyby, bez, pocet, oddilu = chyby + c, bez + z, pocet + n, oddilu + 1
    for nazev, s in (('CHYBY', chyby), ('TVRZENÍ BEZ CITACE', bez)):
        print(f'{nazev}: {len(s)}' + ''.join(f'\n  {x}' for x in s))
    print(f'{predmet}: oddílů {oddilu}, různých citací {pocet}, zdrojů v literatuře {len(lit)}')
    return 1 if chyby or bez else 0


if __name__ == '__main__':
    sys.exit(main())
