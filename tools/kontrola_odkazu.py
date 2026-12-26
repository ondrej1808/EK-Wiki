"""Kontrola citací a odkazů magisterských předmětů na wiki.

Použití (z kořene repa):
    python tools/kontrola_odkazu.py ZETA                 rychlá kontrola bez prohlížeče
    python tools/kontrola_odkazu.py ZETA --prohlizec     navíc otevře každý odkaz na PDF v Chromu a ověří stranu
    python tools/kontrola_odkazu.py ZETA --prohlizec --cast 1/3    jen třetina cílů, části jdou spustit souběžně
    python tools/kontrola_odkazu.py ZETA --vypis X.tsv   tabulka: kde se cituje, text odkazu, začátek textu cílové strany

Skript pozná rozbitý odkaz a chybnou stranu. Jestli strana opravdu dokládá dané tvrzení,
musí posoudit člověk nebo agent podle výpisu --vypis.
Návratový kód 1 = našla se chyba.
"""
import argparse
import functools
import glob
import http.server
import json
import os
import re
import subprocess
import sys
import threading
import urllib.request
from urllib.parse import parse_qs, quote, unquote, urlsplit

KOREN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KODY = {'IASA': 'B2M31IASA', 'NAIO': 'B2M34NAIO', 'ZETA': 'B2M34ZETA', 'EPL': 'B2M34EPL', 'AMP': 'B2M37AMP'}
POSUN = {'amp-skripta-2026.pdf': 5}   # tištěné číslo strany + posun = strana v PDF
ODKAZ = re.compile(r'(!?)\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\(([^)\s]+)\)|<(?:a|iframe|img|audio|video|source)\b[^>]*?(?:href|src)="([^"]+)"')


def texty(predmet):
    """Projde poznámky a kartičky předmětu.

    predmet: zkratka z KODY.
    Vrací: generátor dvojic (místo, text); místo = soubor › nadpis nebo soubor › pořadí v JSON.
    """
    for f in sorted(glob.glob(f'magistr/{KODY[predmet]}/*.md')):
        jmeno, nadpis, kus, kod = os.path.basename(f), '(úvod)', [], False
        for radek in open(f, encoding='utf-8'):
            kod ^= radek.lstrip().startswith('```')
            if not kod and re.match(r'#{1,3} ', radek):
                yield f'{jmeno} › {nadpis}', ''.join(kus)
                nadpis, kus = radek.strip('# \n'), []
            elif not kod:
                kus.append(radek)
        yield f'{jmeno} › {nadpis}', ''.join(kus)
    p = predmet.lower()
    for f in sorted(glob.glob(f'json/magistr-{p}*.json') + glob.glob(f'json/uc-{p}.json')):
        for cesta, s in retezce(json.load(open(f, encoding='utf-8'))):
            yield f'{os.path.basename(f)} › {cesta}', s


def retezce(x, cesta=''):
    """Najde všechny řetězce v JSON.

    x: načtený JSON; cesta: dosavadní cesta (pro hlášení).
    Vrací: generátor dvojic (cesta, řetězec).
    """
    if isinstance(x, str):
        yield cesta, x
    elif isinstance(x, (list, dict)):
        for k, v in (x.items() if isinstance(x, dict) else enumerate(x)):
            yield from retezce(v, f'{cesta}/{k}')


@functools.lru_cache(None)
def strany(soubor):
    """Vytáhne text PDF po stranách (pdftotext).

    soubor: cesta od kořene repa. Vrací: seznam textů, délka = počet stran.
    """
    r = subprocess.run(['pdftotext', '-enc', 'UTF-8', soubor, '-'], capture_output=True, check=True)
    return r.stdout.decode('utf-8', 'replace').split('\f')[:-1]


def rozeber(url):
    """Rozloží odkaz na PDF ve wiki.

    url: odkaz. Vrací: (cesta k PDF, strana nebo None), pro jiný odkaz None.
    """
    u = urlsplit(url.replace('&amp;', '&'))
    if u.scheme or not re.search(r'\.pdf', url, re.I):
        return None
    if u.path == 'pdfviewer.html':
        q = parse_qs(u.query)
        cesta, s = q.get('file', [''])[0], q.get('page', [None])[0]
    else:
        m = re.search(r'page=(\d+)', u.fragment)
        cesta, s = unquote(u.path), m and m.group(1)
    return cesta, int(s) if s and s.isdigit() else None


