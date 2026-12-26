"""Kapitoly PDF pro strom ve wiki: json/kapitoly/<KÓD>.json.

Použití (z kořene repa):
    python tools/pdf_kapitoly.py IASA             znovu načte záložky z PDF (část "auto") a vše zkontroluje
    python tools/pdf_kapitoly.py IASA --kontrola  jen zkontroluje, nic nezapíše

Soubor má dvě části; "rucne" má přednost a nástroj ji nikdy nemění:
    { "auto":   { "a.pdf": [[strana, "název", [[strana, "podkapitola"]]]] },
      "rucne":  { "b.pdf": [[1, "Úvod"], [5, "Pásový model", [[7, "Efektivní hmotnost"]]]] } }
strana = pořadí strany v PDF od 1. Prázdný seznam v "rucne" = PDF kapitoly nepotřebuje.
Do "auto" se berou jen skutečné kapitoly; názvy snímků se sloučí a když jich i tak zbude skoro na každou stranu jeden, PDF se přeskočí.
Návratový kód 1 = našla se chyba.
"""
import argparse
import glob
import json
import logging
import os
import re
import sys

import pypdf

KOREN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KODY = {'IASA': 'B2M31IASA', 'NAIO': 'B2M34NAIO', 'ZETA': 'B2M34ZETA', 'EPL': 'B2M34EPL', 'AMP': 'B2M37AMP', 'DPL': 'DPL'}


def zalozky(pdf, uzly, hloubka=1):
    """Převede záložky PDF na kapitoly (nejvýš dvě úrovně).

    pdf: PdfReader; uzly: pdf.outline nebo jeho vnořený seznam; hloubka: aktuální úroveň.
    Vrací: seznam [strana, název] nebo [strana, název, podkapitoly].
    """
    ven = []
    for u in uzly:
        if isinstance(u, list):
            if ven and hloubka < 2:
                deti = zalozky(pdf, u, hloubka + 1)
                if deti:
                    ven[-1].append(deti)
            continue
        s = pdf.get_destination_page_number(u)
        if s is not None and s >= 0:
            ven.append([s + 1, ' '.join(str(u.title).split())])
    return ven


def sluc_snimky(kap):
    """Z názvů snímků PowerPointu udělá kapitoly: zahodí „Snímek 5:“ a sloučí stejné názvy po sobě.

    kap: výstup zalozky(). Vrací: seznam ve stejném tvaru.
    """
    ven = []
    for k in kap:
        nazev = re.sub(r'^(Slide|Snímek|Výchozí oddíl)\s*\d*\s*:?\s*', '', k[1])
        if len(k) == 3:
            ven.append([k[0], nazev or k[1], sluc_snimky(k[2])])
        elif nazev and not (ven and ven[-1][1].lower() == nazev.lower()):
            ven.append([k[0], nazev])
    return ven


def zkontroluj(jmeno, kapitoly, stran, od=1):
    """Zkontroluje tvar, rozsah a pořadí kapitol jednoho PDF.

    jmeno: soubor pro hlášení; kapitoly: seznam kapitol; stran: počet stran PDF; od: nejnižší povolená strana.
    Vrací: seznam chyb.
    """
    chyby = []
    for k in kapitoly:
        if not (isinstance(k, list) and len(k) in (2, 3) and isinstance(k[0], int) and isinstance(k[1], str) and k[1].strip()):
            chyby.append(f'{jmeno}: špatný tvar {k!r}')
            continue
        if not od <= k[0] <= stran:
            chyby.append(f'{jmeno}: „{k[1]}“ má stranu {k[0]}, čekám {od}–{stran}')
        else:
            od = k[0]
        if len(k) == 3:
            chyby += zkontroluj(jmeno, k[2], stran, od)
    return chyby


def main():
    """Zpracuje jeden předmět a vypíše stav. Vrací: návratový kód 0 nebo 1."""
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('predmet', choices=KODY)
    a.add_argument('--kontrola', action='store_true')
    o = a.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    logging.disable(logging.CRITICAL)
    os.chdir(KOREN)
    cil = f'json/kapitoly/{KODY[o.predmet]}.json'
    data = json.load(open(cil, encoding='utf-8')) if os.path.exists(cil) else {}
    rucne, auto, chyby, chybi, stran = data.get('rucne', {}), {}, [], [], {}
    for f in sorted(glob.glob(f'magistr/{KODY[o.predmet]}/pdf/*.pdf')):
        jmeno, pdf = os.path.basename(f), pypdf.PdfReader(f)
        stran[jmeno] = len(pdf.pages)
        if jmeno in rucne:
            continue
        kap = sluc_snimky(zalozky(pdf, pdf.outline))
        if len(kap) > 1 and len(kap) < 0.7 * len(pdf.pages):
            auto[jmeno] = kap
        elif len(pdf.pages) > 3:
            chybi.append(f'{jmeno} ({len(pdf.pages)} stran)')
    for jmeno, kap in {**auto, **rucne}.items():
        chyby += zkontroluj(jmeno, kap, stran[jmeno]) if jmeno in stran else [f'{jmeno}: PDF neexistuje']
    if o.kontrola and auto != data.get('auto', {}):
        chyby.append('část "auto" neodpovídá PDF, spusť nástroj bez --kontrola')
    if not o.kontrola:
        radky = [json.dumps(c, ensure_ascii=False) + ': {\n' + ',\n'.join(f'{json.dumps(j, ensure_ascii=False)}: {json.dumps(k, ensure_ascii=False)}' for j, k in d.items()) + '\n}'
                 for c, d in (('auto', auto), ('rucne', rucne))]
        os.makedirs(os.path.dirname(cil), exist_ok=True)
        with open(cil, 'w', encoding='utf-8', newline='\n') as f:
            f.write('{\n' + ',\n'.join(radky) + '\n}\n')
    for nazev, s in (('CHYBY', chyby), ('BEZ KAPITOL', chybi)):
        print(f'{nazev}: {len(s)}' + ''.join(f'\n  {x}' for x in s))
    print(f'{o.predmet}: automaticky {len(auto)}, ručně {len(rucne)}')
    return 1 if chyby else 0


if __name__ == '__main__':
    sys.exit(main())
