# 15 Cvičný test: 20 otázek (AI)

> [!important] Jak na to
>
> **Cvičné otázky (AI)**, skutečná podoba testu není v podkladech. Dej si 40 minut bez poznámek, 1 bod za otázku. Pod 14 bodů projdi kapitoly s chybami. Řešení je dole.

## Zadání

1. Seřaď: sériová výroba, vzorky, specifikace, pokusná série, prototyp, návrh finálního produktu, technická podpora.
2. Jaké povinnosti má výrobce, než výrobek označí CE a uvede na trh? (4 body stačí)
3. Přiřaď normy EN 61000-4-2, -4-3, -4-4, -4-5 k jevům.
4. Co chybí v položce BOM „C5, 10 µF, 0805“?
5. V Gerberu formátu 3.4 je `X0025400Y0010000D03*`. Co se stane a kde?
6. Které signály vestavěného systému patří mezi „rychlé“? Uveď čtyři.
7. RS485 má na lince 5 uzlů. Kolik terminací, jakých a kde?
8. I²C: 3,3 V, 400 kb/s ($t_r$ 300 ns), 100 pF, $V_{OL}$ 0,4 V, 3 mA. Urči rozsah $R_p$.
9. Nakresli skladbu 4 vrstev a řekni proč.
10. Hrana 1 ns, microstrip 56 ps/cm. Od jaké délky přizpůsobovat?
11. Budič 20 Ω, vedení 50 Ω, bod–bod. Jaká terminace, hodnota a umístění?
12. $Z_{diff}$ USB 2.0, Ethernetu a LVDS?
13. Proč modrá LED v matici slabě svítí, i když je zhasnutá?
14. Proč se vstupní omezovací diody nepřipojují přímo na VCC?
15. Nakresli vhodné zapojení výstupu optronu.
16. Buck 24 V → 5 V, 1 A, 400 kHz, ΔI = 0,3 A. Urči D, L a špičku proudu.
17. Kondenzátor X a Y: zapojení a následek průrazu.
18. D2PAK s 60 K/W, 1,2 W, okolí 45 °C. Teplota čipu? Vyhoví pro 125 °C?
19. 8 W, okolí 40 °C, čip 120 °C, $R_{jc}$ 1,5 a $R_{cs}$ 0,5 K/W. Jaký chladič?
20. Co je APC a proč se používá u laseru?

## Řešení

### 1. Fáze vývoje

**Zadání:** Seřaď: sériová výroba, vzorky, specifikace, pokusná série, prototyp, návrh finálního produktu, technická podpora.

> **⚡ Rychlá odpověď**
>
> Specifikace → prototyp → vzorky → návrh finálního produktu → pokusná série → sériová výroba → podpora.

### 2. Povinnosti výrobce

**Zadání:** Jaké povinnosti má výrobce, než výrobek označí CE a uvede na trh? (4 body stačí)

> **⚡ Rychlá odpověď**
>
> Posoudit shodu, mít technickou dokumentaci, vydat prohlášení o shodě, označit výrobek a výrobce, uchovat doklady 10 let.

### 3. Normy EN 61000-4-x

**Zadání:** Přiřaď normy EN 61000-4-2, -4-3, -4-4, -4-5 k jevům.

> **⚡ Rychlá odpověď**
>
> ESD, vyzařované VF pole, burst, surge.

### 4. Položka BOM

**Zadání:** Co chybí v položce BOM „C5, 10 µF, 0805“?

> **⚡ Rychlá odpověď**
>
> Napětí, dielektrikum, tolerance (a typ nebo výrobce).

### 5. Čtení Gerberu

**Zadání:** V Gerberu formátu 3.4 je `X0025400Y0010000D03*`. Co se stane a kde?

> **⚡ Rychlá odpověď**
>
> Blikne aktuální clona (ploška) na souřadnici **2,54; 1,0** v nastavených jednotkách.

**📝 Vysvětlení**

Formát 3.4 = 3 celá a 4 desetinná místa: `0025400` → 2,5400 a `0010000` → 1,0000. `D03` = blikni, `D02` by byl přesun a `D01` kreslení ([03](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F03-dokumentace.md)).

### 6. Rychlé signály

**Zadání:** Které signály vestavěného systému patří mezi „rychlé“? Uveď čtyři.

> **⚡ Rychlá odpověď**
>
> Například DDR3, HDMI, LVDS, USB, DSI/CSI.

### 7. Terminace RS485

