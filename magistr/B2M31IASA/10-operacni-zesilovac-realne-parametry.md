# 10 Operační zesilovač: reálné parametry a typy

*Zdroj:* [`IAS-P1-OA_1b.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1-OA_1b.pdf&page=1) (s. [1–8](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1-OA_1b.pdf&page=1)), [`Obvody_OZ_CZ_new.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=3) (s. [3–6](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=3)).

## Ideální a skutečný OZ

| Parametr | Značka | Ideál | Skutečnost |
|---|---|---|---|
| zesílení bez ZV | $A_0$ | ∞ | $10^4$ až $10^9$ |
| vstupní odpor rozdílový | $R_d$ | ∞ | MΩ (bipolární), GΩ–TΩ (FET) |
| výstupní odpor | $R_o$ | 0 | desítky až stovky Ω |
| tranzitní kmitočet | $f_T$ | ∞ | kHz (mikropříkonové) až GHz |
| rychlost přeběhu | $S$ (SR) | ∞ | 0,1–100 V/µs (běžné) |
| vstupní klidový proud | $I_B$ | 0 | $10^{-7}$ až $10^{-12}$ A |
| proudová nesymetrie | $I_{OS} = \lvert I_B^+ - I_B^-\rvert$ | 0 | asi desetina $I_B$ |
| napěťová nesymetrie | $U_{OS}$ | 0 | µV až mV |
| potlačení souhlasného signálu | $H = 20\log(A_d/A_{cm})$ | ∞ | 80–100 dB |

Skupiny parametrů: **statické** ($A_0$, $R_d$, $R_{cm}$, $R_o$), **dynamické** ($f_0$, $f_T$, $f_P$, $S$, doba ustálení) a **chybové** ($I_B$, $I_{OS}$, $U_{OS}$, drifty, CMRR, PSRR, šum).

## Lineární model s jedním pólem

![Lineární model OZ](magistr/B2M31IASA/img/oz_model.svg)

*Překresleno podle: [IAS-P1-OA_1b.pdf, s. 2](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1-OA_1b.pdf&page=2)*

$$
A(p) = \frac{A_0}{1+p/\omega_0} = \frac{A_0\,\omega_0}{p+\omega_0},\qquad \omega_0 = \frac{1}{R_T C_T},\qquad \boxed{f_T = A_0 f_0}
$$

*Zdroj: [Obvody_OZ_CZ_new.pdf, s. 5](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=5); [IAS-P1-OA_1b.pdf, s. 2](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1-OA_1b.pdf&page=2)*

- $f_0$ je kmitočet dominantního pólu (jednotky až desítky Hz), $f_T$ tranzitní kmitočet, kde $|A| = 1$.
- Nad $f_0$ klesá $|A|$ o 20 dB/dek a platí $|A(f)| \approx f_T/f$.
- Pro simulaci se volí $g_m = 1$ S, $R_T = A_0$ (číselně) a $C_T = 1/(2\pi f_T)$. Pak vyjde správně $A_0$ i $f_T$.

**Rychlost přeběhu.** Kompenzační kapacitu nabíjí omezený proud vstupního páru: $S = I_{max}/C_C$. Sinus amplitudy $U_m$ má největší strmost $2\pi f U_m$, proto **výkonová šířka pásma** je

$$
f_P = \frac{S}{2\pi U_m}
$$

*Mimo přednášky (odvození); parametr $f_P$ uvádí: [IAS-P1-OA_1b.pdf, s. 1](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1-OA_1b.pdf&page=1)*

**Příklad:** $S = 6$ V/µs, $U_m = 10$ V → $f_P = 95{,}5$ kHz, i když malosignálově může zesilovač jít o řád výš.

> [!important] Chyták
>
> $f_T$ je **malosignálový** parametr, $S$ **velkosignálový**. Který z nich omezuje, záleží na amplitudě.

## Typy operačních zesilovačů

| Typ | Vlastnosti | Použití |
|---|---|---|
| univerzální | vyvážené parametry, $f_T$ jednotky MHz | běžné obvody |
| přesný (přístrojový) | malé $U_{OS}$ a drift, velké $A_0$, CMRR | měření |
| rychlý – VFA | napěťová ZV, konstantní GBW | video, ADC |
| rychlý – CFA (CFOA) | $S = 10^2$–$10^3$ V/µs, pásmo až GHz, horší CMRR a offset | viz kapitola 15 |
| mikropříkonový | příkon 10 µW až jednotky mW, $f_T$ 0,2–10 kHz | baterie, viz kapitola 20 |
| výkonový | velký výstupní proud | pohony, audio |