def zkontroluj(predmet, v_gitu):
    """Zkontroluje všechny odkazy předmětu bez prohlížeče.

    predmet: zkratka; v_gitu: množina souborů v repu (rozlišuje velikost písmen jako GitHub Pages).
    Vrací: (chyby, upozornění, odkazy na PDF [(místo, text, soubor, strana)], vnější adresy {url: místo}).
    """
    chyby, pozor, pdf, venku = [], [], [], {}
    for misto, text in texty(predmet):
        nalezene = 0
        for m in ODKAZ.finditer(text):
            popis, url = m.group(2) or '', m.group(3) or m.group(4)
            r = rozeber(url)
            if r:
                nalezene += 1
                soubor, s = r
                if soubor not in v_gitu:
                    chyby.append(f'{misto}: soubor neexistuje: {url}')
                    continue
                n = len(strany(soubor))
                if s is None:
                    pozor.append(f'{misto}: odkaz bez strany: [{popis}] {soubor}')
                elif not 1 <= s <= n:
                    chyby.append(f'{misto}: strana {s} mimo rozsah 1–{n}: {soubor}')
                else:
                    pdf.append((misto, popis, soubor, s))
                    c = re.search(r'(?:\bs\.|\bstr\.|\bsn\.)\s*(\d+)|^\s*(\d+)\s*(?:[–-]\s*\d+\s*)?$', popis.replace('`', ''))
                    if c and int(c.group(1) or c.group(2)) + POSUN.get(os.path.basename(soubor), 0) != s:
                        chyby.append(f'{misto}: text říká {c.group(1) or c.group(2)}, odkaz vede na {s}: [{popis}] {soubor}')
            elif url.startswith('#doc='):
                cil = unquote(url[5:]).split('|')[-1].split('#')[0]
                if cil not in v_gitu:
                    chyby.append(f'{misto}: poznámka neexistuje: {url}')
            elif url.startswith('http'):
                venku.setdefault(url, misto)
                if 'moodle.fel' in url:
                    pozor.append(f'{misto}: odkaz na Moodle (jen po přihlášení): {url}')
            elif not url.startswith(('#', 'mailto:', 'data:', '$')):
                if unquote(urlsplit(url).path) not in v_gitu:
                    chyby.append(f'{misto}: soubor neexistuje: {url}')
        if '.md › ' in misto:
            pozor += bez_zdroje(misto, text)
        if '.md › ' in misto and len(text) > 400 and not nalezene:
            pozor.append(f'{misto}: oddíl bez odkazu na podklady')
    return chyby, pozor, pdf, venku


def bez_zdroje(misto, text):
    """Najde schémata a vzorce, od kterých nevede odkaz na stranu podkladů.

    Obrázek musí mít odkaz na PDF nejdál ve dvou neprázdných řádcích pod sebou,
    samostatný vzorec ($$…$$) aspoň jednou ve stejném oddílu.
    misto: soubor › nadpis; text: obsah oddílu. Vrací: seznam upozornění.
    """
    def ma_odkaz(t):
        """Je v textu t odkaz na konkrétní stranu PDF? Vrací bool."""
        return any((r := rozeber(m.group(3) or m.group(4))) and r[1] for m in ODKAZ.finditer(t))
    zle, radky = [], [r for r in text.split('\n') if r.strip(' >')]
    for i, r in enumerate(radky):
        for m in re.finditer(r'!\[([^\]]*)\]\(([^)\s]+)\)|<img\b[^>]*?src="([^"]+)"', r):
            if not ma_odkaz('\n'.join(radky[i:i + 3])):
                zle.append(f'{misto}: SCHÉMA bez zdroje: {os.path.basename(m.group(2) or m.group(3))}')
    if '$$' in text and not ma_odkaz(text):
        zle.append(f'{misto}: VZOREC bez zdroje ({text.count("$$") // 2}×)')
    return zle


def over_vnejsi(venku):
    """Zkusí stáhnout vnější odkazy (kromě Moodlu).

    venku: {url: místo}. Vrací: seznam upozornění; web může roboty odmítat, proto to není chyba.
    """
    zle = []

    def zkus(url, misto):
        """Ověří jednu adresu a případně zapíše upozornění do zle. Vrací None."""
        try:
            urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=15).close()
        except Exception as e:  # jakékoli selhání jen hlásíme
            zle.append(f'{misto}: vnější odkaz neodpovídá ({e}): {url}')
    vlakna = [threading.Thread(target=zkus, args=x) for x in venku.items() if 'moodle.fel' not in x[0]]
    [v.start() for v in vlakna]
    [v.join() for v in vlakna]
    return zle


