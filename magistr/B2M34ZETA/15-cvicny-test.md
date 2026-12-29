# 15 Cvičný test: 20 otázek (AI)

> [!important] Jak na to
>
> **Cvičné otázky (AI)**, skutečná podoba testu není v podkladech. Dej si 40 minut bez poznámek, 1 bod za otázku. Pod 14 bodů projdi kapitoly s chybami. Řešení po otázkách je dole.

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

## 1. Fáze vývoje

> **Znění:** Seřaď: sériová výroba, vzorky, specifikace, pokusná série, prototyp, návrh finálního produktu, technická podpora.

> **⚡ Rychlá odpověď**
>
> Specifikace → prototyp → vzorky → návrh finálního produktu → pokusná série → sériová výroba → podpora [[1, s. 2]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=2).

![Fáze vývoje výrobku](magistr/B2M34ZETA/img/design_flow.png)

*Obrázek překreslen podle* [[1, s. 2]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=2)

**Zdroje k otázce**

- [1] ZÁHLAVA, V. *Design Flow*: [[1, s. 2]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=2)

## 2. Povinnosti výrobce

> **Znění:** Jaké povinnosti má výrobce, než výrobek označí CE a uvede na trh? (4 body stačí)

> **⚡ Rychlá odpověď**
>
> Posoudit shodu, mít technickou dokumentaci, vydat prohlášení o shodě, označit výrobek a výrobce, uchovat doklady 10 let [[2, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=6).

**Zdroje k otázce**

- [2] ZÁHLAVA, V. *Diagnostika, certifikace*: [[2, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=6)

## 3. Normy EN 61000-4-x

> **Znění:** Přiřaď normy EN 61000-4-2, -4-3, -4-4, -4-5 k jevům.

> **⚡ Rychlá odpověď**
>
> ESD, vyzařované VF pole, burst, surge [[2, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=18).

**Zdroje k otázce**

- [2] ZÁHLAVA, V. *Diagnostika, certifikace*: [[2, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=18)

## 4. Položka BOM

> **Znění:** Co chybí v položce BOM „C5, 10 µF, 0805“?

> **⚡ Rychlá odpověď**
>
> Napětí, dielektrikum, tolerance (a typ nebo výrobce) [[3, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=18).

**Zdroje k otázce**

- [3] ZÁHLAVA, V. *Dokumentace, mechanický návrh*: [[3, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=18)

## 5. Čtení Gerberu

> **Znění:** V Gerberu formátu 3.4 je `X0025400Y0010000D03*`. Co se stane a kde?

> **⚡ Rychlá odpověď**
>
> Blikne aktuální clona (ploška) na souřadnici **2,54; 1,0** v nastavených jednotkách *[vlastní odvození podle* [[3, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=12)*]*.

**📝 Vysvětlení**

Formát 3.4 = 3 celá a 4 desetinná místa *[vlastní odvození podle* [[3, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=12)*]*: `0025400` → 2,5400 a `0010000` → 1,0000. `D03` = blikni, `D02` by byl přesun a `D01` kreslení [[3, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=12) ([03](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F03-dokumentace.md)).

**Zdroje k otázce**

- [3] ZÁHLAVA, V. *Dokumentace, mechanický návrh*: [[3, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=12)

## 6. Rychlé signály

> **Znění:** Které signály vestavěného systému patří mezi „rychlé“? Uveď čtyři.

> **⚡ Rychlá odpověď**
>
> Například DDR3, HDMI, LVDS, USB, DSI/CSI [[4, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=10), [[5, s. 31]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=31).

**Zdroje k otázce**

- [4] ZÁHLAVA, V. *Vestavěné systémy*: [[4, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=10)
- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 31]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=31)

## 7. Terminace RS485

> **Znění:** RS485 má na lince 5 uzlů. Kolik terminací, jakých a kde?

> **⚡ Rychlá odpověď**
>
> **Dvě**, 120 Ω, na obou fyzických koncích [[5, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=20), [[5, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=24).

![Terminace diferenční sběrnice](magistr/B2M34ZETA/img/diferencni_sbernice.png)

*Obrázek překreslen podle* [[5, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=20), [[5, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=24)

**📝 Vysvětlení**

Odrazy vznikají na koncích vedení, prostřední uzly jsou jen krátké odbočky [[5, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=24). Terminace v každém uzlu by budič zbytečně zatížila *[vlastní úvaha]*.

**Zdroje k otázce**

- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=20), [[5, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=24)

## 8. Pull-up I²C

> **Znění:** I²C: 3,3 V, 400 kb/s ($t_r$ 300 ns), 100 pF, $V_{OL}$ 0,4 V, 3 mA. Urči rozsah $R_p$.

> **⚡ Rychlá odpověď**
>
> Od **967 Ω** do **3,54 kΩ**, zvolím například 2,2 kΩ *[vlastní výpočet podle* [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14)*]*.

![I²C sběrnice s pull-up odpory](magistr/B2M34ZETA/img/i2c.png)

*Obrázek překreslen podle* [[5, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=11)

**📝 Vysvětlení**

**1. Nejmenší odpor**

Omezuje ho proud, který výstup dokáže stáhnout [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14):

$$\begin{gathered}R_{p,min}=\frac{V_{DD}-V_{OL}}{I_{OL}}\\[6pt] R_{p,min}=\frac{(3{,}3-0{,}4)\ \text{V}}{3\ \text{mA}}=\mathbf{967\ \Omega}\end{gathered}$$

*[vlastní výpočet]*

**2. Největší odpor**

Omezuje ho doba náběhu $t_r$ a kapacita sběrnice $C_b$ [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14):

$$\begin{gathered}R_{p,max}=\frac{t_r}{0{,}8473\,C_b}\\[6pt] R_{p,max}=\frac{300\ \text{ns}}{0{,}8473\cdot100\ \text{pF}}=\mathbf{3{,}54\ k\Omega}\end{gathered}$$

*[vlastní výpočet]*

Menší odpor v rozsahu dá strmější hranu, ale větší spotřebu *[vlastní úvaha]*.

**Zdroje k otázce**

- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=11), [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14)

## 9. Skladba 4 vrstev

> **Znění:** Nakresli skladbu 4 vrstev a řekni proč.

> **⚡ Rychlá odpověď**
>
> **S – GND – PWR – S.** Každý signál má vedle sebe plochu: malá smyčka, definovaná $Z_0$, malý přeslech [[6, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=8), [[6, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=9).
>
> ![Skladby vrstev](magistr/B2M34ZETA/img/vrstvy.png)
>
> *Obrázek překreslen podle* [[6, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=8), [[6, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=9)

**📝 Vysvětlení**

Vnější signály jsou microstrip nad GND nebo PWR. Návratový proud teče plochou přímo pod spojem, proto je smyčka malá [[6, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=9). Skladba je navíc symetrická, deska se neprohne [[6, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=14) ([06](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F06-high-speed.md)).

**Zdroje k otázce**

- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=8), [[6, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=9), [[6, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=14)

## 10. Kritická délka

> **Znění:** Hrana 1 ns, microstrip 56 ps/cm. Od jaké délky přizpůsobovat?

> **⚡ Rychlá odpověď**
>
> Od **8,9 cm** *[vlastní výpočet podle* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)*]*.

**📝 Vysvětlení**

**1. Mezní délka**

Doba hrany $t_r$ se porovná s cestou signálu tam a zpět, proto je ve jmenovateli dvojka [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18):

$$\begin{gathered}L_{max}=\frac{t_r}{2\,t_{pd}}\\[6pt] L_{max}=\frac{1000\ \text{ps}}{2\cdot56\ \text{ps/cm}}=\mathbf{8{,}9\ cm}\end{gathered}$$

*[vlastní výpočet]*

U kratšího spoje se odraz vrátí ještě během hrany a není vidět *[vlastní úvaha]*.

**Zdroje k otázce**

- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)

## 11. Terminace bod–bod

> **Znění:** Budič 20 Ω, vedení 50 Ω, bod–bod. Jaká terminace, hodnota a umístění?

> **⚡ Rychlá odpověď**
>
> Sériová, **30 Ω**, hned u vysílače *[vlastní výpočet podle* [[6, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=17), [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18)*]*.

![Terminace vedení](magistr/B2M34ZETA/img/terminace.png)

*Obrázek překreslen podle* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18)

**📝 Vysvětlení**

**1. Hodnota odporu**

Budič s rezistorem má mít dohromady impedanci vedení [[6, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=17), [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18):

$$\begin{gathered}R_S=Z_0-R_i\\[6pt] R_S=50\ \Omega-20\ \Omega=\mathbf{30\ \Omega}\end{gathered}$$

*[vlastní výpočet]*

Vlna odražená na otevřeném konci se u vysílače pohltí. Pro bod–bod je sériová terminace nejlepší, protože nemá trvalou spotřebu *[vlastní úvaha]*.

**Zdroje k otázce**

- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=17), [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18)

## 12. Diferenční impedance

> **Znění:** $Z_{diff}$ USB 2.0, Ethernetu a LVDS?

> **⚡ Rychlá odpověď**
>
> USB 90 Ω [[6, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=41), Ethernet 100 Ω [[6, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=51), [[6, s. 55]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=55), LVDS 100 Ω [[6, s. 22]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=22), [[6, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=24).

**Zdroje k otázce**

- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 22]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=22), [[6, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=24), [[6, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=41), [[6, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=51), [[6, s. 55]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=55)

## 13. LED matice

> **Znění:** Proč modrá LED v matici slabě svítí, i když je zhasnutá?

> **⚡ Rychlá odpověď**
>
> Svodové a závěrné proudy stačí, protože nové LED svítí už od ≈ 0,1 mA [[7, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=7).

![Svodový proud v matici LED](magistr/B2M34ZETA/img/led_matice.png)

*Vlastní schéma podle* [[7, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=6), [[7, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=7)

**📝 Vysvětlení**

V matici je LED připojená na společný řádek a sloupec, svodový proud pinů a diod tedy teče i přes neaktivní větve [[7, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=7). Staré LED potřebovaly ≥ 1 mA, proto to nevadilo [[7, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=6) ([07](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F07-hid.md)).

**Zdroje k otázce**

- [7] ZÁHLAVA, V. *HID*: [[7, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=6), [[7, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=7)

## 14. Omezovací diody

> **Znění:** Proč se vstupní omezovací diody nepřipojují přímo na VCC?

> **⚡ Rychlá odpověď**
>
> Proud poruchy by zvedl VCC celé desky; patří do pomocného uzlu $V_{CL}$ s kondenzátorem a Zenerovou diodou [[9, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=5).

![Chráněný vstup s pomocným uzlem](magistr/B2M34ZETA/img/vstup_ochrana.png)

*Obrázek překreslen podle* [[9, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=5)

**📝 Vysvětlení**

Stabilizátor umí proud jen dodávat, ne odebírat. Vnucený proud tedy nabíjí VCC a může zničit ostatní obvody *[vlastní úvaha]*.

**Zdroje k otázce**

- [9] ZÁHLAVA, V. *„Vstupy/výstupy“*: [[9, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=5)

## 15. Optron

> **Znění:** Nakresli vhodné zapojení výstupu optronu.

> **⚡ Rychlá odpověď**
>
> Emitor na GND, z kolektoru $R_C$ na VCC, z kolektoru signál [[9, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=8).
>
> ![Vhodné a nevhodné zapojení optronu](magistr/B2M34ZETA/img/optron.png)
>
> *Obrázek překreslen podle* [[9, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=8)

**📝 Vysvětlení**

Vazební kapacitou mezi LED a tranzistorem prochází rušení. S emitorem na GND odteče do země, při výstupu z emitoru by šlo rovnou do procesoru [[9, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=8).

**Zdroje k otázce**

- [9] ZÁHLAVA, V. *„Vstupy/výstupy“*: [[9, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=8)

## 16. Buck

> **Znění:** Buck 24 V → 5 V, 1 A, 400 kHz, ΔI = 0,3 A. Urči D, L a špičku proudu.

> **⚡ Rychlá odpověď**
>
> $D$ = **0,208**, $L$ = **33 µH**, špička proudu **1,15 A** *[vlastní výpočet podle* [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2), [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3)*]*.

![Buck a boost se smyčkami proudu](magistr/B2M34ZETA/img/menice.png)

*Obrázek překreslen podle* [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13) *(buck),* [[10, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7) *(boost)*

**📝 Vysvětlení**

**1. Střída**

Poměr výstupního a vstupního napětí [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2), [[12, s. 74]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md):

$$\begin{gathered}D=\frac{U_2}{U_1}\\[6pt] D=\frac{5\ \text{V}}{24\ \text{V}}=\mathbf{0{,}208}\end{gathered}$$

*[vlastní výpočet]*

**2. Indukčnost**

Při sepnutém spínači je na cívce $U_1-U_2$ [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3), [[12, s. 74]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md):

$$\begin{gathered}L=\frac{(U_1-U_2)\,D}{f\,\Delta I}\\[6pt] L=\frac{19\ \text{V}\cdot0{,}208}{400\cdot10^{3}\ \text{Hz}\cdot0{,}3\ \text{A}}=\mathbf{33\ \mu H}\end{gathered}$$

*[vlastní výpočet]*

**3. Špička proudu**

K výstupnímu proudu přičtu polovinu zvlnění [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3), [[12, s. 80]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md):

$$\begin{gathered}I_{L,max}=I_2+\frac{\Delta I}{2}\\[6pt] I_{L,max}=1\ \text{A}+\frac{0{,}3\ \text{A}}{2}=\mathbf{1{,}15\ A}\end{gathered}$$

*[vlastní výpočet]*

Cívka musí mít saturační proud vyšší než tato špička [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3).

**Zdroje k otázce**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7), [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13)
- [12] FÖLKEL, L. *Power Converter Seminar 2015*: [[12, s. 74]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 80]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)
- [16] HAUKE, B. *Basic Calculation of a Buck Converter's Power Stage*: [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2), [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3)

## 17. Kondenzátory X a Y

> **Znění:** Kondenzátor X a Y: zapojení a následek průrazu.

> **⚡ Rychlá odpověď**
>
> X mezi L–N, průraz = zkrat a pojistka. Y k PE, průraz = napětí na kostře, úraz [[10, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=67).

![Síťový odrušovací filtr](magistr/B2M34ZETA/img/sitovy_filtr.png)

*Obrázek překreslen podle* [[10, s. 65]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=65)

**📝 Vysvětlení**

X tlumí rozdílové rušení, Y souhlasné [[10, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=67). Kapacita Y je malá (jednotky nF), protože omezuje unikající proud do PE *[vlastní úvaha]*.

**Zdroje k otázce**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 65]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=65), [[10, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=67)

## 18. Teplota čipu

> **Znění:** D2PAK s 60 K/W, 1,2 W, okolí 45 °C. Teplota čipu? Vyhoví pro 125 °C?

> **⚡ Rychlá odpověď**
>
> **117 °C**, vyhoví těsně, rezerva je 8 °C *[vlastní výpočet podle* [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35), [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36)*]*.

**📝 Vysvětlení**

**1. Oteplení čipu**

Výkon krát tepelný odpor čip–okolí [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36):

$$\begin{gathered}\Delta\vartheta=P\,R_{THja}\\[6pt] \Delta\vartheta=1{,}2\ \text{W}\cdot60\ \text{K/W}=\mathbf{72\ K}\end{gathered}$$

*[vlastní výpočet]*

**2. Teplota čipu**

Přičtu teplotu okolí [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36):

$$\begin{gathered}\vartheta_j=\vartheta_a+\Delta\vartheta\\[6pt] \vartheta_j=45+72=\mathbf{117\ °C}\end{gathered}$$

*[vlastní výpočet]*

$R_{THja}$ platí jen pro plochu mědi z datasheetu [[11, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=49).

**Zdroje k otázce**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35), [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36), [[11, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=49)

## 19. Výběr chladiče

> **Znění:** 8 W, okolí 40 °C, čip 120 °C, $R_{jc}$ 1,5 a $R_{cs}$ 0,5 K/W. Jaký chladič?

> **⚡ Rychlá odpověď**
>
> **8 K/W** nebo méně *[vlastní výpočet podle* [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42)*]*.

![Tepelný model s chladičem](magistr/B2M34ZETA/img/tepelny_model.png)

*Obrázek překreslen podle* [[11, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37)

**📝 Vysvětlení**

**1. Celkový tepelný odpor**

Dovolené oteplení vydělím výkonem [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42):

$$\begin{gathered}R_{celk}=\frac{\vartheta_{j,max}-\vartheta_a}{P}\\[6pt] R_{celk}=\frac{(120-40)\ \text{K}}{8\ \text{W}}=\mathbf{10\ K/W}\end{gathered}$$

*[vlastní výpočet]*

**2. Tepelný odpor chladiče**

Odečtu pouzdro a rozhraní s chladičem [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42):

$$\begin{gathered}R_{sa}\le R_{celk}-R_{jc}-R_{cs}\\[6pt] R_{sa}\le(10-1{,}5-0{,}5)\ \text{K/W}=\mathbf{8\ K/W}\end{gathered}$$

*[vlastní výpočet]*

**Zdroje k otázce**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37), [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42)

## 20. APC laseru

> **Znění:** Co je APC a proč se používá u laseru?

> **⚡ Rychlá odpověď**
>
> Regulace na stálý světelný výkon podle monitorovací fotodiody; prahový proud laseru závisí na teplotě [[13, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=3), [[13, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=5), [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16).

![Teplotní závislost laseru a regulace APC](magistr/B2M34ZETA/img/laser_apc.png)

*Charakteristika podle* [[13, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9)*, regulace zjednodušená z* [[13, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19)

**📝 Vysvětlení**

S teplotou roste $I_{th}$, při stálém proudu by tedy výkon klesal a po ochlazení vzrostl nad mez [[13, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9). Při poruše fotodiody by regulace přidávala proud, proto je nutný jeho limit *[vlastní úvaha]*.

**Zdroje k otázce**

- [13] ZÁHLAVA, V. *Řídicí obvody pro LASER a LED*: [[13, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=3), [[13, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=5), [[13, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9), [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16), [[13, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19)