**Zadání:** RS485 má na lince 5 uzlů. Kolik terminací, jakých a kde?

> **⚡ Rychlá odpověď**
>
> **Dvě**, 120 Ω, na obou fyzických koncích.

**📝 Vysvětlení**

Odrazy vznikají na koncích vedení, prostřední uzly jsou jen krátké odbočky. Terminace v každém uzlu by budič zbytečně zatížila.

*Zdroj: [Přednáška 5, s. 20](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=20)*

### 8. Pull-up I²C

**Zadání:** I²C: 3,3 V, 400 kb/s ($t_r$ 300 ns), 100 pF, $V_{OL}$ 0,4 V, 3 mA. Urči rozsah $R_p$.

> **⚡ Rychlá odpověď**
>
> $R_{p,min}$ = 2,9/0,003 = **967 Ω**, $R_{p,max}$ = 300n/(0,8473·100p) = **3,54 kΩ**; volba např. 2,2 kΩ.

**📝 Vysvětlení**

Minimum plyne z proudu, který výstup dokáže stáhnout: $R_{p,min}=(V_{DD}-V_{OL})/I_{OL}$. Maximum plyne z doby náběhu: $R_{p,max}=t_r/(0{,}8473\,C_b)$. Menší odpor v rozsahu dá strmější hranu, ale větší spotřebu.

*Zdroj: [Přednáška 5, s. 14](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14)*

### 9. Skladba 4 vrstev

**Zadání:** Nakresli skladbu 4 vrstev a řekni proč.

> **⚡ Rychlá odpověď**
>
> S–GND–PWR–S. Každý signál má vedle sebe plochu: malá smyčka, definovaná $Z_0$, malý přeslech.

**📝 Vysvětlení**

Vnější signály jsou microstrip nad GND nebo PWR. Návratový proud teče plochou přímo pod spojem, proto je smyčka malá. Skladba je navíc symetrická, deska se neprohne ([06](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F06-high-speed.md)).

*Zdroj: [Přednáška 6, s. 8](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=8); [Přednáška 6, s. 9](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=9)*

### 10. Kritická délka

**Zadání:** Hrana 1 ns, microstrip 56 ps/cm. Od jaké délky přizpůsobovat?

> **⚡ Rychlá odpověď**
>
> $L_{max}$ = 1000/(2·56) = **8,9 cm**.

**📝 Vysvětlení**

$L_{max}=t_r/(2t_{pd})$. Dvojka je za cestu tam a zpět: u kratšího spoje se odraz vrátí ještě během hrany a není vidět.

*Zdroj: [Přednáška 6, s. 18](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18)*

### 11. Terminace bod–bod

**Zadání:** Budič 20 Ω, vedení 50 Ω, bod–bod. Jaká terminace, hodnota a umístění?

> **⚡ Rychlá odpověď**
>
> Sériová, 50 − 20 = **30 Ω**, hned u vysílače.

**📝 Vysvětlení**

Vztah $R_S=Z_0-R_i$. Budič s odporem má dohromady 50 Ω, takže vlna odražená na otevřeném konci se u vysílače pohltí. Pro bod–bod je sériová nejlepší, protože nemá trvalou spotřebu.

*Zapojení: [Přednáška 6, s. 18](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18); hodnota je vlastní odvození z podmínky přizpůsobení [Přednáška 6, s. 17](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=17)*

### 12. Diferenční impedance

**Zadání:** $Z_{diff}$ USB 2.0, Ethernetu a LVDS?

> **⚡ Rychlá odpověď**
>
> 90 Ω, 100 Ω, 100 Ω.

*Zdroj: [Přednáška 6, s. 41](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=41) (USB); [Přednáška 6, s. 55](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=55) (Ethernet); [Přednáška 6, s. 22](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=22) (LVDS)*

### 13. LED matice

**Zadání:** Proč modrá LED v matici slabě svítí, i když je zhasnutá?

> **⚡ Rychlá odpověď**
>
> Svodové a závěrné proudy stačí, protože nové LED svítí už od ≈ 0,1 mA.

**📝 Vysvětlení**

V matici je LED připojená na společný řádek a sloupec, svodový proud tranzistorů a diod tedy teče i přes neaktivní větve. Staré LED potřebovaly ≥ 1 mA, proto to nevadilo ([07](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F07-hid.md)).

*Zdroj: [Přednáška 7, s. 7](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=7)*

### 14. Omezovací diody

