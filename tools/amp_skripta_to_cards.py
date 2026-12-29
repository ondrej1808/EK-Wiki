"""Vygeneruje json/magistr-amp-skripta.json: 381 kontrolních otázek ze skript AMP po kapitolách.

Zdroj: magistr/B2M37AMP/skripta-*.md (blok „⚡ Rychlá odpověď“ = odpověď, první obrázek otázky = obrázek kartičky)
a tools/amp_zneni_otazek.json (plné znění otázek z PDF skript, klíč oddíl/číslo, např. 1.3/3).
Po změně skripta-*.md spustit znovu: python tools/amp_skripta_to_cards.py
"""
import html
import json
import re
from pathlib import Path

KOREN = Path(__file__).resolve().parent.parent
CIL = KOREN / "json" / "magistr-amp-skripta.json"
ZNENI = KOREN / "tools" / "amp_zneni_otazek.json"
OBRAZEK = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)(?:\n+\*Vlastní obrázek[^\n]*)?")
CITACE = re.compile(r"\[\[(\d+), ([^\]]+)\]\]\(((?:pdfviewer\.html\?|https?://)[^)\s]+)\)")


def kod(text):
    """Vrátí text kódu bezpečný pro HTML kartičky (bez **tučného** a vzorců).

    text: obsah mezi zpětnými apostrofy; vrací řetězec s HTML entitami.
    """
    return html.escape(text, quote=False).replace("*", "&#42;").replace("$", "&#36;")


def na_html(text):
    """Převede markdown rychlé odpovědi na zápis kartiček (bez citací).

    text: markdown bez značek citace '>'; vrací text, kde **tučně** a nové řádky řeší script.js.
    """
    schovane = []

    def schovej(kus):
        """Odloží hotové HTML a vrátí zástupný znak. kus: HTML řetězec."""
        schovane.append(kus)
        return f"\x00{len(schovane) - 1}\x00"

    text = re.sub(r"```\w*\n(.*?)\n```", lambda m: schovej(f"<pre>{kod(m[1])}</pre>"), text, flags=re.S)
    text = re.sub(r"`([^`\n]+)`", lambda m: schovej(f"<code>{kod(m[1])}</code>"), text)
    # citace jdou do zvláštní části Zdroj; s nimi i čárky mezi nimi a mezera před tečkou
    text = re.sub(r"[ \t]*" + CITACE.pattern + r"(?:,[ \t]*" + CITACE.pattern + ")*", "", text)
    text = text.replace(" podle**]*", "]*")  # „*[vlastní výpočet podle* [[…]]*]*“ už citaci nemá
    text = html.escape(text, quote=False)
    text = re.sub(r"^- ", "• ", text, flags=re.M)
    text = re.sub(r"(?<![*\w])\*([^*\n]+)\*(?!\*)", r"<i>\1</i>", text)
    text = re.sub(r"\n{2,}", "\n", text).strip()
    return re.sub(r"\x00(\d+)\x00", lambda m: schovane[int(m[1])], text)


def zdroje(text):
    """Vypíše použité citace jako odkazy do PDF, každou jednou.

    text: markdown odpovědi; vrací řádek '[[1] s. 2](…)' ve tvaru, který umí script.js.
    """
    def jmeno(cislo, url):
        """Vrátí název zdroje: Skripta, Přednáška N, jinak číslo z literatury. cislo: str, url: odkaz."""
        prednaska = re.search(r"amp-lec(\d+)", url)
        if prednaska:
            return f"Přednáška {int(prednaska[1])}"
        return "Skripta" if cislo == "1" else f"Literatura [{cislo}]".translate({91: None, 93: None})

    videt = dict.fromkeys(CITACE.findall(text))
    return ", ".join(f"[{jmeno(c, u)}, {s}]({u})" for c, s, u in videt)


def main():
    """Projde kapitoly skript a zapíše sadu; vypíše počty. Nevrací nic, chybějící odpověď nebo znění = výjimka."""
    zneni = json.loads(ZNENI.read_text(encoding="utf8"))
    otazky, pocty = [], []
    for soubor in sorted((KOREN / "magistr" / "B2M37AMP").glob("skripta-*.md")):
        text = soubor.read_text(encoding="utf8")
        cislo, nazev = re.search(r"^# Skripta (\d+): (.+)$", text, re.M).groups()
        kapitola, oddil, zacatek = f"{cislo}. {nazev.strip()}", None, len(otazky)
        for blok in re.split(r"^(?=#{2,3} )", text, flags=re.M)[1:]:
            nadpis, _, telo = blok.partition("\n")
            if nadpis.startswith("## "):
                oddil = nadpis[3:].strip()
                continue
            odpoved = re.search(r"^> \*\*⚡.*\n((?:>.*\n?)*)", telo, re.M)
            if not odpoved:
                raise ValueError(f"{soubor.name}: bez rychlé odpovědi: {nadpis}")
            md = re.sub(r"^> ?", "", odpoved[1], flags=re.M)
            obrazek = OBRAZEK.search(md) or OBRAZEK.search(telo)
            md = OBRAZEK.sub("", md)
            casti = [{"title": "⚡ Rychlá odpověď", "text": na_html(md)}]
            if obrazek:
                casti[0]["image"] = {"src": obrazek[2], "caption": obrazek[1]}
            if CITACE.search(md):
                casti.append({"title": "📖 Zdroj", "text": zdroje(md)})
            otazky.append({
                "type": "open",
                "question": na_html(zneni.pop(f"{oddil.split()[0]}/{re.match(r'### (\d+)', nadpis)[1]}")),
                "subsetPath": ["AMP", kapitola, oddil],
                "answer_parts": casti,
            })
        pocty.append(f"{kapitola}: {len(otazky) - zacatek}")
    if zneni:
        raise ValueError(f"znění bez kartičky: {list(zneni)}")
    CIL.write_text(json.dumps({"title": "AMP – kontrolní otázky ze skript", "questions": otazky},
                              ensure_ascii=False, indent=1) + "\n", encoding="utf8", newline="\n")
    print("\n".join(pocty), f"\ncelkem {len(otazky)}")


if __name__ == "__main__":
    main()
