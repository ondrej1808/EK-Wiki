# 02 Certifikace, CE, EMC, RoHS a ISO

> [!important] Co musíš umět
>
> **Povinnosti výrobce** před uvedením na trh, obsah **prohlášení o shodě**, rozdíl EMI × EMS, co zkouší řada **EN 61000-4-x**, kritéria A/B/C, co je RoHS, ISO 9001 a ISO 14001.

> **⚡ Rychlá odpověď**
>
> - **Povinnosti výrobce:** technická dokumentace, **prohlášení o shodě**, označení **CE**, identifikace výrobku a výrobce, prokázat shodu dozoru (ČOI), uchovat doklady **10 let**, sjednat nápravu nebo stažení.
> - **CE** = výrobek splňuje předpisy, které se na něj vztahují. Odpovídá výrobce, ne zkušebna; není to značka kvality.
> - **Prohlášení o shodě:** výrobce, výrobek, popis a určení, způsob posouzení, předpisy a normy, zkušební protokol, potvrzení bezpečnosti, datum a místo.
> - **EMC = EMI** (kolik ruším) **+ EMS** (kolik vydržím). Mez odolnosti je vyšší než mez rušení.
> - **EN 61000-4-x:** 2 ESD, 3 vyzařované VF pole, 4 burst, 5 surge, 6 VF po vedení, 8 magnetické pole sítě, 11 poklesy a výpadky.
> - **Burst** 5/50 ns opakovaně, malá energie; **surge** 1,2/50 µs, velká energie.
> - **Kritéria (mimo podklady):** A bez zhoršení, B zhoršení se samo obnoví, C nutný zásah obsluhy nebo restart.
> - **RoHS:** Pb, Hg, Cd, Cr(VI), PBB, PBDE. **ISO 9001** kvalita, **ISO 14001** životní prostředí (certifikuje se firma, ne výrobek).

Zdroj: [02_ZET_certifikace.pdf, slidy 3–40](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=3). Meze rušení: `Power_Seminar_2015EN.pdf`, čísla natištěná na slidech 5, 11 a 12.

## Pojmy a povinnosti (02/4–10)

- **Uvedení na trh** = první dodání výrobku v rámci obchodní činnosti.
- **CE** říká, že výrobek splňuje požadavky předpisů, které se na něj vztahují. Není to značka kvality.

| Výrobce musí (02/6) | Poznámka |
|---|---|
| mít technickou dokumentaci | schémata, výkresy, rizika, protokoly |
| vydat **prohlášení o shodě** | podepisuje výrobce, ne zkušebna |
| umístit **označení CE** (a energetický štítek, je-li potřeba) | |
| identifikovat výrobek a výrobce | typ, adresa |
| prokázat shodu na žádost dozoru | dozor: ČOI |
| uchovat doklady **10 let** | |
| sjednat nápravu nebo stažení | když výrobek není ve shodě |

**Prohlášení o shodě obsahuje (02/16):** výrobce · výrobek · popis a určení · způsob posouzení · použité předpisy a normy · zkušební protokol · potvrzení bezpečnosti · datum a místo.

**Pokuty (02/9):** do 20 mil. Kč za neoprávněné CE, do 1 mil. Kč za neoprávněné šíření norem.

> [!warning] Mimo podklady: slidy jsou právně zastaralé
>
> Slidy citují zákon 22/1997 Sb., NV 17/2003 (LVD) a NV 616/2006 (EMC). Dnes platí pro posuzování shody hlavně zákon **90/2016 Sb.**, pro bezpečnost NV **118/2016** (LVD 2014/35/EU) a pro EMC NV **117/2016** (EMC 2014/30/EU). Slide 6 počítá 10 let od uvedení na trh, slide 9 od ukončení výroby. V testu napiš „10 let“ a předpis cituj podle přednášky, s poznámkou o nástupci.

## EMC (02/12–18)

| Pojem | Význam |
|---|---|
| **EMC** | zařízení ve svém prostředí funguje a samo neruší ostatní |
| **EMI** (vyzařování, emise) | kolik ruší: po vedení i do prostoru |
| **EMS** (odolnost, imunita) | co vydrží zvenku |
| mez rušení | nejvyšší dovolené vyzařování |
| mez odolnosti | úroveň, kterou musí vydržet; je vyšší než mez rušení (rezerva) |

| Norma | Co řeší |
|---|---|
| EN 50081-1 / -2 | emise: obytné a lehký průmysl / průmysl |
| EN 50082-1 / -2 | odolnost: obytné a lehký průmysl / průmysl |
| EN 55022 | emise zařízení informační techniky |
| EN 55011 | emise průmyslových, vědeckých a lékařských zařízení |
| EN 55015 | emise svítidel |

