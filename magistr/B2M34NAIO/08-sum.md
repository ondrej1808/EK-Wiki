# 8 – Šum v analogových obvodech

> [!warning] Mimo podklady
>
> Přednášky ani cvičení NAIO šum neodvozují. Zmiňují jen, že MOS OZ má malý proudový šum a větší šum 1/f [[6, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=2) a že $e_n$, $i_n$ patří k parametrům OZ [[5, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=4). Hustoty šumu MOSFETu jsou v textu z IASA [[16, s. 22–23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=22), zbytek je z obecných znalostí *[mimo podklady předmětu]*. Priorita je nízká.

> **⚡ Rychlé shrnutí**
>
> - Tepelný šum je bílý: rezistor $4kTR$, kanál MOS $4kT\gamma g_m$. Blikavý klesá s kmitočtem: $\frac{K_f}{C_{ox}WL}\cdot\frac1f$ [[16, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=22), [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23).
> - Na vstupu: $\frac{4kT\gamma}{g_m}+\frac{K_f}{C_{ox}WL}\cdot\frac1f$ *[vlastní odvození podle* [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23)*]*.
> - Vstupní pár chce **velké** $g_m$, zátěž a zrcadla **malé** *[vlastní odvození podle* [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23)*]*.
> - 1/f snížím plochou [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23), PMOS vstupem nebo chopperem. Vzorkování přidá $kT/C$ *[mimo podklady předmětu]*.

**Zkratky v kapitole**

| Zkratka | Význam |
|---|---|
| **OZ** | operační zesilovač |
| **PMOS** | MOSFET s kanálem typu P, vede při záporném $V_{GS}$ |
| **BJT** | bipolární tranzistor |
| **RC** | odpor a kapacita, časová konstanta $RC$ |
| **WI** | slabá inverze (Weak Inversion) |
| **SI** | silná inverze (Strong Inversion) |
| **CDS** | dvojité korelované vzorkování (Correlated Double Sampling) |
| **NAIO** | předmět Návrh analogových integrovaných obvodů (B2M34NAIO) |
| **MOS** | struktura kov, oxid, polovodič; zkráceně i tranzistor MOSFET (Metal-Oxide-Semiconductor) |
| **IASA** | předmět B2M31IASA |

**Zdroje ke kapitole**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=4)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=2)
- [16] *Model tranzistoru MOSFET*: [[16, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=22), [[16, s. 22–23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=22), [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Zdroje šumu

| Zdroj | Hustota | Vlastnost |
|---|---|---|
| Rezistor (tepelný) | $\overline{v^2}/\Delta f=4kTR$ [V²/Hz] | bílý; 1 kΩ → 4,07 nV/√Hz při 300 K |
| MOS kanál (tepelný) | $\overline{i^2}/\Delta f=4kT\gamma g_m$ [A²/Hz] | bílý; $\gamma\approx\frac23$ pro dlouhý kanál, víc u krátkého |
| MOS blikavý (1/f) | $\overline{v^2}/\Delta f=\dfrac{K_f}{C_{ox}WL}\cdot\dfrac1f$ | pasti na rozhraní Si–SiO₂; PMOS obvykle nižší |
| PN přechod, BJT (výstřelový) | $\overline{i^2}/\Delta f=2qI$ | bílý; ve slabé inverzi platí i pro MOS |

Odpor, blikavý šum a kanál ($\frac83kTg_m$, tedy $\gamma=\frac23$) [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23). Výstřelový šum a nižší šum PMOS jsou *[mimo podklady předmětu]*.

$k=1{,}38\cdot10^{-23}$ J/K, $q=1{,}602\cdot10^{-19}$ C, $K_f$ technologická konstanta *[mimo podklady předmětu]*.

Ideální kondenzátor nešumí, ale na RC článku se integrací ustálí šum **$kT/C$**: pro 1 pF je to 64 µV efektivně, bez ohledu na R *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [16] *Model tranzistoru MOSFET*: [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Vstupní šumové napětí

Šum se přepočítá na vstup, aby šlo porovnávat různě velké zisky:

$$
\frac{\overline{v_{n,in}^2}}{\Delta f}=\frac{4kT\gamma}{g_m}+\frac{K_f}{C_{ox}WL}\frac1f
$$

*Vlastní odvození z [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23): proudový šum kanálu a blikavý šum vydělené $g_m^2$*

![Spektrum vstupního šumu](magistr/B2M34NAIO/img/sum-spektrum.svg)

*Vlastní ilustrační graf: bílá složka 53 nV/√Hz z příkladu níže, lomový kmitočet $f_c$ = 2 kHz je zvolený; složky podle [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23)*

**Lomový kmitočet $f_c$:** obě složky jsou stejné. $f_c=\frac{K_f\,g_m}{4kT\gamma\,C_{ox}WL}$ *[vlastní odvození podle* [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23)*]*. Efektivní hodnota se dostane integrací hustoty přes pásmo; u jednopólového systému je šumová šířka pásma $\frac{\pi}{2}f_{-3dB}$ *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [16] *Model tranzistoru MOSFET*: [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Diferenční pár s aktivní zátěží

$$
\frac{\overline{v_{n,in}^2}}{\Delta f}=2\cdot\frac{4kT\gamma}{g_{m1}}\left(1+\frac{g_{m3}}{g_{m1}}\right)+\text{1/f složka}
$$

*Mimo přednášky: vlastní odvození ze šumu kanálu [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23)*

- Dvojka: šumí oba tranzistory páru *[vlastní úvaha]*.
- Zátěž přispívá v poměru $\frac{g_{m3}}{g_{m1}}$, proto **pár ve WI, zátěž v SI** (stejné pravidlo jako pro offset) *[vlastní odvození podle* [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23)*]*.
- Šum zdroje M5 je souhlasný a v symetrickém páru se odečte *[vlastní úvaha]*.
- Šum 2. stupně se dělí $A_{V1}^2$ a je zanedbatelný (na nízkých kmitočtech) *[vlastní úvaha]*.

**Příklad.** $g_{m1}$ = 12,57 µS, $g_{m3}$ = 7,5 µS, $\gamma=\frac23$, 300 K (návrh z [kap. 6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md)) *[vlastní zadání]*:

**1. Příspěvek zátěže** jako násobek šumu páru

$$
\begin{aligned}
k&=1+\frac{g_{m3}}{g_{m1}}\\[4pt]
&=1+\frac{7{,}5}{12{,}57}\\[4pt]
&=\mathbf{1{,}597}
\end{aligned}
$$

**2. Hustota šumu na vstupu:** dvojka je za dva tranzistory páru, $4kT$ = 1,656·10⁻²⁰ J.

$$
\begin{aligned}
\frac{\overline{v^2}}{\Delta f}&=2\cdot\frac{4kT\gamma}{g_{m1}}\cdot k\\[4pt]
&=2\cdot\frac{1{,}656\cdot10^{-20}\cdot0{,}667}{12{,}57\cdot10^{-6}}\cdot1{,}597\\[4pt]
&=\mathbf{2}{,}81\cdot10^{-15}\ \mathrm{V}^{2}/\mathrm{Hz}
\end{aligned}
$$

**3. Odmocnina** dá obvyklou jednotku

$$
\begin{aligned}
v_n&=\sqrt{2{,}81\cdot10^{-15}}\\[4pt]
&=\mathbf{53}\ \mathrm{nV}/\sqrt{\mathrm{Hz}}
\end{aligned}
$$

*Vlastní výpočet, vstupní vztah [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23)*

**Zdroje ke kapitole**

- [16] *Model tranzistoru MOSFET*: [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Jak šum snížit

| Chci snížit | Udělám | Cena |
|---|---|---|
| tepelný | větší $g_{m1}$ (proud), menší $g_{m3}$ | spotřeba, rozkmit |
| 1/f | větší WL, PMOS vstup | kapacity, plocha |
| 1/f a offset obvodově | chopper, auto-zero, CDS | zvlnění, složitost |
| kT/C | větší C | spotřeba, rychlost |

Opatření plynou ze vztahů pro šum [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23), chopper, auto-zero a CDS jsou *[mimo podklady předmětu]*.

> [!important] Chyták
>
> Šum zrcadla jako **proudového zdroje** je $4kT\gamma g_m$, takže chci **malé** $g_m$. Šum vstupního tranzistoru je $4kT\gamma/g_m$, takže chci **velké** $g_m$ *[vlastní odvození podle* [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23)*]*.

**Zdroje ke kapitole**

- [16] *Model tranzistoru MOSFET*: [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).