def over_v_prohlizeci(pdf, cast=(1, 1)):
    """Otevře každý cíl v pdfviewer.html v Chromu a porovná stranu, kterou prohlížeč ukáže.

    pdf: odkazy ze zkontroluj(); cast: (k, n) = ověřit jen k-tou z n částí, části jdou spustit souběžně.
    Vrací: (počet ověřených cílů, seznam chyb).
    """
    from playwright.sync_api import sync_playwright

    class Tichy(http.server.SimpleHTTPRequestHandler):
        """Místní server bez výpisu požadavků."""

        def log_message(self, *a):
            """Nic nevypisuje. a: parametry hlášení. Vrací None."""
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Tichy, directory=KOREN))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    cile, chyby = sorted({(f, s) for _, _, f, s in pdf}), []
    k, n = cast
    cile = cile[len(cile) * (k - 1) // n:len(cile) * k // n]   # souvislý úsek = stejná PDF z mezipaměti
    try:
        with sync_playwright() as pw:
            b = pw.chromium.launch(channel='chrome')
            kontext = b.new_context()   # společná mezipaměť, PDF se stahuje jednou
            karty = [kontext.new_page() for _ in range(6)]
            for i in range(0, len(cile), 6):
                davka = list(zip(karty, cile[i:i + 6]))
                for p, (f, s) in davka:
                    p.goto(f'http://127.0.0.1:{srv.server_port}/pdfviewer.html?file={quote(f)}&page={s}', wait_until='commit')
                for p, (f, s) in davka:
                    try:
                        # čeká na vykreslenou stranu, která je opravdu ve výřezu okna
                        p.wait_for_function('''s => { const e = document.querySelector(`.page[data-page-number="${s}"]`);
                            if (!e || !e.querySelector('canvas') || +document.getElementById('pageNum').value !== s) return false;
                            const r = e.getBoundingClientRect(); return r.top < innerHeight / 2 && r.bottom > 60; }''', arg=s, timeout=20000)
                    except Exception:
                        chyby.append(f'prohlížeč neukázal stranu {s}: {f} (ukazuje {p.evaluate("(document.getElementById(`pageNum`)||{}).value")})')
            b.close()
    finally:
        srv.shutdown()
    return len(cile), chyby


def main():
    """Zpracuje parametry a vypíše výsledek. Vrací: návratový kód 0 nebo 1."""
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('predmet', choices=KODY)
    a.add_argument('--prohlizec', action='store_true')
    a.add_argument('--vypis', metavar='SOUBOR')
    a.add_argument('--cast', default='1/1', metavar='K/N', help='s --prohlizec: jen K-tá z N částí')
    o = a.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    vypis = o.vypis and os.path.abspath(o.vypis)
    os.chdir(KOREN)
    v_gitu = set(subprocess.run(['git', '-c', 'core.quotepath=false', 'ls-files', '-co', '--exclude-standard'],
                                capture_output=True, check=True).stdout.decode('utf-8').split('\n'))
    chyby, pozor, pdf, venku = zkontroluj(o.predmet, v_gitu)
    pozor += over_vnejsi(venku)
    if vypis:
        with open(vypis, 'w', encoding='utf-8') as f:
            f.write('místo\ttext odkazu\tPDF\tstrana\tzačátek cílové strany\n')
            for misto, popis, soubor, s in pdf:
                f.write('\t'.join([misto, popis, os.path.basename(soubor), str(s), ' '.join(strany(soubor)[s - 1].split())[:300]]) + '\n')
    if o.prohlizec:
        n, zle = over_v_prohlizeci(pdf, tuple(map(int, o.cast.split('/'))))
        chyby += zle
        print(f'v Chromu otevřeno {n} různých cílů, chyb {len(zle)}')
    for nazev, seznam in (('CHYBY', chyby), ('UPOZORNĚNÍ', pozor)):
        print(f'{nazev}: {len(seznam)}')
        print(''.join(f'  {x}\n' for x in seznam), end='')
    print(f'{o.predmet}: odkazů na stranu PDF {len(pdf)}, vnějších {len(venku)}')
    return 1 if chyby else 0


if __name__ == '__main__':
    sys.exit(main())
