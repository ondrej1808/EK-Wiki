# 12 Přesnost analogového zpracování a proudový mód

## Přesnost a rozlišení

Rozsah $n$ bitů odpovídá dynamice $20\log 2^n \approx 6{,}02\,n$ dB *[vlastní výpočet podle* [[4, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=6)*]*.

| Bitů | Dynamika | 1 LSB z rozsahu | LSB při 5 V |
|---|---|---|---|
| 8 | 48 dB | 0,4 % | 19,5 mV [[4, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=6), *[vlastní výpočet]* |
| 12 | 72 dB | 0,024 % | 1,22 mV [[4, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=6), *[vlastní výpočet]* |
| 16 | 96 dB | 0,0015 % | 76 µV [[4, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=6), *[vlastní výpočet]* |

Pro 12 bitů musí být chyba **celého** řetězce pod asi 0,01–0,02 %. Proto se řeší smyčkový přenos, offset, doba ustálení i šum *[vlastní výpočet podle* [[4, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=6)*]*.

**Zdroje ke kapitole**

- [4] ŠUBRT, O. *Analogová technika a její budoucnost*: [[4, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=6)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Co je proudový mód

Signál nese **proud**, ne napětí. Uzly mají malou impedanci, takže napěťové změny jsou malé [[4, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=11), [[4, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=12), [[4, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=18).

![Řetězec se zpracováním v proudovém módu](magistr/B2M31IASA/img/cm_retez.svg)

*Vlastní schéma podle: [[4, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=16)*

| | Napěťový mód | Proudový mód |
|---|---|---|
| ideální vstup | $Z_{in}\to\infty$ | $Z_{in}\to 0$ [[4, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=12), *[mimo podklady předmětu]* |
| ideální výstup | $Z_{out}\to 0$ | $Z_{out}\to\infty$ [[4, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=12), *[mimo podklady předmětu]* |
| sčítání signálů | potřebuje zesilovač a odpory | **spojení vodičů** (KCL) *[vlastní úvaha]* |
| rozbočení signálu | spojení vodičů | potřebuje kopie proudu (zrcadla) *[vlastní úvaha]* |
| rozkmit napětí | velký, omezený napájením | malý → vhodné pro **nízké napájení** [[4, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=8), [[4, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=12) |
| parazitní kapacity | nabíjejí se na velké napětí | malé $\Delta U$, malé $Z$ → **velká šířka pásma** [[4, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=12), [[4, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=18) |
| nelinearita prvků | musí se potlačit | u BJT se vyruší (translineární princip) [[4, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=10), [[4, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=11) |

### Proč je napěťový rozkmit malý

$$
U_{BE} = nU_T\ln\left(\frac{I_1}{I_{E0}}+1\right)
$$

*Zdroj: [[4, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=9); [[4, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=11)*

Změní-li se proud 10×, změní se $U_{BE}$ jen o $U_T\ln 10 \approx 60$ mV (pro $n = 1$, 300 K). U MOS v silné inverzi platí odmocninová závislost $U_{GS} = U_{T0}+\sqrt{2I_D/(\mu C_{ox}W/L)}$ *[vlastní výpočet podle* [[4, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=11)*]*, [[4, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=11).

### Kaskáda dvou proudových stupňů

![Kaskáda stupňů v proudovém módu](magistr/B2M31IASA/img/cm_kaskada.svg)

*Vlastní schéma podle: [[4, s. 13–15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=13)*

1. Dělič proudu na vstupu: $I_{in} = I_1\dfrac{1}{1+Y_{out1}Z_{in2}}$ [[4, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=15)
2. Zesílení: $K_I I_{in}$ [[4, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=15)
3. Dělič na výstupu: $I_L = K_I I_{in}\dfrac{1}{1+Y_{out2}Z_L}$ [[4, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=15)

$$
P_I = \frac{I_L}{I_1} = K_I\cdot\frac{1}{1+Y_{out1}Z_{in2}}\cdot\frac{1}{1+Y_{out2}Z_L}
$$

*Vlastní odvození z: [[4, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=15)*

Přenos je přesný, když $Y_{out1}Z_{in2}\ll1$ a $Y_{out2}Z_L\ll1$. Proto se u zrcadel tolik řeší výstupní odpor [[4, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=14), *[vlastní úvaha]*.

> [!important] Shrnutí
>
> Výhody: pásmo, nízké napájecí napětí, snadné sčítání, jednoduché nelineární funkce. Nevýhody: přesnost závisí na **souběhu tranzistorů**, na každý další odběr je potřeba kopie proudu, okolní svět většinou pracuje s napětím (nutné převodníky) [[4, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=8), [[4, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=12), [[4, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=18), *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [4] ŠUBRT, O. *Analogová technika a její budoucnost*: [[4, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=8), [[4, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=9), [[4, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=10), [[4, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=11), [[4, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=12), [[4, s. 13–15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=13), [[4, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=14), [[4, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=15), [[4, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=16), [[4, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=18)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

