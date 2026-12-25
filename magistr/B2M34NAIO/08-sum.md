# 8 – Šum v analogových obvodech

> [!warning] Mimo podklady
>
> Přednášky ani cvičení NAIO šum neodvozují. Zmiňují jen, že MOS OZ má malý proudový šum a větší šum 1/f ([06 s. 2](https://moodle.fel.cvut.cz/mod/resource/view.php?id=434543&redirect=1#page=2)) a že $e_n$, $i_n$ patří k parametrům OZ ([05 s. 4](https://moodle.fel.cvut.cz/mod/resource/view.php?id=434542&redirect=1#page=4)). Zbytek kapitoly je z obecných znalostí, priorita je nízká.

> **⚡ Rychlé shrnutí**
>
> - Tepelný šum je bílý: rezistor $4kTR$, kanál MOS $4kT\gamma g_m$. Blikavý klesá s kmitočtem: $\frac{K_f}{C_{ox}WL}\cdot\frac1f$.
> - Na vstupu: $\frac{4kT\gamma}{g_m}+\frac{K_f}{C_{ox}WL}\cdot\frac1f$.
> - Vstupní pár chce **velké** $g_m$, zátěž a zrcadla **malé**.
> - 1/f snížím plochou, PMOS vstupem nebo chopperem. Vzorkování přidá $kT/C$.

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

## Zdroje šumu

| Zdroj | Hustota | Vlastnost |
|---|---|---|
| Rezistor (tepelný) | $\overline{v^2}/\Delta f=4kTR$ (V²/Hz) | bílý; 1 kΩ → 4,07 nV/√Hz při 300 K |
| MOS kanál (tepelný) | $\overline{i^2}/\Delta f=4kT\gamma g_m$ (A²/Hz) | bílý; $\gamma\approx\frac23$ pro dlouhý kanál, víc u krátkého |
| MOS blikavý (1/f) | $\overline{v^2}/\Delta f=\dfrac{K_f}{C_{ox}WL}\cdot\dfrac1f$ | pasti na rozhraní Si–SiO₂; PMOS obvykle nižší |
| PN přechod, BJT (výstřelový) | $\overline{i^2}/\Delta f=2qI$ | bílý; ve slabé inverzi platí i pro MOS |

$k=1{,}38\cdot10^{-23}$ J/K, $q=1{,}602\cdot10^{-19}$ C, $K_f$ technologická konstanta.

Ideální kondenzátor nešumí, ale na RC článku se integrací ustálí šum **$kT/C$**: pro 1 pF je to 64 µV efektivně, bez ohledu na R.

## Vstupní šumové napětí

Šum se přepočítá na vstup, aby šlo porovnávat různě velké zisky:

$$
\frac{\overline{v_{n,in}^2}}{\Delta f}=\frac{4kT\gamma}{g_m}+\frac{K_f}{C_{ox}WL}\frac1f
$$

![Spektrum vstupního šumu](magistr/B2M34NAIO/img/sum-spektrum.svg)

*Vlastní ilustrační graf: bílá složka 53 nV/√Hz z příkladu níže, lomový kmitočet $f_c$ = 2 kHz je zvolený.*

**Lomový kmitočet $f_c$:** obě složky jsou stejné. $f_c=\frac{K_f\,g_m}{4kT\gamma\,C_{ox}WL}$. Efektivní hodnota se dostane integrací hustoty přes pásmo; u jednopólového systému je šumová šířka pásma $\frac{\pi}{2}f_{-3dB}$.

## Diferenční pár s aktivní zátěží

$$
\frac{\overline{v_{n,in}^2}}{\Delta f}=2\cdot\frac{4kT\gamma}{g_{m1}}\left(1+\frac{g_{m3}}{g_{m1}}\right)+\text{1/f složka}
$$

- Dvojka: šumí oba tranzistory páru.
- Zátěž přispívá v poměru $\frac{g_{m3}}{g_{m1}}$, proto **pár ve WI, zátěž v SI** (stejné pravidlo jako pro offset).
- Šum zdroje M5 je souhlasný a v symetrickém páru se odečte.
- Šum 2. stupně se dělí $A_{V1}^2$ a je zanedbatelný (na nízkých kmitočtech).

**Příklad.** $g_{m1}$ = 12,57 µS, $g_{m3}$ = 7,5 µS, $\gamma=\frac23$, 300 K (návrh z [kap. 6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md)):

$$
\frac{\overline{v^2}}{\Delta f}=2\cdot\frac{1{,}656\cdot10^{-20}\cdot0{,}667}{12{,}57\cdot10^{-6}}\cdot1{,}597=2{,}81\cdot10^{-15}\ \text{V}^2/\text{Hz}\ \Rightarrow\ 53\ \text{nV}/\sqrt{\text{Hz}}
$$

## Jak šum snížit

| Chci snížit | Udělám | Cena |
|---|---|---|
| tepelný | větší $g_{m1}$ (proud), menší $g_{m3}$ | spotřeba, rozkmit |
| 1/f | větší WL, PMOS vstup | kapacity, plocha |
| 1/f a offset obvodově | chopper, auto-zero, CDS | zvlnění, složitost |
| kT/C | větší C | spotřeba, rychlost |

> [!important] Chyták
>
> Šum zrcadla jako **proudového zdroje** je $4kT\gamma g_m$, takže chci **malé** $g_m$. Šum vstupního tranzistoru je $4kT\gamma/g_m$, takže chci **velké** $g_m$.