**Rail-to-rail a jedno napájení.** Jeden vstupní pár pracuje jen v části rozsahu souhlasného napětí (NMOS pár blízko $+U$, PMOS pár blízko nuly). Řešení:

- dva komplementární páry paralelně; nevýhoda: v přechodové oblasti se mění $g_m$ a $U_{OS}$ (proto se zavádí stabilizace $g_m$),
- jeden pár napájený ze zvýšeného napětí vnitřní nábojové pumpy: bez přechodové oblasti, ale s možným rušením.

## Přístrojový zesilovač se třemi OZ

![Přístrojový zesilovač se třemi OZ](magistr/B2M31IASA/img/ina3.svg)

*Překresleno podle: [IAS-P1-OA_1b.pdf, s. 6](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1-OA_1b.pdf&page=6)*

1. Na $R_G$ je díky virtuálním zkratům rozdíl vstupů: $I_G = (U_2 - U_1)/R_G$.
2. Stejný proud teče oběma $R_1$, rozdíl výstupů prvního stupně je tedy $(U_2-U_1)\left(1+\frac{2R_1}{R_G}\right)$.
3. Rozdílový stupeň přidá $R_5/R_3$:

$$
\boxed{A = \frac{U_o}{U_2-U_1} = \left(1+\frac{2R_1}{R_G}\right)\frac{R_5}{R_3}}
$$

*Odvozeno pro zapojení [IAS-P1-OA_1b.pdf, s. 6](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1-OA_1b.pdf&page=6); tam je zisk zjednodušeně $\frac{2R_1R_5}{R_GR_3}$, bez jedničky*

- **Souhlasný** signál první stupeň nezesiluje: na $R_G$ není rozdíl, neteče proud, zisk pro souhlasný signál je 1. Proto první stupeň zlepší CMRR celku $\left(1+\frac{2R_1}{R_G}\right)$krát.
- Potlačení ve druhém stupni omezuje souběh čtyř odporů.
- Zisk se nastavuje jediným odporem $R_G$, vstupy mají velkou impedanci.

**Příklad:** $R_1 = 25$ kΩ, $R_G = 505$ Ω, $R_3 = R_5$ → $A = 100$.

Integrované verze v proudovém módu (např. AD8237) převádějí vstupní i zpětnovazební rozdíl na proudy a porovnávají je. CMRR pak **nezávisí na souběhu odporů**, ale na výstupních impedancích proudových zdrojů ([`IAS-P1-OA_1b.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1-OA_1b.pdf&page=7), s. [7](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1-OA_1b.pdf&page=7); Toumazou, kap. 16, s. 588–592).

## Potlačení nesymetrie a šumu 1/f

![Princip chopper zesilovače](magistr/B2M31IASA/img/chopper.svg)

*Překresleno podle: [IAS-P1-OA_1b.pdf, s. 7](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1-OA_1b.pdf&page=7)*

**Chopper** (modulace):

1. Vstup se vynásobí obdélníkem $f_{ch}$, užitečný signál se přesune na $f_{ch}$ a liché násobky.
2. Zesilovač přidá $U_{OS}$ a šum 1/f, ty zůstanou na nízkých kmitočtech.
3. Druhé násobení vrátí signál do základního pásma a naopak **vynese offset a 1/f na $f_{ch}$**.
4. Dolní propust je odstraní. Zůstane jen zvlnění a rušení na $f_{ch}$.

**Auto-zero** (vzorkování, např. AD8571): v první fázi se vstup zkratuje a offset se uloží na kondenzátor, ve druhé se odečítá od signálu. Nevýhoda: šum se vzorkuje a širokopásmový šum se překládá do základního pásma, takže roste šum v pásmu.

| | Chopper | Auto-zero |
|---|---|---|
| princip | modulace a demodulace | vzorkování offsetu |
| šum v pásmu | blízko tepelného | vyšší (překládání) |
| rušení | zvlnění na $f_{ch}$ | injekce náboje, menší zvlnění |