> [!warning] Mimo podklady: nástupci norem
>
> EN 50081/50082 nahradila řada **EN 61000-6-1 až -6-4** (1, 2 = odolnost; 3, 4 = emise; lichá = obytné, sudá = průmysl), EN 55022 nahradila **EN 55032**. Řadu 61000-6 uvádí i Power seminář (slide 5).

## Zkoušky odolnosti: reálný protokol (02/21–32)

Zařízení: kontrolér LED osvětlovače 24 V.

| Norma | Jev | Úroveň v protokolu | Kritérium |
|---|---|---|---|
| EN 61000-4-**2** | **ESD** (statický výboj) | ±4 kV kontakt, ±8 kV vzduch | B |
| -4-**3** | vyzařované VF pole | 3 V/m, 80–1000 MHz, 80 % AM 1 kHz | A |
| -4-**4** | **burst** (EFT, rychlé přechodové jevy) | ±1 kV, 5/50 ns, 5 kHz | A |
| -4-**5** | **surge** (rázový impuls) | ±1 kV, 1,2/50 µs | A |
| -4-**6** | VF po vedení | 3 V, 0,15–80 MHz | A |
| -4-**8** | magnetické pole sítě | 3 A/m, 50/60 Hz | A (posouzeno bez zkoušení) |
| -4-**11** | poklesy a výpadky sítě | pokles o 30 % na 200 ms, o 100 % na 10 ms | A |

Pomůcka (AI): **2 prst (ESD), 3 rádio, 4 stykač (burst), 5 blesk (surge), 6 rádio po drátě, 8 trafo, 11 výpadek**.

> [!warning] Mimo podklady: kritéria
>
> **A** = funguje bez zhoršení. **B** = dočasné zhoršení, samo se obnoví. **C** = výpadek, který odstraní obsluha nebo restart.

## Meze emisí (seminář, slidy 11–12)

| Vedené rušení | Quasi-peak | Average |
|---|---|---|
| 150–500 kHz | 66 → 56 dBµV | 56 → 46 dBµV |
| 0,5–5 MHz | 56 dBµV | 46 dBµV |
| 5–30 MHz | 60 dBµV | 50 dBµV |

| Vyzařované rušení | 30–230 MHz | 230 MHz–1 GHz |
|---|---|---|
| obytné (EN 61000-6-3) | 30 dBµV/m | 37 dBµV/m |
| průmysl (EN 61000-6-4) | 40 dBµV/m | 47 dBµV/m |

Vedené se měří do 30 MHz přes umělou síť (LISN), vyzařované od 30 MHz anténou.

## Postup u zkušebny (02/19–20)

objednávka → podklady (technický popis, schémata, výkresy, typový štítek, seznam součástek, certifikáty kritických komponent, návody) → vzorky → smlouva → zkoušky → protokol → **certifikát**

## RoHS a ISO (02/33–40)

- **RoHS** omezuje nebezpečné látky: Pb, Hg, Cd, Cr(VI), PBB, PBDE.
- **ISO 9001** = systém řízení **kvality**. **ISO 14001** = systém řízení dopadu na **životní prostředí**. Certifikuje se firma a její procesy, ne výrobek.

> [!warning] Oprava slidu 33 (mimo podklady)
>
> Slide uvádí 0,1 % pro všechny látky. Pro **kadmium platí 0,01 %** hmotnosti v homogenním materiálu, ostatní mají 0,1 %. Směrnice 2015/863 přidala čtyři ftaláty (DEHP, BBP, DBP, DIBP), dnes je tedy látek deset.

## Typické chyby

- „CE uděluje zkušebna.“ Ne, označení a prohlášení jsou na odpovědnost výrobce.
- Záměna **burst** (série rychlých pulsů v ns, malá energie) a **surge** (jeden pomalý puls v µs, velká energie).
- Záměna ISO 9001 (firma) a CE (výrobek).

## Cvičné otázky (AI)

1. **Co udělá výrobce, než výrobek uvede na trh?** Posoudí shodu, připraví technickou dokumentaci, vydá prohlášení o shodě, označí CE, uchová doklady 10 let.
2. **Rozdíl EMI a EMS?** EMI = kolik ruším, EMS = kolik vydržím.
3. **Co zkouší EN 61000-4-2, -4 a -5?** ESD, burst, surge.
4. **Proč má ESD v protokolu kritérium B?** Výboj je krátký, dočasná porucha se samovolnou obnovou je přípustná.
5. **Co je v prohlášení o shodě?** Viz osm položek výše.
6. **Jaký je rozdíl burst × surge?** 5/50 ns opakovaně × 1,2/50 µs jednorázově s velkou energií.
7. **Které látky omezuje RoHS?** Pb, Hg, Cd, Cr(VI), PBB, PBDE (a nově 4 ftaláty).
8. **ISO 9001 × 14001?** Kvalita × životní prostředí.
