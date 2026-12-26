"""Kontrola minutových kartiček json/uc-<předmět>.json podle uc/FORMAT.md.

Spuštění z kořene repa: python tools/kontrola_uc.py NAIO [EPL …]; bez parametrů všechny existující.
Končí kódem 1, když najde chybu.
"""
import collections, json, re, sys
from pathlib import Path

KOREN = Path(__file__).resolve().parent.parent
TYPY = {'vysvetli', 'nakresli', 'vzorec', 'co-kdyz', 'odhad', 'postup', 'chyba'}
LIMITY = {'otazka': 160, 'jadro': 320, 'proc': 220, 'zdroj': 120}
POLE = {'id', 'typ', 'zkouska', 'otazka', 'jadro', 'body', 'proc', 'obrazek', 'zdroj'}


def delka(t):
    """Přibližný počet viditelných znaků: vzorec bez příkazů a závorek. t: text. Vrací int."""
    t = re.sub(r'\\[a-zA-Z]+', 'x', t)
    return len(re.sub(r'[${}^_*\\]', '', t))


def zkontroluj(predmet):
    """Zkontroluje jeden předmět. predmet: zkratka. Vrací (seznam chyb, souhrn jako text)."""
    p = KOREN / 'json' / f'uc-{predmet.lower()}.json'
    d = json.loads(p.read_text(encoding='utf-8'))
    chyby, ids, typy, zk = [], set(), collections.Counter(), set()
    if d.get('predmet') != predmet:
        chyby.append('pole predmet nesedí')
    nazvy = [x['nazev'] for x in d['davky']]
    chyby += [f'dvojí název dávky: {n}' for n, c in collections.Counter(nazvy).items() if c > 1]
    for dv in d['davky']:
        if not 3 <= len(dv['karty']) <= 6:
            chyby.append(f"{dv['nazev']}: {len(dv['karty'])} kartiček, má být 3 až 6")
        for k in dv['karty']:
            kde = f"{dv['nazev']} / {k.get('id')}"
            if not re.fullmatch(r'[a-z0-9-]+', k.get('id', '')) or k['id'] in ids:
                chyby.append(f'{kde}: chybné nebo opakované id')
            ids.add(k.get('id'))
            typy[k.get('typ')] += 1
            if k.get('typ') not in TYPY:
                chyby.append(f"{kde}: neznámý typ {k.get('typ')}")
            if set(k) - POLE:
                chyby.append(f'{kde}: neznámá pole {set(k) - POLE}')
            for pole in ('otazka', 'jadro', 'zdroj'):
                if not k.get(pole):
                    chyby.append(f'{kde}: chybí {pole}')
            for pole, lim in LIMITY.items():
                if delka(k.get(pole, '')) > lim:
                    chyby.append(f'{kde}: {pole} má {delka(k[pole])} znaků, limit {lim}')
            body = k.get('body', [])
            if len(body) > 5 or any(delka(b) > 110 for b in body):
                chyby.append(f'{kde}: body přes limit')
            for t in [k.get(x, '') for x in LIMITY] + body:
                if t.count('$') % 2 or t.count('{') != t.count('}'):
                    chyby.append(f'{kde}: nespárovaný $ nebo závorka: {t[:50]}')
            if k.get('obrazek') and not (KOREN / k['obrazek']).is_file():
                chyby.append(f"{kde}: obrázek neexistuje {k['obrazek']}")
            if predmet == 'EPL' and not k.get('zkouska'):
                chyby.append(f'{kde}: chybí číslo otázky')
            if k.get('zkouska'):
                zk.add(k['zkouska'])
    return chyby, f"{predmet}: {len(d['davky'])} dávek, {len(ids)} kartiček, typy {dict(typy)}, zkouškových otázek {len(zk)}"


def main():
    """Projde zadané předměty a vypíše výsledek. Vrací 0, při chybách 1."""
    sys.stdout.reconfigure(encoding='utf-8')
    seznam = [a.upper() for a in sys.argv[1:]] or sorted(p.stem[3:].upper() for p in (KOREN / 'json').glob('uc-*.json'))
    spatne = 0
    for predmet in seznam:
        chyby, souhrn = zkontroluj(predmet)
        spatne += len(chyby)
        print(souhrn, 'v pořádku' if not chyby else f'{len(chyby)} chyb', *chyby, sep='\n  ')
    return bool(spatne)


if __name__ == '__main__':
    sys.exit(main())
