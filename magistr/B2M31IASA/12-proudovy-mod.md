# 12 Přesnost analogového zpracování a proudový mód

*Zdroj:* [`IAS_uvod_analog_CZ.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=1) (s. [1–20](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=1)), [`IAS-P1_uvod.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1_uvod.pdf&page=1) (s. [1–7](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1_uvod.pdf&page=1)), [`IAS-P2_CM.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM.pdf&page=1) (s. [1–4](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM.pdf&page=1)).

## Přesnost a rozlišení

Rozsah $n$ bitů odpovídá dynamice $20\log 2^n \approx 6{,}02\,n$ dB.

| Bitů | Dynamika | 1 LSB z rozsahu | LSB při 5 V |
|---|---|---|---|
| 8 | 48 dB | 0,4 % | 19,5 mV |
| 12 | 72 dB | 0,024 % | 1,22 mV |
| 16 | 96 dB | 0,0015 % | 76 µV |

Pro 12 bitů musí být chyba **celého** řetězce pod asi 0,01–0,02 %. Proto se řeší smyčkový přenos, offset, doba ustálení i šum.

## Co je proudový mód

Signál nese **proud**, ne napětí. Uzly mají malou impedanci, takže napěťové změny jsou malé.

![Řetězec se zpracováním v proudovém módu](magistr/B2M31IASA/img/cm_retez.svg)

*Vlastní schéma podle: [IAS_uvod_analog_CZ.pdf, s. 16](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=16)*

| | Napěťový mód | Proudový mód |
|---|---|---|
| ideální vstup | $Z_{in}\to\infty$ | $Z_{in}\to 0$ |
| ideální výstup | $Z_{out}\to 0$ | $Z_{out}\to\infty$ |
| sčítání signálů | potřebuje zesilovač a odpory | **spojení vodičů** (KCL) |
| rozbočení signálu | spojení vodičů | potřebuje kopie proudu (zrcadla) |
| rozkmit napětí | velký, omezený napájením | malý → vhodné pro **nízké napájení** |
| parazitní kapacity | nabíjejí se na velké napětí | malé $\Delta U$, malé $Z$ → **velká šířka pásma** |
| nelinearita prvků | musí se potlačit | u BJT se vyruší (translineární princip) |

### Proč je napěťový rozkmit malý

$$
U_{BE} = nU_T\ln\left(\frac{I_1}{I_{E0}}+1\right)
$$

*Zdroj: [IAS_uvod_analog_CZ.pdf, s. 9](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=9); [IAS_uvod_analog_CZ.pdf, s. 11](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=11)*

Změní-li se proud 10×, změní se $U_{BE}$ jen o $U_T\ln 10 \approx 60$ mV (pro $n = 1$, 300 K). U MOS v silné inverzi platí odmocninová závislost $U_{GS} = U_{T0}+\sqrt{2I_D/(\mu C_{ox}W/L)}$.

### Kaskáda dvou proudových stupňů

![Kaskáda stupňů v proudovém módu](magistr/B2M31IASA/img/cm_kaskada.svg)

*Vlastní schéma podle: [IAS_uvod_analog_CZ.pdf, s. 13–15](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=13)*

1. Dělič proudu na vstupu: $I_{in} = I_1\dfrac{1}{1+Y_{out1}Z_{in2}}$
2. Zesílení: $K_I I_{in}$
3. Dělič na výstupu: $I_L = K_I I_{in}\dfrac{1}{1+Y_{out2}Z_L}$

$$
P_I = \frac{I_L}{I_1} = K_I\cdot\frac{1}{1+Y_{out1}Z_{in2}}\cdot\frac{1}{1+Y_{out2}Z_L}
$$

*Vlastní odvození z: [IAS_uvod_analog_CZ.pdf, s. 15](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=15)*

Přenos je přesný, když $Y_{out1}Z_{in2}\ll1$ a $Y_{out2}Z_L\ll1$. Proto se u zrcadel tolik řeší výstupní odpor.

> [!important] Shrnutí
>
> Výhody: pásmo, nízké napájecí napětí, snadné sčítání, jednoduché nelineární funkce. Nevýhody: přesnost závisí na **souběhu tranzistorů**, na každý další odběr je potřeba kopie proudu, okolní svět většinou pracuje s napětím (nutné převodníky).