**Zadání:** Proč se vstupní omezovací diody nepřipojují přímo na VCC?

> **⚡ Rychlá odpověď**
>
> Proud poruchy by zvedl VCC celé desky; patří do pomocného uzlu $V_{CL}$ s kondenzátorem a Zenerovou diodou.

**📝 Vysvětlení**

Stabilizátor umí proud jen dodávat, ne odebírat. Vnucený proud tedy nabíjí VCC a může zničit ostatní obvody.

*Zdroj: [Přednáška 9, s. 5](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=5)*

### 15. Optron

**Zadání:** Nakresli vhodné zapojení výstupu optronu.

> **⚡ Rychlá odpověď**
>
> Emitor na GND, z kolektoru $R_C$ na VCC, z kolektoru signál. Viz [09](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F09-vstupy-vystupy.md).

**📝 Vysvětlení**

Vazební kapacitou mezi LED a tranzistorem prochází rušení. S emitorem na GND odteče do země, při výstupu z emitoru by šlo rovnou do procesoru.

*Zdroj: [Přednáška 9, s. 8](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=8)*

### 16. Buck

**Zadání:** Buck 24 V → 5 V, 1 A, 400 kHz, ΔI = 0,3 A. Urči D, L a špičku proudu.

> **⚡ Rychlá odpověď**
>
> $D$ = 5/24 = **0,208**; $L$ = 19·0,208/(400k·0,3) = **33 µH**; $I_{max}$ = **1,15 A**.

**📝 Vysvětlení**

$D=U_2/U_1$, $L=(U_1-U_2)D/(f\,\Delta I)$, $I_{max}=I_2+\Delta I/2$ = 1 + 0,15 A. Cívka musí mít saturační proud vyšší než tato špička.

*Mimo přednášky: Power seminář Würth 2015, s. 74 a 80 (PDF, není na wiki); zapojení [Přednáška 10, s. 13](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13)*

### 17. Kondenzátory X a Y

**Zadání:** Kondenzátor X a Y: zapojení a následek průrazu.

> **⚡ Rychlá odpověď**
>
> X mezi L–N, průraz = zkrat a pojistka. Y k PE, průraz = napětí na kostře, úraz.

**📝 Vysvětlení**

X tlumí rozdílové rušení, Y souhlasné. Kapacita Y je malá (jednotky nF), protože omezuje unikající proud do PE.

*Zdroj: [Přednáška 10, s. 67](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=67)*

### 18. Teplota čipu

**Zadání:** D2PAK s 60 K/W, 1,2 W, okolí 45 °C. Teplota čipu? Vyhoví pro 125 °C?

> **⚡ Rychlá odpověď**
>
> 45 + 72 = **117 °C**, vyhoví těsně (rezerva 8 °C).

**📝 Vysvětlení**

$\vartheta_j=\vartheta_a+P\,R_{THja}$, oteplení je 1,2 · 60 = 72 K. $R_{THja}$ platí jen pro plochu mědi z datasheetu.

*Zdroj: [Přednáška 11, s. 36](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36); pouzdra [Přednáška 11, s. 35](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35)*

### 19. Výběr chladiče

**Zadání:** 8 W, okolí 40 °C, čip 120 °C, $R_{jc}$ 1,5 a $R_{cs}$ 0,5 K/W. Jaký chladič?

> **⚡ Rychlá odpověď**
>
> 80/8 − 1,5 − 0,5 = **8 K/W** nebo méně.

**📝 Vysvětlení**

$R_{sa}\le(\vartheta_{j,max}-\vartheta_a)/P-R_{jc}-R_{cs}$. Dovolené oteplení 80 K při 8 W dá celkem 10 K/W, z toho 2 K/W spotřebuje pouzdro a rozhraní.

*Zdroj: [Přednáška 11, s. 42](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42)*

### 20. APC laseru

**Zadání:** Co je APC a proč se používá u laseru?

> **⚡ Rychlá odpověď**
>
> Regulace na stálý světelný výkon podle monitorovací fotodiody; prahový proud laseru závisí na teplotě.

**📝 Vysvětlení**

S teplotou roste $I_{th}$, při stálém proudu by tedy výkon klesal a po ochlazení vzrostl nad mez. Při poruše fotodiody by regulace přidávala proud, proto je nutný jeho limit.

*Zdroj: [Přednáška 13, s. 16](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16); charakteristika [Přednáška 13, s. 9](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9)*
