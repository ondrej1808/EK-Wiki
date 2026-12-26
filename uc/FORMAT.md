# Minutové kartičky pro appku EK Učení

Soubor `json/uc-<předmět>.json` (malými písmeny: `naio`, `amp`, `epl`, `iasa`, `zeta`). Když existuje, appka `uc/` ho použije místo kartiček `magistr-*.json`.

**Pravidlo:** jedna kartička = jedna myšlenka, kterou jde za minutu přečíst, pochopit a pak říct z hlavy. Delší otázku rozděl na víc kartiček za sebou.

```json
{
  "predmet": "IASA",
  "davky": [
    { "nazev": "Wilsonovo zrcadlo", "karty": [
      { "id": "wilson-schema", "typ": "nakresli", "zkouska": "10",
        "otazka": "Nakresli Wilsonovo zrcadlo s bipolárními tranzistory.",
        "jadro": "Tři tranzistory: T1 a T2 tvoří zrcadlo, T3 je v sérii s výstupem.",
        "body": ["T2 je zapojený jako dioda", "báze T3 vede na kolektor T1"],
        "proc": "T3 zavádí zpětnou vazbu, proto má zrcadlo velký výstupní odpor.",
        "obrazek": "magistr/B2M31IASA/img/x.svg",
        "zdroj": "IAS-P2_CM.pdf, s. 7" } ] } ]
}
```

| Pole | Povinné | Limit | Význam |
|---|---|---|---|
| `id` | ano | jedinečné, `a-z0-9-` | **neměnit**, drží se na něm postup uživatele |
| `typ` | ano | viz níže | podle něj appka vyzve k odpovědi |
| `zkouska` | ne | | číslo otázky ze zkouškového seznamu, u EPL povinné |
| `otazka` | ano | 160 znaků | konkrétní úkol, bez odpovědi |
| `jadro` | ano | 320 znaků | co přesně napsat do testu |
| `body` | ne | 5 položek po 110 znacích | kontrolní seznam nebo kroky |
| `proc` | ne | 220 znaků | fyzikální důvod, bez metafor |
| `obrazek` | ne | | existující soubor, cesta od kořene repa |
| `zdroj` | ano | 120 znaků | přednáška a strana, jinak `Mimo podklady` |

Typy: `vysvetli`, `nakresli`, `vzorec`, `co-kdyz`, `odhad`, `postup`, `chyba`.

Dávka má 3 až 6 kartiček a jedno téma. Dávky řaď podle důležitosti u zkoušky. Vzorce piš do `$…$`, tučné `**…**`.

Kontrola: `python tools/kontrola_uc.py NAIO`
