# Otázky ke 2. části zkoušky: 21–41

Znění otázek je přesně podle vyučujícího (`moodle/00_otazky_ke_2_casti_zkousky.txt`). Odpovědi jsou sestavené z přednášek, u každé je zdroj. Co v podkladech není, je označené. Pokračování: [otázky 1–20](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F27a-otazky-2-cast-zkousky.md).

**Jak text používat:** rámeček ⚡ Rychlá odpověď je to, co napsat do testu (u kreslicích otázek i co nakreslit a popsat). Část 📝 Vysvětlení obsahuje schémata, odvození, příklady a na konci zdroj se stranou.

**Simulace s kuličkami** (jak v zapojení tečou proudy): [zrcadla](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F13-proudova-zrcadla.md), [diferenční pár](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F17-ota-a-gm-c.md), [TIA](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F15-cfa-tia-odvozeni-a-srovnani.md), [kvadrátor](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F14-translinearni-princip.md), [nábojová pumpa](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F21-nabojove-pumpy.md), [spínaný kapacitor](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F23-sc-obvody.md), [SI buňka](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F24-si-bunky-a-realne-vlivy.md).

**Značení:** $U_T = kT/q$ je teplotní napětí (25,85 mV při 300 K), $U_{T0}$ prahové napětí tranzistoru MOS, $U_{BE}$ ($U_{EB}$) napětí báze–emitor, $n$ činitel sklonu ve slabé inverzi, $IC$ inverzní faktor, $g_m$ strmost (transkonduktance), $p$ Laplaceův operátor, $f_c$ mezní kmitočet sítě nebo hodinový kmitočet SC obvodů, $f_T$ tranzitní kmitočet, $SR$ rychlost přeběhu (slew rate, největší rychlost změny výstupního napětí $du/dt$, ve V/µs), $G_I$ přenos ideální operační sítě, φ₁ a φ₂ fáze hodin, $D$ vstupní číslo převodníku.


<div style="margin:0.75em 0 1em;padding:0.75em 1em;border:1px solid #bfdbfe;border-radius:10px;background:#eff6ff;">
<strong>📺 YouTube playlist – IASA zkouškové otázky (#01–#41):</strong> <a href="https://www.youtube.com/playlist?list=PLYhDWPXk-xl8" target="_blank" rel="noopener">IASA – Zkouškové otázky (animovaná videa se schématy, kapitolami a CZ/EN titulky) ↗</a><br>
<strong>🎬 Celovečerák (všech 41 otázek v jednom videu · 3:02:39):</strong> <a href="https://youtu.be/GdoYCeIFxR8" target="_blank" rel="noopener">IASA druhá část zkoušky kolorizováno ↗</a>
</div>
## 21. Mikropříkonové obvody, silná a slabá inverze
> **Znění:** Mikropříkonové obvody: motivace použití versus technologické a obvodové limity. Stručně vysvětlete pojmy silná a slabá inverze a inverzní faktor. Jak lze nastavit pracovní režim tranzistorů do oblasti silné a slabé inverze?

> **⚡ Rychlá odpověď**
>
> - **Motivace:** malá spotřeba kvůli výdrži zařízení a klesající napájecí napětí nových technologií. Platí se rychlostí nebo dynamickým rozsahem [[2, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=2).
> - **Limity technologické:** svodové proudy, prahové napětí $U_{T0}$ [[1, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=5). **Obvodové:** nejmenší příkon na jeden pól $P = 8kTf\cdot\frac{U_{DD}}{U_{pp}}\cdot\frac SN$, parazitní kapacity, přídavný šum [[2, s. 5]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=5).
> - **Silná inverze** ($U_{GS}>U_{T0}$): kvadratická závislost $I_D$ na $U_{GS}$ [[1, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=8). **Slabá** ($U_{GS}<U_{T0}$): exponenciální závislost, $g_m = \frac{I_D}{nU_T}$ [[1, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=10).
> - **Inverzní faktor:** $IC = \frac{I_D}{I_{lim}}$, $I_{lim} = 2nU_T^2\mu C_{ox}\frac WL$. Slabá < 0,1; střední 0,1–10; silná > 10 [[1, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=13).
> - **Nastavení:** pro daný proud poměrem W/L. Slabá = velké W/L, silná = malé W/L [[1, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=13).


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #21 (4:02 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/jzh3NwuLfV4" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/jzh3NwuLfV4" title="IASA #21 – Mikropříkonové obvody, silná a slabá inverze" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Motivace:** autonomie zařízení a snižování napájecího napětí s vývojem technologií. Příklad: čtvercový NMOS (W = L) má na prahu ještě 450 nA, což je víc, než odebírá celý integrovaný obvod pro hodinky [[2, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=2).

**Limity technologické:** statický příkon závisí na svodovém proudu a ten na teplotě, délce kanálu a tunelování v oxidu. Omezuje i napájecí a prahové napětí a největší dosažitelná strmost [[1, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=5).

**Limity obvodové:** dynamický příkon číslicové části je $P = fCU_{DD}^2$ [[1, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=6). Analogová část má absolutní mez na jeden pól, danou poměrem signálu k šumu:

$$
P = 8kTf\cdot\frac{U_{DD}}{U_{pp}}\cdot\frac SN
$$

Větší přesnost proto vždy stojí příkon a signál má co nejvíc využít napájecí rozsah [[2, s. 5]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=5). Další ztráty: proud do nastavení pracovních bodů, větší součástky kvůli přesnosti (větší kapacity), přídavný šum [[2, s. 6]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=6). Slabá inverze je navíc pomalá: $f_T\sim\mu\frac{U_T}{2\pi L^2}$ [[1, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=14).

**Silná inverze** ($U_{GS}>U_{T0}$): kvadratická závislost. V saturaci s $n = 1+C_d/C_{ox}$, $\beta = \mu C_{ox}W/L$ [[1, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=8):

$$
I_D = \frac{\beta}{2n}(U_G-nU_S-U_{T0})^2,\qquad g_m = \sqrt{\frac{2\beta I_D}{n}}
$$

**Slabá inverze** ($U_{GS}<U_{T0}$): proud teče kanálem už pod prahovým napětím a závislost je exponenciální [[1, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=10), podobně jako u bipolárního tranzistoru [[1, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=14):

$$
I_D = I_{D0}\,e^{\frac{U_G}{nU_T}}\left(e^{-\frac{U_S}{U_T}}-e^{-\frac{U_D}{U_T}}\right),\qquad \boxed{g_m = \frac{I_D}{nU_T}}
$$

Saturace nastane už při $U_{DS}\approx4U_T\approx100$ mV [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16). V silné inverzi je proud driftový, ve slabé difuzní *[mimo podklady předmětu]*.

**Inverzní faktor (koeficient inverze):** slabá inverze je pro $IC$ < 0,1, střední pro 0,1–10, silná pro $IC$ > 10 [[1, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=13).

$$
\boxed{IC = \frac{I_D}{I_{lim}}},\qquad I_{lim} = 2nU_T^2\,\mu C_{ox}\frac WL
$$

![](magistr/B2M31IASA/img/slaba_inverze.png)

*Vlastní graf podle* [[1, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=12) *a* [[3, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=7)

**Nastavení režimu:** pro daný proud rozhoduje **poměr W/L**. **Slabá:** velké W/L (např. 20/1 µm). **Silná:** malé W/L (dlouhý kanál, např. 1/20 µm) [[1, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=13). Stejný proud 50 nA dá slabou inverzi u NMOS s W = 10 L a silnou s L = 100 W [[2, s. 13]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=13).

Předpětí se nastavuje **proudem** (zrcadlem), ne napětím: závislost na $U_{GS}$ je exponenciální [[1, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=10) a $U_{T0}$ má rozptyl [[1, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15). *[závěr je vlastní úvaha]*

**Příklad z návrhu OZ v předmětu NAIO** (první stupeň dvoustupňového OZ): diferenčním párem i zrcadlem nad ním teče **stejný proud** 1,4 µA, každý ale pracuje v jiném režimu [[36, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=4). Šířka se počítá ze zvoleného $IC$: $W = \frac{I_DL}{I_\square\,IC}$, kde $I_\square$ je $I_{lim}$ pro W/L = 1 [[36, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=8).

| | Diferenční pár (NMOS) | Zrcadlo jako zátěž (PMOS) |
|---|---|---|
| zvolený režim | $IC$ = 0,1, hranice **slabé** inverze [[36, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=8) | $IC$ = 10, hranice **silné** inverze [[36, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=4) |
| $I_\square$ | 388 nA [[37, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=4) | 106 nA [[37, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=4) |
| zvolené $L$ | 0,4 µm [[36, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=8) | 10 µm [[36, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=4) |
| vypočtené $W$ | $\frac{1400\cdot0{,}4}{388\cdot0{,}1}\approx$ **14 µm** [[36, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=8) | $\frac{1400\cdot10}{106\cdot10}\approx$ **13 µm** [[36, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=4) |
| poměr W/L | **35** (široký, krátký) *[vlastní výpočet]* | **1,3** (dlouhý kanál) *[vlastní výpočet]* |
| výsledek | $g_m/I_D\approx27{,}6$ V⁻¹, téměř největší možné [[36, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=9) | $U_{DS,sat}\approx200$ mV [[36, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=4) |

Aby měl pár větší zisk, prodlouží se mu kanál na 1,6 µm. Tím $IC$ stoupne na 0,4 (střední inverze), ale $g_m/I_D$ klesne jen na 24,9 V⁻¹ [[36, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=9). Proč má každý blok jiný režim, řeší otázka 22.

**Zdroje k otázce**

- [1] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[1, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=5), [[1, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=6), [[1, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=8), [[1, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=10), [[1, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=12), [[1, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=13), [[1, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=14), [[1, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15), [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16)
- [2] DELLEA, M. *Weak-Inversion in Analog Design*: [[2, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=2), [[2, s. 5]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=5), [[2, s. 6]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=6), [[2, s. 13]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=13)
- [3] DOBEŠ, J. *Srovnání vlastností modelů EKV a BSIM, základní rysy modelu EKV*: [[3, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=7)
- [36] BARRI, D. *Operation Amplifier (OpAmp) in ICs*: [[36, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=4), [[36, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=8), [[36, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=9)
- [37] BARRI, D. *Current Mirror (CM) in ICs*: [[37, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=4)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [20](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F20-mikroprikonove-obvody-a-reference.md).

## 22. Diferenční pár a zrcadlo ve slabé a silné inverzi
> **Znění:** Mikropříkonové obvody – diferenční pár a proudové zrcadlo ve slabé a silné inverzi. Uveďte u obou těchto základních obvodů výhody a nevýhody při jejich nastavení do obou jmenovaných režimů a vysvětlete, v kterém režimu je účelné každý z těchto bloků provozovat.

> **⚡ Rychlá odpověď**
>
> **Zrcadlo patří do silné inverze, diferenční pár do slabé** [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16), [[1, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17). Zeleně je to, co je dobré:
>
> | Zapojení a režim | + Výhody | − Nevýhody |
> |---|---|---|
> | **Zrcadlo, slabá inverze** | <span style="display:block;background:#d9f2df;color:#14361d;padding:4px 7px;border-radius:5px">stačí malé napětí, $U_{DS,sat}\approx100$ mV [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16)</span> | velká chyba proudu, velký proudový šum, pomalé [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16) |
> | <span style="display:block;background:#d9f2df;color:#14361d;padding:4px 7px;border-radius:5px">**Zrcadlo, silná inverze** ✅</span> | <span style="display:block;background:#d9f2df;color:#14361d;padding:4px 7px;border-radius:5px">**přesný proud**, menší šum, rychlejší [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16)</span> | potřebuje větší $U_{DS,sat}$ [[1, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=12) |
> | <span style="display:block;background:#d9f2df;color:#14361d;padding:4px 7px;border-radius:5px">**Pár, slabá inverze** ✅</span> | <span style="display:block;background:#d9f2df;color:#14361d;padding:4px 7px;border-radius:5px">**nejmenší offset**, malý napěťový šum, největší $g_m/I_D$ [[1, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17)</span> | malý vstupní rozkmit, pevně daný $U_T$ [[1, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=18) |
> | **Pár, silná inverze** | <span style="display:block;background:#d9f2df;color:#14361d;padding:4px 7px;border-radius:5px">rozkmit lze zvětšit s $\sqrt{IC}$ [[1, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=18)</span> | větší offset a šum [[1, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17) |
>
> **Proč:** dva tranzistory nikdy nejsou stejné, prahové napětí se liší o $\sigma_T$ (jednotky mV) a $\beta$ o $\sigma_\beta$ (procenta) [[1, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15). Rozhoduje $\frac{g_m}{I_D}$, které je největší ve slabé inverzi:
> - **zrcadlo** (stejné $U_{GS}$) má chybu **proudu v %**: $\sigma\left(\frac{\Delta I}{I}\right) = \sqrt{\sigma_\beta^2+\left(\frac{g_m}{I_D}\sigma_T\right)^2}$, chce **malé** $\frac{g_m}{I_D}$ [[1, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15),
> - **pár** (stejný proud) má chybu **napětí v mV** (offset): $\sigma(\Delta U_G) = \sqrt{\sigma_T^2+\left(\frac{I_D}{g_m}\sigma_\beta\right)^2}$, chce **velké** $\frac{g_m}{I_D}$ [[1, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17).


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #22 (3:29 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/03bjiPfwc5A" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/03bjiPfwc5A" title="IASA #22 – Diferenční pár a zrcadlo ve slabé a silné inverzi" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

Oba bloky se skládají ze dvou „stejných“ tranzistorů. Po výrobě se liší prahové napětí o $\sigma_T$ = 1–10 mV a $\beta$ o $\sigma_\beta$ = 0,2–20 % [[1, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15). U zrcadla se milivolty rozdílu prahů převedou na **procenta proudu** přes $\frac{g_m}{I_D}$ [[1, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15), u páru zůstanou jako **napětí** mezi vstupy, tedy offset [[1, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17).

**Stejné tranzistory, čtyři výsledky** pro $\sigma_T$ = 5 mV, $\sigma_\beta$ = 2 % a $nU_T$ = 40 mV [[2, s. 17]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=17):

| | Slabá inverze ($IC$ = 0,01) | Silná inverze ($IC$ = 100) |
|---|---|---|
| $\frac{g_m}{I_D}$ | 25 V⁻¹ | 2,4 V⁻¹ |
| chyba proudu **zrcadla** | asi 12,5 % | <span style="display:block;background:#d9f2df;color:#14361d;padding:4px 7px;border-radius:5px">asi 2,3 %</span> |
| offset **páru** | <span style="display:block;background:#d9f2df;color:#14361d;padding:4px 7px;border-radius:5px">asi 5 mV</span> | asi 10 mV |

*[vlastní výpočet ze vztahů* [[1, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15), [[1, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17)*, souhlasí s grafem* [[2, s. 17]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=17)*]*

Rozepsáno pro slabou inverzi: $\frac{1}{nU_T} = \frac{1}{40\text{ mV}} = 25$ V⁻¹, a proto rozdíl prahů 5 mV změní proud o $5\text{ mV}\cdot25\text{ V}^{-1} = 12{,}5$ %. U páru zůstane 5 mV jako offset, rozptyl $\beta$ přidá jen $\frac{2\,\%}{25\text{ V}^{-1}} = 0{,}8$ mV. *[vlastní výpočet]*

**Další rozdíly:**

- **Zrcadlo ve slabé inverzi** má větší hustotu proudového šumu a nízký mezní kmitočet, výhodou je jen malé $U_{DS,sat}\approx4U_T\approx100$ mV a $U_{GS}<U_{T0}$ [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16).
- **Pár ve slabé inverzi** má menší hustotu napěťového šumu díky velkému $g_m$ [[1, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17). Platí za to velkým W/L [[2, s. 13]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=13), tedy i velkou vstupní kapacitou *[vlastní úvaha]*.

**Převodní charakteristika páru** [[1, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=18):

- slabá: $I_{od} = I_0\tanh\dfrac{U_{id}}{2nU_T}$, rozkmit je pevně dán $U_T$; chyba 1 % už při $0{,}35\,nU_T$, 10 % při $1{,}17\,nU_T$ [[1, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=18),
- silná: $I_{od} = I_0\dfrac{U_{id}}{U_{DSsat}}\sqrt{2-\left(\dfrac{U_{id}}{U_{DSsat}}\right)^2}$, rozkmit roste s $\sqrt{IC}$; chyba 1 % při $0{,}2\,U_{DSsat}$, 10 % při $0{,}62\,U_{DSsat}$ [[1, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=18).

**Příklad z praxe:** v návrhu OZ z předmětu NAIO teče párem i zrcadlem 1,4 µA. Pár má $IC$ = 0,1 a W/L = 14/0,4 µm [[36, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=8), zrcadlo $IC$ = 10 a W/L = 13/10 µm [[36, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=4). Výpočet je u otázky 21.

**Zdroje k otázce**

- [1] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[1, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=12), [[1, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15), [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16), [[1, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17), [[1, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=18)
- [2] DELLEA, M. *Weak-Inversion in Analog Design*: [[2, s. 13]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=13), [[2, s. 17]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=17)
- [36] BARRI, D. *Operation Amplifier (OpAmp) in ICs*: [[36, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=4), [[36, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=8)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [20](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F20-mikroprikonove-obvody-a-reference.md).

## 23. Millerovský OZ a jeho parametry

> **Znění:** Metodika návrhu OZ pro dosažené parametry. Načrtněte základní schéma Millerovského OZ a vysvětlete na kterých obvodových prvcích závisí šířka pásma BW, zesílení A0, rychlost přeběhu SR, šum a proudová spotřeba OZ.

> **⚡ Rychlá odpověď**
>
> **Nakresli:** 1. stupeň = pár M1, M2 se zrcadlem M3, M4 a zdrojem $I_0$ (Mb1); 2. stupeň = M5 se společným sourcem a zátěží Mb2; $C_c$ mezi výstupem a hradlem M5, na výstupu $C_L$ [[1, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=19).
>
> ![](magistr/B2M31IASA/img/oz_miller.svg)
>
> *Podle: [[1, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=19)*
>
> - **BW:** $GBW = \frac{g_{m1}}{2\pi C_c}$ (pár, $C_c$); druhý pól $\frac{g_{m5}}{2\pi C_L}$ musí být výš *[vlastní výpočet podle* [[1, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=20), [[1, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=25)*]*.
> - **$A_0$:** $\frac{g_{m1}}{g_{ds2}+g_{ds4}}\cdot\frac{g_{m5}}{g_{ds5}+g_{dsb2}}$ ($g_m$ a délky kanálů) [[1, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=20), [[1, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=25).
> - **SR:** $\frac{I_0}{C_c}$ *[vlastní výpočet podle* [[1, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=23)*]*. **Šum:** velké $g_{m1}$ [[1, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=20), malé $g_{m3}$, velká plocha pro 1/f *[mimo podklady předmětu]*.
> - **Spotřeba:** $U_{DD}(I_{bias}+I_0+I_{b2})$, poměry W/L v Mb, Mb1, Mb2 *[vlastní výpočet podle* [[1, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=26)*]*.


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #23 (4:00 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/uWqk1TclIJs" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/uWqk1TclIJs" title="IASA #23 – Millerovský OZ a jeho parametry" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**1. stupeň** = OTA (pár M1, M2 a zrcadlo M3, M4), **2. stupeň** = M5 se společným sourcem a aktivní zátěží Mb2 [[1, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=19). $C_c$ je **Millerova kompenzace** mezi výstupem a vstupem 2. stupně [[1, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=19). Zrcadlo Mb, Mb1, Mb2 nastavuje klidové proudy z $I_{bias}$ [[1, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=26). **Režimy:** M1, M2 slabá inverze (velké $g_m$, malý offset a šum) [[1, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=20); M3, M4 a Mb silná inverze (přesné zrcadlo, malá parazitní kapacita) [[1, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=22), [[1, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=23). **Kompenzace:** $C_c$ sníží první pól, druhý posune výš („pole splitting“) a vytvoří nulu $g_{m5}/C_c$ v pravé polorovině, která zhorší fázi [[1, s. 24]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=24); odstraní ji odpor $1/g_{m5}$ v sérii s $C_c$ *[mimo podklady předmětu]*. Stabilita: $f_2\ge$ asi 2 až 3 $GBW$ *[mimo podklady předmětu]*.

### Parametry a rozhodující prvky

| Parametr | Vztah | Rozhodující prvky |
|---|---|---|
| **zesílení $A_0$** | $\dfrac{g_{m1}}{g_{ds2}+g_{ds4}}\cdot\dfrac{g_{m5}}{g_{ds5}+g_{dsb2}}$ | $g_m$ páru a M5; délka kanálu M2, M4, M5, Mb2 (malé $g_{ds}$) [[1, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=20), [[1, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=22), [[1, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=25) |
| **pásmo** | $GBW = \dfrac{g_{m1}}{2\pi C_c}$, druhý pól $f_2\approx\dfrac{g_{m5}}{2\pi C_L}$ | $g_{m1}$ ($I_0$, W/L páru), $C_c$; $g_{m5}$ a $C_L$ určí, kam až se dá pásmo zvětšit *[vlastní výpočet podle* [[1, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=20), [[1, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=25)*]* |
| **rychlost přeběhu** | $SR = \dfrac{I_0}{C_c}$, na výstupu nejvýš $\dfrac{I_{b2}-I_0}{C_L}$ | $I_0$ = proud Mb1, $C_c$, proud Mb2 *[vlastní výpočet podle* [[1, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=23)*]* |
| **šum** | $\overline{u_n^2}\approx\dfrac{8kT\gamma}{g_{m1}}\left(1+\dfrac{g_{m3}}{g_{m1}}\right)\Delta f$ | velké $g_{m1}$ (pár), malé $g_{m3}$ (zrcadlo); 1/f: velká plocha *[mimo podklady předmětu]* |
| **spotřeba** | $P = U_{DD}(I_{bias}+I_0+I_{b2})$ | $I_{bias}$, poměry W/L v Mb, Mb1, Mb2 *[vlastní výpočet podle* [[1, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=26)*]* |

**Postup návrhu:** 1. vstupní rozsah → typ páru (NMOS pro vysoké, PMOS pro nízké souhlasné napětí) [[1, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=21). 2. $SR$, šum → $C_c$, $I_0$. 3. $GBW$ → $g_{m1}$ → W/L. 4. $C_L$ a stabilita → $g_{m5}$, proud 2. stupně. 5. $A_0$ → délky kanálů. 6. kontrola spotřeby a simulace *[vlastní úvaha]*.

**Příklad:** $I_0$ = 1 µA, slabá inverze ($n$ = 1,3): $g_{m1} = \frac{0{,}5\,\mu\text A}{1{,}3\cdot25{,}85\,\text{mV}}$ = 14,9 µS *[vlastní výpočet podle* [[1, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=10)*]*. S $C_c$ = 2 pF je $GBW$ = 1,18 MHz a $SR$ = 0,5 V/µs. Ve slabé inverzi tedy $SR$ i $GBW$ určuje tentýž proud *[vlastní výpočet]*.

**Pozor:** snímek 25 uvádí u výstupního stupně „GBW ≈ $g_{m5}/C_L$“, [[1, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=25), to je ale poloha **druhého pólu** *[vlastní úvaha]*.

**Zdroje k otázce**

- [1] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[1, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=10), [[1, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=19), [[1, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=20), [[1, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=21), [[1, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=22), [[1, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=23), [[1, s. 24]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=24), [[1, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=25), [[1, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=26)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [20](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F20-mikroprikonove-obvody-a-reference.md).

## 24. Band-gap: blokový diagram a teplotní kompenzace

> **Znění:** Architektury mikropříkonových obvodů. Nakreslete blokový diagram a vysvětlete princip obvodu typu band-gap. Zapište zjednodušené vztahy pro jednotlivé složky výstupního napětí. Jaké jsou teplotní závislosti těchto složek a jak dochází k jejich kompenzaci?

> **⚡ Rychlá odpověď**
>
> **Nakresli:** zdroj $U_{EB}$ a zdroj $\Delta U_{EB}$ násobený $K$ → součet → $U_{REF} = U_{EB}+K\,\Delta U_{EB}$ [[1, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=30).
>
> ![](magistr/B2M31IASA/img/bandgap_blok.svg)
>
> - $U_{EB} = U_T\ln\frac{I_C}{I_S}\approx0{,}65$ V, s teplotou **klesá** asi −2 mV/K (CTAT) [[1, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=28). Schéma podle [[1, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=30).
> - $\Delta U_{EB} = \frac{kT}{q}\ln\frac{J_1}{J_2}$, s teplotou **roste** (PTAT) [[1, s. 29]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=29); pro $J_1/J_2 = 10$ asi +0,2 mV/K *[vlastní výpočet podle* [[1, s. 29]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=29)*]*.
> - **Kompenzace:** $\frac{dU_{EB}}{dT}+K\frac kq\ln\frac{J_1}{J_2} = 0$ → $K\approx10$, $U_{REF}\approx1{,}25$ V *[vlastní výpočet podle* [[1, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=30)*]*, blízko napětí zakázaného pásu $U_{G0}$ = 1,205 V [[1, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=27). Zbude mírné zakřivení [[1, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=30).


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #24 (3:34 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/0KxBnneJvz0" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/0KxBnneJvz0" title="IASA #24 – Band-gap: blokový diagram a teplotní kompenzace" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Princip:** sečtou se dvě napětí s **opačnou teplotní závislostí** tak, aby se závislosti vyrušily [[1, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=30).

$$
\boxed{U_{REF} = U_{EB}+K\,\Delta U_{EB}}
$$

*Zdroj: [[1, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=30)*

**1. Složka $U_{EB}$** (přechod emitor–báze při stálém proudu) ([[1, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=28)):

$$
U_{EB} = U_T\ln\frac{I_C}{I_S(T)}\approx650\ \text{mV při 300 K},\qquad \frac{dU_{EB}}{dT}\approx-2\ \text{mV/K}
$$

Klesá (CTAT) [[1, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=28), protože $I_S$ s teplotou silně roste *[mimo podklady předmětu]*. Pro $T\to0$ K se blíží napětí zakázaného pásu $U_{G0}$ = 1,205 V [[1, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=27), odtud název.

**2. Složka $\Delta U_{EB}$** (rozdíl dvou přechodů s různou proudovou hustotou) ([[1, s. 29]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=29)):

$$
\Delta U_{EB} = U_{EB1}-U_{EB2} = \frac{kT}{q}\ln\frac{J_1}{J_2} = \frac{kT}{q}\ln\left(\frac{I_{C1}}{I_{C2}}\cdot\frac{A_2}{A_1}\right)
$$

$I_S$ se vyruší, zůstane napětí **přímo úměrné absolutní teplotě** (PTAT). Pro $J_1/J_2 = 10$ je 60 mV při 300 K [[1, s. 29]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=29) a drift $\frac kq\ln10$ = +0,198 mV/K; samotné $U_T$ má +0,086 mV/K *[vlastní výpočet podle* [[1, s. 29]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=29)*]*.

**3. Kompenzace:** derivace součtu se položí rovna nule:

$$
\frac{dU_{EB}}{dT}+K\frac kq\ln\frac{J_1}{J_2} = 0\ \Rightarrow\ K = \frac{2}{0{,}198}\approx10
$$

*[vlastní výpočet podle* [[1, s. 28–30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=28)*]*

$$
U_{REF}\approx0{,}65+10{,}1\cdot0{,}0595 = 1{,}25\ \text V
$$

Hodnota vyjde blízko $U_{G0}$ bez ohledu na proudy a plochy, jen pokud je kompenzace správná (přesně závisí na skutečném $dU_{EB}/dT$). (vzorec: vlastní výpočet z: [[1, s. 28–30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=28))

**Zbytková závislost:** $U_{EB}(T)$ není přesně přímka. Křivka $U_{REF}(T)$ je proto mírná parabola s nulovou směrnicí jen při jedné teplotě [[1, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=30), [[1, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=33).

**Zdroje k otázce**

- [1] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[1, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=27), [[1, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=28), [[1, s. 28–30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=28), [[1, s. 29]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=29), [[1, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=30), [[1, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=33)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [20](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F20-mikroprikonove-obvody-a-reference.md).

## 25. Band-gap: schéma, rovnice, skutečné vlastnosti

> **Znění:** Architektury mikropříkonových obvodů. Načrtněte schéma jednoduchého obvodu typu band-gap, napište rovnici pro jeho výstupní napětí a vyjmenujte jeho reálné vlastnosti.

> **⚡ Rychlá odpověď**
>
> **Nakresli:** z výstupu OZ dvě větve: $R_1$–T1 a $R_3$–$R_2$–T2 (větší plocha). T1, T2 jsou PNP s bází a kolektorem na zemi. Vstup + na emitor T1, vstup − mezi $R_3$ a $R_2$ [[1, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=32).
>
> ![](magistr/B2M31IASA/img/bandgap_cmos.svg)
>
> *Podle: [[1, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=32)*
>
> $$
> U_{REF} = U_{EB1}+\frac{R_3}{R_2}\Delta U_{EB}\approx1{,}25\ \text V,\qquad \Delta U_{EB} = U_T\ln\left(\frac{R_3}{R_1}\cdot\frac{A_2}{A_1}\right)
> $$
>
> **Skutečné vlastnosti:** nutný startovací obvod (stabilní stav s nulovým proudem), možná nestabilita, teplotní závislost odporů, neideální tranzistory, zakřivení $U_{REF}(T)$ [[1, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=33), offset OZ zesílený asi $(1+R_3/R_2)$krát, konečné PSRR, šum *[mimo podklady předmětu]*. (vzorec: [[1, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=32))


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #25 (3:43 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/FOrQ92dfFbk" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/FOrQ92dfFbk" title="IASA #25 – Band-gap: schéma, rovnice, skutečné vlastnosti" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Funkce:** OZ se zápornou zpětnou vazbou udržuje oba vstupy na stejném napětí. T1 a T2 jsou parazitní vertikální PNP (kolektor = substrát) [[1, s. 31]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=31), T2 má větší plochu. Vstupy OZ: $U_{EB1} = I_{C2}R_2+U_{EB2}$. Na $R_2$ je tedy $\Delta U_{EB} = U_{EB1}-U_{EB2}$ a proud $I_{C2} = \Delta U_{EB}/R_2$ (PTAT). Tentýž proud teče přes $R_3$, výstup je $U_{REF} = U_{EB1}+I_{C2}R_3$ ([[1, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=32)):

$$
\boxed{U_{REF} = U_{EB1}+\frac{R_3}{R_2}\,\Delta U_{EB}},\qquad \Delta U_{EB} = U_T\ln\left(\frac{I_{C1}}{I_{C2}}\cdot\frac{A_2}{A_1}\right),\qquad \frac{I_{C1}}{I_{C2}} = \frac{R_3}{R_1}
$$

Zesílení $K = R_3/R_2$ je **poměr odporů** [[1, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=32). **Příklad:** $R_1 = R_3$, $A_2/A_1$ = 8 → $\Delta U_{EB}$ = 53,8 mV, $K$ = 11,2, $U_{REF}$ ≈ 1,25 V *[vlastní výpočet podle* [[1, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=32)*]*.

**Výhody proti Zenerově diodě:** teplotní koeficient nastavitelný poměrem $R_3/R_2$, rozptyl technologie odstraní trimování, malá spotřeba 10–100 µA [[1, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=32).

**Skutečné vlastnosti:**

- **start obvodu:** existuje i stabilní stav s nulovým proudem → je nutný **startovací obvod** [[1, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=33),
- **nestabilita smyčky**, zákmity při rozběhu (OZ má kladnou i zápornou vazbu, záporná musí převažovat) [[1, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=33),
- **teplotní závislost odporů** (mění proudy, v poměru se vyruší jen zčásti) [[1, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=33),
- **odchylky tranzistorů od ideální exponenciály:** malé β ≈ 10, odpor báze asi 1 kΩ, proto pracovní rozsah asi 1–100 µA [[1, s. 31]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=31), [[1, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=33),
- **zakřivení** $U_{REF}(T)$ (parabola) [[1, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=30), [[1, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=33),
- **offset OZ** se zesílí asi $(1+R_3/R_2)$krát: 1 mV → asi 12 mV, často největší chyba *[mimo podklady předmětu]*,
- konečné potlačení změn napájení (PSRR), šum *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [1] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[1, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=30), [[1, s. 31]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=31), [[1, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=32), [[1, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=33)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [20](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F20-mikroprikonove-obvody-a-reference.md).

## 26. Diskrétně pracující soustavy

> **Znění:** Diskrétně pracující soustavy: vyjmenujte a stručně vysvětlete charakteristické vlastnosti a rozdíl oproti spojitě pracujícím obvodům. Jaké jsou možnosti a co potřebuji diskrétního zpracování analogových signálů?

> **⚡ Rychlá odpověď**
>
> Signál je **diskrétní v čase, ale spojitý v amplitudě** (SC, SI obvody) [[22, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=4), [[25, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=10).
>
> - **Vlastnosti:** spínače řízené vícefázovými nepřekrývajícími se hodinami, paměť na kapacitách, vzorkovací teorém $f_c>2f_{max}$, popis diferencemi a $H(z)$, periodický přenos [[22, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=1), [[22, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=6), [[25, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=10).
> - **Rozdíl proti spojitým:** časové konstanty dané poměrem kapacit (nebo $W/L$) a hodinami → přesné (desetiny %) a laditelné [[25, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=6). Navíc hrozí aliasing [[22, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=1), průnik hodin, injekce náboje, šum $kT/C$ *[mimo podklady předmětu]*; nižší kmitočty [[22, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=2).
> - **Potřebuji:** antialiasingový filtr → vzorkovač s pamětí → spínače, paměť a hodiny → vyhlazovací filtr *[vlastní úvaha]*.
> - **Možnosti:** filtry, A/D a D/A, ΣΔ, třída D, spínané zdroje, nábojové pumpy [[22, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=2).


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #26 (3:27 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/JcdCkfVwL3I" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/JcdCkfVwL3I" title="IASA #26 – Diskrétně pracující soustavy" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Příklady:** obvody se spínanými kapacitory (SC) a proudy (SI), dříve N-cestné filtry a CCD [[22, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=1).

**Charakteristické vlastnosti:**

- periodicky řízené **spínače**, hodinový kmitočet $f_c\gg f_{sig}$, většinou dvě nebo více nepřekrývajících se fází; informace se mezi fázemi uchovává jako náboj nebo napětí na kapacitě [[22, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=1), [[22, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=6),
- platí **vzorkovací teorém**: $f_c>2f_{max}$, jinak aliasing [[22, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=1),
- popis **rovnicemi v diferencích** a transformací $z$ místo diferenciálních rovnic a $p$; pro každou dvojici fází jiný přenos, **periodický** v kmitočtu [[22, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=4), [[22, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=5), [[25, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=10).

| | Spojité obvody | Diskrétní analogové |
|---|---|---|
| čas | spojitý | $t = nT$ [[22, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=4) |
| popis | $H(p)$ | $H(z)$, $z = e^{pT}$ [[22, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=4), [[23, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_Transf_p-z.pdf&page=1) |
| časové konstanty | $RC$, $g_m/C$, rozptyl desítky % | poměry kapacit nebo $W/L$ a $f_c$, desetiny % [[25, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=6), [[25, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=10) |
| ladění | změna prvků | změna hodin [[25, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=5) |
| kmitočty | podle aktivních prvků | užitečný signál asi řád pod nejvyšší hodinovou frekvencí [[22, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=2), [[25, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=10) |
| navíc hrozí | – | aliasing, průnik hodin, injekce náboje, $kT/C$ [[22, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=1), *[mimo podklady předmětu]* |

**Co přejímají:** od spojitých formu signálu, omezenou dynamiku a vliv šumu; od číslicových zpracování v taktech, opakovatelnost a snadnou integraci [[22, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=2), [[25, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=10).

**Co je potřeba k diskrétnímu zpracování:**

![](magistr/B2M31IASA/img/disk_retez.svg)

**antialiasingový filtr** (spojitý, omezí pásmo pod $f_c/2$) → **vzorkovač s pamětí** → spínače, paměťové prvky a **vícefázové hodiny** → **vyhlazovací filtr** (odstraní schodovitý průběh *[vlastní úvaha]*, činitel $\frac{\sin\pi fT}{\pi fT}$ [[25, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=30)). Schéma podle [[22, s. 1–2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=1).

**Možnosti použití:** přesné laditelné filtry, převodníky A/D a D/A, modulátory ΣΔ, zesilovače třídy D, spínané zdroje a nábojové pumpy, čtení senzorů [[22, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=2).

**Zdroje k otázce**

- [22] MARTINEK, P. *Úvod k diskrétně pracujícím soustavám*: [[22, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=1), [[22, s. 1–2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=1), [[22, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=2), [[22, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=4), [[22, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=5), [[22, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=6)
- [23] *Transformace p–z*: [[23, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_Transf_p-z.pdf&page=1)
- [25] HOSPODKA, J. *Discrete-time analog circuits, principle, basic applications and methods of analysis*: [[25, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=5), [[25, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=6), [[25, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=10), [[25, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=30)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [23](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F23-sc-obvody.md), [24](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F24-si-bunky-a-realne-vlivy.md).

## 27. Spínané kapacitory: princip a ekvivalentní odpor

> **Znění:** Uveďte princip soustav se spínanými kapacitory (SC) a podmínky jejich správné činnosti. Načrtněte obvodovou realizaci SC rezistoru a odvození vzorce pro jeho ekvivalentní odpor. Jaké významné vlastnosti SC obvodů?

> **⚡ Rychlá odpověď**
>
> **Nakresli:** spínač φ₁ od $U_1$, kondenzátor $C$ na zem, spínač φ₂ k $U_2$; pod tím nepřekrývající se hodiny [[25, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=2).
>
> ![](magistr/B2M31IASA/img/sc_odpor.svg)
>
> **Odvození:** za periodu se přenese $\Delta Q = C(U_1-U_2)$, $\bar I = \Delta Q/T_c$, proto $R_{ekv} = \dfrac{T_c}{C} = \dfrac{1}{f_cC}$ [[25, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=2) (1 pF, 100 kHz → 10 MΩ [[25, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=7)). Schéma podle [[25, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=2).
>
> - **Podmínky:** nepřekrývající se hodiny, $f_c\gg f_{sig}$, úplné nabití (5–10 $R_{on}C$), malé svody [[25, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=2), [[25, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=9), *[vlastní úvaha]*.
> - **Vlastnosti:** $\tau = \frac{C_2}{C_1}\cdot\frac{1}{f_c}$ závisí jen na poměru kapacit (0,2 %) a hodinách → přesné, laditelné, bez odporů v CMOS [[25, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=5), [[25, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=6). Nevýhody: aliasing [[22, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=1), průnik hodin, injekce náboje, $kT/C$ *[mimo podklady předmětu]*.


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #27 (3:37 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/IS_g70VgYXU" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/IS_g70VgYXU" title="IASA #27 – Spínané kapacitory: princip a ekvivalentní odpor" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Princip:** kondenzátor přepínaný mezi dvěma uzly přenáší za každou periodu stejnou dávku náboje. Střední proud je pak úměrný napětí jako u odporu. Místo velkého odporu stačí malá kapacita a spínače MOS [[34, s. 1]](https://moodle.fel.cvut.cz/pluginfile.php/584375/mod_folder/content/0/SC-prehled.pdf#page=1), [[34, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584375/mod_folder/content/0/SC-prehled.pdf#page=2).

**Odvození:**

1. φ₁: $C$ se nabije na $U_1$, náboj $Q_1 = CU_1$ [[34, s. 1]](https://moodle.fel.cvut.cz/pluginfile.php/584375/mod_folder/content/0/SC-prehled.pdf#page=1).
2. φ₂: $C$ se připojí k $U_2$, zůstane $Q_2 = CU_2$ [[34, s. 1]](https://moodle.fel.cvut.cz/pluginfile.php/584375/mod_folder/content/0/SC-prehled.pdf#page=1).
3. Za periodu $T_c$ se přenese $\Delta Q = C(U_1-U_2)$, střední proud $\bar I = \Delta Q/T_c$. ([[25, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=2))

$$
\boxed{R_{ekv} = \frac{U_1-U_2}{\bar I} = \frac{T_c}{C} = \frac{1}{f_cC}}
$$

**Příklad:** $C$ = 1 pF, $f_c$ = 100 kHz → 10 MΩ [[25, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=7). Zabere asi stokrát menší plochu než skutečný odpor [[34, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584375/mod_folder/content/0/SC-prehled.pdf#page=2).

**Podmínky správné činnosti:**

- hodiny se **nesmějí překrývat** (nikdy nesepnou oba spínače) [[25, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=2), [[34, s. 4]](https://moodle.fel.cvut.cz/pluginfile.php/584375/mod_folder/content/0/SC-prehled.pdf#page=4),
- $f_c\gg f_{sig}$ (náhrada odporem platí jen přibližně, pro pomalé signály) [[25, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=9), [[34, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584375/mod_folder/content/0/SC-prehled.pdf#page=2),
- úplné nabití: doba sepnutí aspoň 5–10 $R_{on}C$ *[vlastní úvaha]*,
- $U_1$, $U_2$ se během periody skoro nemění [[34, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584375/mod_folder/content/0/SC-prehled.pdf#page=2), zdroje mají malou impedanci, zanedbatelné svody (omezují nejnižší $f_c$) a dostatečné $R_{off}$ *[vlastní úvaha]*.

**Významné vlastnosti SC obvodů:**

- časová konstanta $\tau = R_{ekv}C_2 = \dfrac{C_2}{C_1}\cdot\dfrac{1}{f_c}$ závisí na **poměru kapacit** (přesnost asi 0,2 %) a na hodinách [[25, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=5), [[25, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=6),
- **ladění změnou $f_c$**, celé v CMOS, malá plocha, malý příkon, žádné přesné odpory [[25, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=5), [[25, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=8),
- nevýhody: aliasing (nutné vstupní a výstupní filtry), průnik hodin a injekce náboje, šum $kT/C$, vliv parazitních kapacit, nároky na ustálení OZ, omezený kmitočet [[22, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=1), *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [22] MARTINEK, P. *Úvod k diskrétně pracujícím soustavám*: [[22, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=1)
- [25] HOSPODKA, J. *Discrete-time analog circuits, principle, basic applications and methods of analysis*: [[25, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=2), [[25, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=5), [[25, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=6), [[25, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=7), [[25, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=8), [[25, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=9)
- [34] *SC-přehled: soustavy se spínanými kondenzátory*: [[34, s. 1]](https://moodle.fel.cvut.cz/pluginfile.php/584375/mod_folder/content/0/SC-prehled.pdf#page=1), [[34, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584375/mod_folder/content/0/SC-prehled.pdf#page=2), [[34, s. 4]](https://moodle.fel.cvut.cz/pluginfile.php/584375/mod_folder/content/0/SC-prehled.pdf#page=4)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [23](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F23-sc-obvody.md).

## 28. SC integrátor a jeho přenosové funkce

> **Znění:** Funkční bloky SC obvodů. Nakreslete schéma základního integrátoru SC a vysvětlete, proč může mít tento blok více přenosových funkcí.

> **⚡ Rychlá odpověď**
>
> **Nakresli:** $U_{in}$ – spínač φ₁ – uzel s $C_1$ na zem – spínač φ₂ – vstup − OZ; $C_2$ ve zpětné vazbě, vstup + na zemi [[25, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=32).
>
> ![](magistr/B2M31IASA/img/sc_int_citlivy.svg)
>
> *Podle: [[25, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=32); [[24, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=5)*
>
> **Proč více přenosů:** perioda má dvě fáze a vstup i výstup lze vzorkovat v kterékoli z nich → čtyři přenosy $K^{ee}$, $K^{eo}$, $K^{oe}$, $K^{oo}$ (e = φ₁, o = φ₂) ([[24, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=5); [[25, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=32)):
>
> $$
> K^{ee} = -\frac{C_1}{C_2}\frac{z^{-1}}{1-z^{-1}},\qquad K^{eo} = -\frac{C_1}{C_2}\frac{z^{-1/2}}{1-z^{-1}},\qquad K^{oe} = K^{oo} = 0
> $$
>
> Liší se jen zpožděním. Další přenosy (neinvertující, bez zpoždění) dá jiné zapojení spínačů [[24, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=7), [[24, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=8).


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #28 (3:08 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/00UYVSiIrhE" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/00UYVSiIrhE" title="IASA #28 – SC integrátor a jeho přenosové funkce" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Funkce:** φ₁: $C_1$ se nabije na $U_{in}$. φ₂: náboj přejde do virtuální země, tedy do $C_2$: $C_2\left(U_o[n]-U_o[n-1]\right) = -C_1U_{in}[n-1]$ *[vlastní výpočet podle* [[25, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=32)*]*. Zapojení je citlivé na parazitní kapacitu uzlu s $C_1$, ta se k $C_1$ přičítá *[mimo podklady předmětu]*.

**Proč více přenosových funkcí:** perioda má dvě fáze a každou lze brát jako samostatný vzorkovaný signál: **sudé** (S, *even* e, zde φ₁) a **liché** vzorky (L, *odd* o, zde φ₂). Vstup i výstup lze sledovat v kterékoli fázi, a tak existují **čtyři přenosy** $K^{ee}$, $K^{eo}$, $K^{oe}$, $K^{oo}$ [[34, s. 7]](https://moodle.fel.cvut.cz/pluginfile.php/584375/mod_folder/content/0/SC-prehled.pdf#page=7), [[25, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=15).

![Časový průběh výstupu](magistr/B2M31IASA/img/sc_prubeh.svg)

*Vlastní průběh podle: [[24, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=9)*

### Přenosové funkce

| Vstup → výstup | Přenos | Proč |
|---|---|---|
| φ₁ → φ₁ | $K^{ee} = -\dfrac{C_1}{C_2}\cdot\dfrac{z^{-1}}{1-z^{-1}}$ | výstup se drží do dalšího φ₁: celý takt zpoždění [[24, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=5) |
| φ₁ → φ₂ | $K^{eo} = -\dfrac{C_1}{C_2}\cdot\dfrac{z^{-1/2}}{1-z^{-1}}$ | výstup se změní už v následující φ₂: půl taktu [[24, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=5) |
| φ₂ → φ₁ i φ₂ | $K^{oe} = K^{oo} = 0$ | vstupní spínač je ve φ₂ rozpojený, vstup se neuplatní *[vlastní úvaha]* |

Je-li na vstupu vzorkovač s pamětí (hodnota se nemění celou periodu), přenosy se podle toho sečtou [[34, s. 8]](https://moodle.fel.cvut.cz/pluginfile.php/584375/mod_folder/content/0/SC-prehled.pdf#page=8). Pro $z\approx1+pT_c$ se všechny blíží ideálnímu $-\dfrac{f_cC_1}{pC_2}$, liší se jen zpožděním (fází). To rozhoduje ve smyčkách filtrů *[vlastní úvaha]*. U $K^{eo}$ chybí ve zdroji [[25, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=32) znaménko minus, zdroj [[24, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=5) ho má správně.

**Další přenosy** dá jiné zapojení spínačů se stejnými dvěma kondenzátory [[24, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=7), [[24, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=8):

| Integrátory necitlivé na parazitní kapacity | Přenosy |
|---|---|
| Zapojení: ![Neinvertující zpožďující a invertující nezpožďující SC integrátor](magistr/B2M31IASA/img/sc_int_necitlivy.svg) | **Neinvertující se zpožděním:** $+\dfrac{C_1}{C_2}\dfrac{z^{-1}}{1-z^{-1}}$ (dopředná diference, FD; čtený o půl taktu dřív LDI). **Invertující bez zpoždění:** $-\dfrac{C_1}{C_2}\dfrac{1}{1-z^{-1}}$ (zpětná diference, BD). *(podle: [[24, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=7) (neinvertující); [[24, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=8) (invertující))* |

**Zdroje k otázce**

- [24] HOSPODKA, J. *Discrete-time analog circuits, frequency characteristics, functional blocks synthesis*: [[24, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=5), [[24, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=7), [[24, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=8), [[24, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=9)
- [25] HOSPODKA, J. *Discrete-time analog circuits, principle, basic applications and methods of analysis*: [[25, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=15), [[25, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=32)
- [34] *SC-přehled: soustavy se spínanými kondenzátory*: [[34, s. 7]](https://moodle.fel.cvut.cz/pluginfile.php/584375/mod_folder/content/0/SC-prehled.pdf#page=7), [[34, s. 8]](https://moodle.fel.cvut.cz/pluginfile.php/584375/mod_folder/content/0/SC-prehled.pdf#page=8)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [23](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F23-sc-obvody.md).

## 29. Základní SI buňka
> **Znění:** Obvody se spínanými proudy (SI). Nakreslete schéma a časový diagram základní SI buňky a vysvětlete princip její funkce. Stručně vysvětlete motivaci a technologické pozadí vzniku obvodů se spínanými proudy.

> **⚡ Rychlá odpověď**
>
> **Nakresli:** M1 s $C_{gs}$, zdroj $J$ do drainu, spínač φ₁ na vstupu a mezi drainem a hradlem, spínač φ₂ na výstupu. **Časový diagram:** φ₁ a φ₂ protifázové, $u_{GS}$ se ustálí ve φ₁ a ve φ₂ drží, $i_o$ teče ve φ₂ [[25, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=33), [[25, s. 39]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=39).
>
> ![](magistr/B2M31IASA/img/si_bunka_cas.svg)
>
> *Podle: [[25, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=33); průběhy [[25, s. 39]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=39)*
>
> - **φ₁ (zápis):** M1 je dioda, vede $J+i_{in}$, na $C_{gs}$ se uloží $u_{GS}$ [[25, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=33).
> - **φ₂ (čtení):** hradlo odpojené, M1 dál vede $J+i_{in}$, takže $i_o = -i_{in}$, $H(z) = -z^{-1/2}$ [[25, s. 34]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=34).
>
> **Motivace:** SC potřebují lineární kondenzátory a OZ, které běžná digitální CMOS nemá. SI stačí tranzistory, malé napájení a plocha. Cena: menší přesnost a větší šum *[mimo podklady předmětu]*.


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #29 (3:40 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/MX03U-cPp5Q" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/MX03U-cPp5Q" title="IASA #29 – Základní SI buňka" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Princip:** proud se zapamatuje jako napětí na kapacitě $C_{gs}$ hradla. Nevadí, že kapacita je nelineární, protože tentýž tranzistor napětí zpět převede na proud [[26, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=3), *[vlastní úvaha]*.

1. **φ₁ (zápis, tranzistor jako dioda):** vstup připojen, hradlo spojené s drainem. M1 vede $J+i_{in}$ a na $C_{gs}$ se ustálí odpovídající $u_{GS}$ [[25, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=33).
2. **φ₂ (čtení, tranzistor jako zdroj):** hradlo odpojeno, náboj zůstane. M1 dál vede $J+i_{in}$, zdroj dodává jen $J$, rozdíl teče výstupem ([[25, s. 34]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=34)):

$$
i_o[n] = -i_{in}\left[n-\tfrac12\right],\qquad \boxed{H(z) = -z^{-1/2}}
$$

($i_{in}$ i $i_o$ kladné směrem do buňky.) Klidový proud $J$ dovoluje obě polarity signálu, platí $|i_{in}|<J$ *[vlastní úvaha]*. Dvě buňky za sebou dají zpoždění $z^{-1}$, se zpětnou vazbou vznikne integrátor [[25, s. 40]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=40), [[25, s. 41]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=41).

Vstupní vodivost je $g_m$, výstupní $g_{ds}$ [[26, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=3). **Výhoda proti vzorkovanému zrcadlu** (1. generace): zapisuje i čte tentýž tranzistor, nesouběh se neuplatní *[vlastní úvaha]*.

**Motivace a technologické pozadí:** SC obvody potřebují kvalitní lineární kondenzátory (druhá vrstva polykřemíku) a OZ, které v **běžné digitální CMOS** nejsou nebo se při klesajícím napájení špatně realizují *[mimo podklady předmětu]*. SI nepotřebuje přesné poměry kapacit ani kondenzátorová pole, proto se snáz zmenšuje s technologií [[26, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=26). SI (od 90. let [[22, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=1)) potřebují jen tranzistory:

- **Výhody:** digitální technologie, malé napájení (malý rozkmit napětí), malá plocha, rychlost, snadné sčítání proudů, žádný OZ *[mimo podklady předmětu]*,
- **Nevýhody:** nižší přesnost (injekce náboje, konečné vodivosti), větší šum, větší klidový proud [[26, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=4), *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [22] MARTINEK, P. *Úvod k diskrétně pracujícím soustavám*: [[22, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=1)
- [25] HOSPODKA, J. *Discrete-time analog circuits, principle, basic applications and methods of analysis*: [[25, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=33), [[25, s. 34]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=34), [[25, s. 39]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=39), [[25, s. 40]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=40), [[25, s. 41]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=41)
- [26] ŠUBRT, O. *Technika spínaných proudů (Switched-Current, SI)*: [[26, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=3), [[26, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=4), [[26, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=26)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [24](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F24-si-bunky-a-realne-vlivy.md).

## 30. Chyby SI obvodů a jejich kompenzace

> **Znění:** Reálné vlastnosti SI obvodů – vyjmenujte a stručně vysvětlete hlavní zdroje chyb. Demonstrujte na zapojení základní paměťové buňky. Jakými principiálními způsoby lze tyto chyby kompenzovat?

> **⚡ Rychlá odpověď**
>
> | Buňka: M1, $C_{gs}$, spínače φ₁, φ₂ | Zdroje chyb |
> |---|---|
> | <span style="display:inline-block;width:min(400px,40vw)">Zapojení:</span> ![Základní paměťová buňka SI a její časový diagram](magistr/B2M31IASA/img/si_bunka_cas.svg) | **1.** konečný poměr vodivostí $\varepsilon\approx-g_{out}/g_{in}$ [[26, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=4); **2.** neúplné ustálení $\varepsilon = e^{-t/\tau}$, $\tau = C_{gs}/g_m$ [[26, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=4); **3.** injekce náboje a průnik hodin při vypnutí spínače: $\Delta u_{GS} = q/C_{gs}$, chyba $g_m\Delta u_{GS}$ [[26, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=4), [[26, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=6); **4.** časování hodin [[26, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=4), šum a svod *[mimo podklady předmětu]*. *(podle: [[25, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=33); průběhy [[25, s. 39]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=39))* |
>
> **Kompenzace:** kaskody a zesilovač GGA ve smyčce (vodivosti); dummy spínač a větší kapacita (injekce); chybová zpětná vazba; vícenásobné vzorkování S²I, S³I; diferenční zapojení; nepřekrývající se hodiny [[26, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=5), [[26, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=6), [[26, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=7).


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #30 (3:14 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/13uHlrD1ELs" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/13uHlrD1ELs" title="IASA #30 – Chyby SI obvodů a jejich kompenzace" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

| Chyba | Kde v buňce | Vztah nebo projev |
|---|---|---|
| **konečný poměr vodivostí** | vstup má jen $g_m$ (ne ∞), výstup $g_{ds}$, $C_{dg}$ a vodivost zdroje $J$ (ne 0) | $\varepsilon\approx-\dfrac{g_{out}}{g_{in}}$, změna napětí drainu mezi fázemi mění proud [[26, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=3), [[26, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=4) |
| **neúplné ustálení** | nabíjení $C_{gs}$ přes $1/g_m$ | $\varepsilon = e^{-t/\tau}$, $\tau = C_{gs}/g_m$; pro 0,1 % je třeba 6,9 τ [[26, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=4), *[vlastní výpočet]* |
| **injekce náboje a průnik hodin** | vypnutí hradlového spínače vnutí náboj do $C_{gs}$ | $\Delta u_{GS} = q/C_{gs}$, chyba $g_m\Delta u_{GS}$ závislá na signálu [[26, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=4), [[26, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=6) |
| **časování** | překryv nebo mezera mezi φ₁ a φ₂ | proudové špičky [[26, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=4); hradlový spínač vypnout první *[mimo podklady předmětu]* |
| **šum a svod** | tepelný šum M1 a $J$ se navzorkuje na $C_{gs}$; svod spínače | omezená dynamika a doba paměti *[mimo podklady předmětu]* |

| Injekce náboje při vypnutí spínače | Principiální způsoby kompenzace |
|---|---|
| Zapojení: ![Náboj kanálu se při vypnutí spínače rozdělí na obě strany a část zůstane na C](magistr/B2M31IASA/img/injekce_naboje.svg) | **1. Vodivosti:** kaskoda a regulovaná kaskoda (zmenší $g_{out}$), zesilovač se společným hradlem **GGA** ve smyčce (zmenší $r_{in}$, drží stálé napětí drainu) [[26, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=5). **2. Spínač:** malý, poloviční **dummy** spínač s opačnými hodinami, větší paměťová kapacita, spínání při stálém napětí (chyba je pak konstantní) [[26, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=6), [[26, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=7). **3. Chybová zpětná vazba** (error feedback): chyba se změří a odečte; přesné, ale pomalé (asi 50 µs) [[26, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=6), [[26, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=9), [[26, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=15). *(vlastní schéma; jev popisuje: [[26, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=6))* |

**4. Vícenásobné vzorkování** S²I, S³I: jemná paměť uloží chybu hrubé [[26, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=7). **5. Diferenční zapojení:** souhlasné chyby se odečtou *[mimo podklady předmětu]*. **6. Časování:** správné překryvy fází hodin [[26, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=4). **Kompromis:** větší $C_{gs}$ zmenší injekci i šum, ale zpomalí ustálení *[vlastní úvaha]*. Pokročilé buňky: chyba asi 50–200 ppm [[26, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=15).

**Zdroje k otázce**

- [25] HOSPODKA, J. *Discrete-time analog circuits, principle, basic applications and methods of analysis*: [[25, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=33), [[25, s. 39]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=39)
- [26] ŠUBRT, O. *Technika spínaných proudů (Switched-Current, SI)*: [[26, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=3), [[26, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=4), [[26, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=5), [[26, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=6), [[26, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=7), [[26, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=9), [[26, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=15)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [24](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F24-si-bunky-a-realne-vlivy.md).

## 31. Buňka S³I

> **Znění:** Pokročilá obvodová řešení paměťových buněk SI s kompenzací chyb – načrtněte zjednodušené zapojení S3I buňky a vysvětlete princip její činnosti. Které neideální vlastnosti jsou zde kompenzovány?

> **⚡ Rychlá odpověď**
>
> **Nakresli:** mezi $U_{DD}$ a zemí v sérii P (jemná paměť) a N (hrubá paměť), každý s kapacitou u hradla; společný uzel A se vstupem (φ₁) a výstupem (φ₂); zesilovač GGA z uzlu A na hradlo N ($\varphi_{1a}$) [[26, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=12).
>
> ![](magistr/B2M31IASA/img/s3i.svg)
>
> 1. **$\varphi_{1a}$:** N uloží $i_{in}$, P je zdroj klidového proudu [[26, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=13). Schéma podle [[26, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=12).
> 2. **$\varphi_{1b}$:** N po vypnutí drží $i_{in}+i_{err}$, P (dioda) uloží rozdíl $i_{err}$ [[26, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=13).
> 3. **φ₂:** $i_{out} = (i_{in}+i_{err})-i_{err} = i_{in}$ [[26, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=13).
>
> **Kompenzuje:** injekci náboje, konečný vstupní odpor (GGA drží uzel A na stálém napětí, tím i vliv $g_{ds}$ a $C_{dg}$), zčásti neúplné ustálení; verze s kaskodami i výstupní odpor [[26, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=12), [[26, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=14), *[vlastní úvaha]*.


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #31 (3:53 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/441wYnry5as" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/441wYnry5as" title="IASA #31 – Buňka S³I" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Prvky:** N = **hrubá paměť** (coarse, NMOS), P = **jemná paměť** (fine, PMOS), dvě paměťové kapacity C, zesilovač **GGA** (zesilovač se společným hradlem) mezi uzlem A a hradlem N. Zápisová fáze φ₁ se dělí na $\varphi_{1a}$ a $\varphi_{1b}$ [[26, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=12), [[26, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=13).

1. **$\varphi_{1a}$ (hrubý zápis):** vstup je připojen. GGA přes hradlo N udržuje uzel A na stálém napětí $U_{ref}$. P má tedy stálé $u_{GS}$ a pracuje jako **předepínací zdroj proudu**. N převezme celý vstupní proud: $i_N = I_P+i_{in}$ [[26, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=13).
2. **Přechod $\varphi_{1a}\to\varphi_{1b}$:** spínač hradla N se rozpojí a injekcí náboje vznikne chyba, N dál vede $i_{in}+i_{err}$ (nad klidovým proudem) [[26, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=13).
3. **$\varphi_{1b}$ (jemný zápis):** vstup je stále připojen, P je zapojen jako dioda. Musí dodat rozdíl $(i_{in}+i_{err})-i_{in} = i_{err}$ a na své kapacitě si ho **zapamatuje** [[26, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=13).
4. **φ₂ (výstup):** vstup se odpojí, oba tranzistory dodávají zapamatované proudy do výstupu ([[26, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=13)):

$$
\boxed{i_{out} = (i_{in}+i_{err})-i_{err} = i_{in}}
$$

Při rozpojení P vznikne také injekce, ale jemná paměť pracuje jen s malým, skoro stálým proudem $i_{err}$. Zbylá chyba je proto malá a téměř nezávislá na signálu (chyba druhého řádu) [[26, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=13), *[vlastní úvaha]*.

**Co se kompenzuje:** **injekce náboje** hrubé paměti (odečtením); **konečný vstupní odpor** (smyčka s GGA zmenší $r_{in}$ asi $A_{GGA}$krát a drží stálé napětí uzlu A, zmenší tedy i chybu od $g_{ds}$ a $C_{dg}$); zčásti neúplné ustálení hrubé fáze (zbytek se zapíše do jemné); ve verzi **S³I-GGA-casc** i konečný **výstupní odpor** (kaskody) [[26, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=12), [[26, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=13), [[26, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=14), *[vlastní úvaha]*.

**Cena:** složitější hodiny, dva tranzistory a zesilovač, kratší čas na každý krok *[vlastní úvaha]*. **Dosaženo:** 0,5 µs na cyklus, rozsah 1–600 µA, chyba 120 ppm (simulace); měřením 50 ppm při 1,25 kHz a 200 ppm při 40 kHz [[26, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=15).

**Zdroje k otázce**

- [26] ŠUBRT, O. *Technika spínaných proudů (Switched-Current, SI)*: [[26, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=12), [[26, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=13), [[26, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=14), [[26, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=15)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [24](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F24-si-bunky-a-realne-vlivy.md).

## 32. Nábojové pumpy
> **Znění:** Nábojové pumpy. Uveďte základní princip činnosti. Vyberte si jedno obvodové řešení jednoduché pumpy (diskrétní či integrované), schematicky jej načrtněte a zhodnoťte možnosti využití.

> **⚡ Rychlá odpověď**
>
> **Princip:** kondenzátor se v jedné fázi nabije ze zdroje, ve druhé se jeho spodní elektroda zvedne o rozkmit hodin a horní předá náboj na vyšší napětí. Stačí kondenzátory a spínače, bez cívky [[28, s. 1]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=1).
>
> **Nakresli zdvojovač:** φ₁ nabije $C_1$ mezi $U_{in}$ a zemí, φ₂ připojí spodek $C_1$ na $U_{in}$ a vršek na $C_L$ [[28, s. 1]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=1):
>
> ![](magistr/B2M31IASA/img/np_zdvojovac.svg)
>
> *Podle [[28, s. 1]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=1); člen se zátěží je vlastní výpočet*
>
> $$
> U_o = 2U_{in}-\frac{I_o}{fC_1},\qquad R_o = \frac{1}{fC_1}
> $$
>
> **Zhodnocení:** + malé, integrovatelné, málo ruší; − jen malé proudy, zvlnění, napětí klesá se zátěží *[vlastní úvaha]*.
> 
> **Použití:** programování EPROM [[28, s. 6]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=6) a flash, buzení spínačů při nízkém $U_{DD}$ [[28, s. 6]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=6), záporné předpětí *[mimo podklady předmětu]*.


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #32 (3:27 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/Pfcf2u10amY" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/Pfcf2u10amY" title="IASA #32 – Nábojové pumpy" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Princip:** měnič napětí jen z kondenzátorů a spínačů (bez cívky). V první fázi se kondenzátor nabije ze zdroje. Ve druhé se jeho spodní elektroda zvedne o rozkmit hodin; protože se napětí na kondenzátoru nemůže změnit skokem, horní elektroda vystoupí nad napájení a předá náboj dál. Spínače (diody, MOS) dovolí tok náboje jen jedním směrem [[28, s. 1]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=1).

**Vybrané zapojení: zdvojovač napětí**

1. φ₁: $C_1$ se nabije na $U_{in}$.
2. φ₂: spodní elektroda se připojí na $U_{in}$, horní má $2U_{in}$ a nabíjí $C_L$ [[28, s. 1]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=1).

Naprázdno $U_o = 2U_{in}$. Při zátěži $C_1$ předá za periodu $\Delta Q = C_1(2U_{in}-U_o) = I_o/f$ *[vlastní výpočet podle* [[28, s. 1]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=1)*]*:

$$
\boxed{U_o = 2U_{in}-\frac{I_o}{fC_1}},\qquad R_o = \frac{1}{fC_1},\qquad \Delta U_{zvl}\approx\frac{I_o}{fC_L}
$$

**Příklad:** 3,3 V, 1 µF, 100 kHz, 1 mA → $R_o$ = 10 Ω, $U_o$ = 6,59 V *[vlastní výpočet]*.

Více stupňů = Dicksonova pumpa ([otázka 33](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F27b-otazky-2-cast-zkousky.md)); obrácením zapojení vznikne záporné napětí [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2), *[mimo podklady předmětu]*.

**Zhodnocení:**

- **+** bez cívky, malé rozměry, integrovatelné, malé rušení, jednoduché řízení *[vlastní úvaha]*,
- **−** jen malé proudy (velký $R_o$), napětí klesá se zátěží, zvlnění, účinnost klesá, když požadované napětí není blízko celočíselnému násobku *[vlastní úvaha]*,
- integrovaná: malé kapacity (pF), vysoké $f$, parazitní kapacity; diskrétní: µF, desítky až stovky mA *[mimo podklady předmětu]*.

**Použití:** programování pamětí EPROM a flash (10–15 V, Fowlerovo–Nordheimovo tunelování) [[28, s. 6]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=6), napájení analogových bloků a buzení hradel spínačů při nízkém $U_{DD}$ [[28, s. 6]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=6), záporné předpětí, budiče rozhraní *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [28] PYLARINOS, L. *Charge Pumps: An Overview*: [[28, s. 1]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=1), [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2), [[28, s. 6]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=6)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [21](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F21-nabojove-pumpy.md).

## 33. Dicksonova nábojová pumpa

> **Znění:** Dicksonova nábojová pumpa. Nakreslete zjednodušené schéma její mikroelektronické realizace s diodami a s tranzistory jakožto spínacími elementy.

> **⚡ Rychlá odpověď**
>
> **Nakresli:** řetězec diod $D_1$–$D_{N+1}$ od $U_{in}$ k $U_o$, z každého vnitřního uzlu kondenzátor $C$ střídavě na φ₁ a φ₂ (protifáze), na výstupu $C_{out}$. **S tranzistory:** místo diod NMOS s hradlem spojeným s drainem [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2), [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3).
>
> ![S diodami](magistr/B2M31IASA/img/np_dickson.svg)
>
> *Podle [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2)*
>
> ![S tranzistory](magistr/B2M31IASA/img/np_dickson_mos.svg)
>
> *Podle [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3)*
>
> $$
> U_o = U_{in}-U_D+N(\Delta U-U_D),\qquad \Delta U = U_\phi\frac{C}{C+C_s}-\frac{I_o}{f(C+C_s)}
> $$
>
> *Podle [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2), [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3)*
>
> S tranzistory je místo $U_D$ prahové $U_{Tn}$ [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3), které s napětím roste (substrátový jev), proto přírůstek dalších stupňů klesá *[mimo podklady předmětu]*. Podmínka funkce: $\Delta U-U_{Tn}>0$ [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3), [[28, s. 4]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=4).


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #33 (3:27 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/Z2DwewvraPA" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/Z2DwewvraPA" title="IASA #33 – Dicksonova nábojová pumpa" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Činnost:** φ₁ a φ₂ jsou protifázové. Při φ₁ = 1 se uzly s lichým číslem zvednou o $\Delta U$ a předají náboj doprava; při φ₂ = 1 sudé uzly. Zpětnému toku brání dioda [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2). Kondenzátory jsou zapojené **paralelně k hodinám** (každý přímo na sběrnici), proto na rozdíl od Cockcroftova–Waltonova násobiče nevadí parazitní kapacity a počet stupňů může být velký [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2).

### Výstupní napětí a porovnání diod s tranzistory

Přírůstek napětí v uzlu (parazitní kapacita $C_s$, odběr $I_o$) a výstupní napětí [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2), [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3):

$$
\Delta U = U_\phi\frac{C}{C+C_s}-\frac{I_o}{f(C+C_s)},\qquad \boxed{U_o = U_{in}-U_D+N(\Delta U-U_D)}
$$

Pro tranzistory se místo $U_D$ píše **$U_{Tn}$**. Výstupní odpor $R_o = \dfrac{N}{f(C+C_s)}$, zvlnění $\dfrac{I_o}{fC_{out}}$ [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3).

**Příklad:** $N$ = 4, $U_{in} = U_\phi$ = 3,3 V, $U_D$ = 0,7 V, $C$ = 10 nF, 1 MHz: naprázdno 13,0 V, při 1 mA 12,6 V *[vlastní výpočet podle* [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2)*]*.

**Podmínka funkce:** přírůstek na stupeň $G_V = \Delta U-U_{Tn}>0$ [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3), [[28, s. 4]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=4).

**Porovnání:** dioda má stálý úbytek $U_D\approx0{,}7$ V, ale v CMOS chybí plovoucí diody (parazitní cesta do substrátu), proto se používá diskrétně a ve vysokonapěťových procesech *[mimo podklady předmětu]*. NMOS v diodovém zapojení je běžná CMOS (integrované pumpy) [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3), jeho úbytek $U_{Tn}$ však **roste** s napětím (substrátový jev) *[mimo podklady předmětu]*.

Přírůstek dalších stupňů proto klesá a při nízkém napájení pumpa přestane fungovat [[28, s. 4]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=4). **Náprava:** pumpa s přídavnými spínači CTS (řízenými vyšším napětím dalšího stupně), $G_V = \Delta U$ bez ztráty prahu [[28, s. 4]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=4), nebo čtyřfázová pumpa [[27, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=2), [[27, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6).

**Zdroje k otázce**

- [27] ŠUBRT, O. *Charge pump designer (a short presentation of the tool & how to use it)*: [[27, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=2), [[27, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6)
- [28] PYLARINOS, L. *Charge Pumps: An Overview*: [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2), [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3), [[28, s. 4]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=4)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [21](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F21-nabojove-pumpy.md).

## 34. Dvoufázová a čtyřfázová pumpa

> **Znění:** Dvoufázová versus čtyřfázová nábojová pumpa. Charakterizujte a porovnejte jejich vlastnosti a dosahované parametry.

> **⚡ Rychlá odpověď**
>
> - **Dvoufázová (Dickson):** dioda nebo MOS jako dioda, dvoje protifázové hodiny. Jednoduchá, ale na každém stupni ztratí $U_D$ ($U_{Tn}$): naprázdno $(N+1)(U_{DD}-U_D)$ [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2). Nevhodná pro nízké napájení [[28, s. 4]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=4).
> - **Čtyřfázová:** hlavní NMOS $M_{big}$ plně otevře pomocný obvod $M_{small}$, $C_{small}$ (bootstrap) → bez ztráty prahu [[27, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=4), [[27, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6), naprázdno ≈ $(N+1)U_{DD}$ *[vlastní výpočet podle* [[27, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6)*]*. Větší účinnost, méně stupňů, vhodná pro nízké napájení. Cena: 4 hodiny s přesným pořadím hran [[27, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=5), [[27, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6), větší složitost *[vlastní úvaha]*.
> - **Příklad** 3,3 V, $N$ = 4: 13,0 V proti 16,5 V *[vlastní výpočet]*.


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #34 (3:26 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/tsZLBULJlrc" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/tsZLBULJlrc" title="IASA #34 – Dvoufázová a čtyřfázová pumpa" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Dvoufázová:** Dicksonova pumpa, dvoje protifázové hodiny, přenosový prvek je dioda (nebo tranzistor v diodovém zapojení). **Čtyřfázová:** přenosový prvek je **tranzistor NMOS plně otevřený** pomocným obvodem (bootstrap) [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2), [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3), [[27, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=4), [[27, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6).

![](magistr/B2M31IASA/img/np_4faze.svg)

$M_{big}$ a $C_{big}$ jsou hlavní spínač a kondenzátor (hodiny $\Phi_{big}$), $M_{small}$ a $C_{small}$ pomocný spínač a kondenzátor hradla (hodiny $\Phi_{small}$). Diody chrání proti zpětnému toku na vstupu a zajistí počáteční nabití [[27, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=4). Schéma podle [[27, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=3); fáze [[27, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=5); [[27, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6).

**Fáze 1, přednabití** ($\Phi^{lichá}$ = 0, $\Phi^{sudá}$ = 1): uzel B je vysoko, otevře $M_{small}$. Ten vyrovná napětí hradla a uzlu A (≈ $U_{DD}$), $M_{big}$ je zavřený [[27, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=5).

**Fáze 2, předání náboje:** $\Phi_{big}^{lichá}$ zvedne uzel A k $2U_{DD}$, $\Phi_{big}^{sudá}$ klesne, $M_{small}$ se zavře [[27, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6). Pak impuls $\Phi_{small}^{lichá}$ zvedne hradlo $M_{big}$ ještě **nad** uzel A. $M_{big}$ se plně otevře a náboj přejde **bez ztráty $U_{Tn}$** [[27, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6). Impulsy $\Phi_{small}$ leží uvnitř $\Phi_{big}$, takže se spínač zavře dřív, než se hlavní hodiny překlopí, a náboj neteče zpět [[27, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=5), [[27, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6), *[vlastní úvaha]*.

| | Dvoufázová | Čtyřfázová |
|---|---|---|
| přenosový prvek | dioda, MOS v diodovém zapojení | NMOS s bootstrapem [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2), [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3), [[27, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=4) |
| ztráta na stupeň | $U_D$ nebo $U_{Tn}$ | jen malý $\Delta U_{drop}$ (odpor spínače) [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3), [[27, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6) |
| výstup naprázdno ($C_s$ = 0) | $(N+1)(U_{DD}-U_D)$ | ≈ $(N+1)U_{DD}$ *[vlastní výpočet podle* [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2)*]*, *[vlastní výpočet podle* [[27, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6)*]* |
| příklad 3,3 V, $N$ = 4 | 13,0 V | 16,5 V *[vlastní výpočet]* |
| nízké napájení, účinnost | nevhodná ($\Delta U$ se blíží $U_{Tn}$), nižší, víc stupňů | vhodná, vyšší, méně stupňů [[28, s. 4]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=4), *[vlastní úvaha]* |
| hodiny | 2 protifázové, jednoduché | 4 s přesným pořadím hran [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2), [[27, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=5), [[27, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6) |
| složitost, plocha | malá | na stupeň navíc $M_{small}$, $C_{small}$ a budiče *[vlastní úvaha]* |

**Návrhové kompromisy u obou:** kmitočet hodin × ztráty v parazitních kapacitách, výstupní napětí × proud, doba náběhu × plocha kondenzátorů [[27, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=7).

**Zdroje k otázce**

- [27] ŠUBRT, O. *Charge pump designer (a short presentation of the tool & how to use it)*: [[27, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=3), [[27, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=4), [[27, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=5), [[27, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6), [[27, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=7)
- [28] PYLARINOS, L. *Charge Pumps: An Overview*: [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2), [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3), [[28, s. 4]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=4)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [21](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F21-nabojove-pumpy.md).

## 35. Nepřevzorkující převodníky

> **Znění:** Nepřevzorkující převodníky D/A a A/D. Jaké znáte typy a blokové struktury? Vyberte si jeden nepřevzorkující D/A nebo A/D převodník a diskutujte možnosti jeho obvodového řešení a implementace.

> **⚡ Rychlá odpověď**
>
> **Nepřevzorkující** = Nyquistovy, $f_s$ jen o málo větší než $2f_{max}$, každý vzorek se převádí samostatně *[mimo podklady předmětu]*.
>
> - **D/A:** váhové odpory, R–2R, W–2W, rezistorový řetězec, přerozdělení náboje, spínané proudové zdroje [[29, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=11), [[29, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=13), *[mimo podklady předmětu]*.
> - **A/D:** flash (nejrychlejší, $2^n-1$ komparátorů), pipeline, SAR, algoritmický, dvojí integrace (pomalý, přesný) [[31, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=1), *[mimo podklady předmětu]*.
>
> | Nakresli: SAR | Činnost |
> |---|---|
> | <span style="display:inline-block;width:min(400px,40vw)">Zapojení:</span> ![Blokové schéma převodníku s postupnou aproximací: vzorkovač, komparátor, logika, DAC](magistr/B2M31IASA/img/adc_sar.svg) | Vzorkovač drží $U_{in}$. Logika zkouší bity od MSB: nastaví bit na 1, DAC vytvoří $U_{DAC}$, komparátor porovná. Je-li $U_{in}<U_{DAC}$, bit se vrátí na 0. Hotovo za $n$ taktů [[31, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=1). *(podle: [[29, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=10))* |
>
> **Řešení:** rozhoduje DAC: R–2R (malá plocha, statický odběr), W–2W (jen tranzistory), **kapacitní** (téměř nulový statický příkon, sám vzorkuje; cena je plocha) [[29, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=12), [[29, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=20), *[vlastní úvaha]*.


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #35 (3:39 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/qNTqsgU7E1I" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/qNTqsgU7E1I" title="IASA #35 – Nepřevzorkující převodníky" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Nepřevzorkující** (Nyquistovy) převodníky pracují s $f_s$ jen o málo větším než $2f_{max}$; každý vzorek se převede samostatně *[mimo podklady předmětu]*. Opakem jsou převzorkující ΣΔ [[31, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=2).

**D/A:** váhové odpory, žebřík **R–2R** a **W–2W** (binární váhy proudů nebo napětí); rezistorový řetězec ($2^n$ odporů a přepínač, monotónní); **přerozdělení náboje** (binárně vážené kondenzátory); spínané proudové zdroje (nejrychlejší, horní bity teploměrově) [[29, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=11), [[29, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=13), *[mimo podklady předmětu]*.

| A/D | Struktura | Bity | Rychlost |
|---|---|---|---|
| **paralelní (flash)** | $2^n-1$ komparátorů a dekodér | 6–8 | největší [[31, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=1), *[mimo podklady předmětu]* |
| **zřetězený (pipeline)** | řada stupňů S/H, malý ADC, DAC, zesílení zbytku | 8–16 | velká, ale zpoždění *[mimo podklady předmětu]* |
| **SAR** (postupná aproximace) | komparátor, DAC, logika | 8–18 | střední, $n$ taktů [[29, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=10), [[31, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=1), *[mimo podklady předmětu]* |
| **algoritmický (cyklický)** | jeden stupeň ×2 použitý $n$krát | 8–12 | střední až malá [[29, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=21), *[mimo podklady předmětu]* |
| **s dvojí integrací** | integrátor, komparátor, čítač | 12–20 | malá [[31, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=1), *[mimo podklady předmětu]* |

**Možnosti obvodového řešení** (rozhoduje hlavně DAC): **R–2R:** malá plocha, dvě hodnoty odporů; statický odběr, spínače v sérii s 2R [[29, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=11). **W–2W:** jen tranzistory, trimování, jednoduchost; větší spotřeba, komparátor musí být přesný v celém rozsahu [[29, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=12). **Kapacitní:** téměř nulový statický příkon, sám vzorkuje (netřeba S/H), kompenzace offsetu komparátoru; plocha, potřeba plovoucích kapacit [[29, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=20).

**Další bloky:** **komparátor** = předzesilovač a klopný obvod, nulování offsetu, rozlišení lepší než ½ LSB; **logika** = posuvný a výsledkový registr, malá plocha; **vzorkovač**: šum $kT/C$ a jitter omezují rozlišení *[mimo podklady předmětu]*.

Proto je kapacitní SAR dnes nejběžnější úsporný převodník pro 8–14 bitů a jednotky MS/s *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [29] ŽÍDEK, J.; ŠUBRT, O. *ADC architectures overview*: [[29, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=10), [[29, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=11), [[29, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=12), [[29, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=13), [[29, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=20), [[29, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=21)
- [31] *Základní vlastnosti a použití Σ–Δ převodníků*: [[31, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=1), [[31, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=2)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [19](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F19-ad-da-prevodniky.md).

## 36. Žebříčkové převodníky R–2R a W–2W

> **Znění:** Převodníky D/A v mikroelektronické realizaci: Načrtněte žebříčkový R-2R (nebo W-2W) převodník v proudovém a napěťovem módu.

> **⚡ Rychlá odpověď**
>
> **Nakresli R–2R:** podélně odpory $R$, příčně $2R$ s přepínači, na konci zakončení $2R$ [[29, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=11).
>
> - **Proudový mód:** $U_{ref}$ na začátek žebříku, proud se v každém uzlu půlí, přepínače ho vedou do virtuální země OZ nebo do země: $I_o = \frac{U_{ref}}{R}\cdot\frac{D}{2^n}$, $U_o = -R_FI_o$. Proudy se při přepínání nemění → rychlý *[vlastní výpočet podle* [[29, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=11)*]*.
> - **Napěťový mód:** vstup a výstup prohozené, přepínače připojují $2R$ na $U_{ref}$ nebo zem, výstup je uzel u MSB (sledovač): $U_o = U_{ref}\frac{D}{2^n}$, $R_{out} = R$ *[vlastní výpočet podle* [[32, s. 14]](https://moodle.fel.cvut.cz/pluginfile.php/619180/mod_resource/content/1/ADC_DAC_souhrnna2026_v01.pdf#page=14)*]*.
> - **W–2W:** $R$ → tranzistor $2W/L$, $2R$ → tranzistor $W/L$, proudy $I_{ref}$, $I_{ref}/2$, $I_{ref}/4$, … [[29, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=11)
>
> ![R–2R v proudovém módu](magistr/B2M31IASA/img/dac_r2r.svg)
>
> *Podle: [[29, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=11) (OZ doplněn)*
>
> ![R–2R v napěťovém módu](magistr/B2M31IASA/img/dac_r2r_u.svg)
>
> *Podle [[32, s. 14]](https://moodle.fel.cvut.cz/pluginfile.php/619180/mod_resource/content/1/ADC_DAC_souhrnna2026_v01.pdf#page=14)*


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #36 (3:15 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/XHDemXStpos" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/XHDemXStpos" title="IASA #36 – Žebříčkové převodníky R–2R a W–2W" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Proudový mód:**

Vidět z kteréhokoli uzlu dál je vždy odpor $2R$, paralelně s příčným $2R$, proud se tedy v každém uzlu **dělí na polovinu**. Přepínače vedou proud větve buď do virtuální země, nebo do země, proto se proudy při přepínání nemění (odvozeno z [[29, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=11)):

$$
I_k = \frac{U_{ref}}{R}\cdot\frac{2^k}{2^n},\qquad \boxed{I_o = \frac{U_{ref}}{R}\cdot\frac{D}{2^n},\quad U_o = -R_FI_o}
$$

### Napěťový mód R–2R a žebřík W–2W

**Napěťový mód:** Přepínače připojují větve $2R$ na $U_{ref}$ nebo na zem. Podle Théveninovy věty každý uzel napětí od nižších bitů půlí: $\boxed{U_o = U_{ref}\dfrac{D}{2^n}}$, $R_{out} = R$ (nezávisí na kódu) *[vlastní výpočet podle* [[32, s. 14]](https://moodle.fel.cvut.cz/pluginfile.php/619180/mod_resource/content/1/ADC_DAC_souhrnna2026_v01.pdf#page=14)*]*

| | Proudový mód | Napěťový mód |
|---|---|---|
| výstup | proud, nutný převodník I→U | přímo napětí, stačí sledovač *[vlastní úvaha]* |
| přepínače | na skoro nulovém napětí, stálé proudy → **rychlý**, malé zákmity | přepínají $U_{ref}$, mění se napětí uzlů → pomalejší *[vlastní úvaha]* |
| zátěž reference | stálá ($R$) | závisí na kódu *[vlastní úvaha]* |

Kritický přechod pro oba je 011…1 → 100…0 (chyba MSB větší než 1 LSB = nemonotónnost) *[mimo podklady předmětu]*.

**W–2W (proudový mód v CMOS):**

![](magistr/B2M31IASA/img/dac_w2w.svg)

*Podle: [[29, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=11)*

- Odpor $R$ nahradí tranzistor $2W/L$, odpor $2R$ tranzistor $W/L$ (při stejném $U_{GS}$ se proud dělí v poměru $W/L$; platí i pro nelineární tranzistory) [[29, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=11), *[mimo podklady předmětu]*.
- Velikost proudů nastaví zrcadlo s $I_{ref}$: větve $I_{ref}$, $I_{ref}/2$, $I_{ref}/4$, … Poslední větev je zakončení [[29, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=11).
- **+** jen tranzistory, digitální technologie, malá plocha, možnost trimování [[29, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=12). **−** přesnost podle souběhu ($\Delta U_{T0}$) *[mimo podklady předmětu]*, větší spotřeba [[29, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=12).

Napěťový mód W–2W vznikne stejně jako u R–2R (prohozením vstupu a výstupu, větve přepínané mezi $U_{ref}$ a zemí). Tranzistory musí pracovat v lineární oblasti jako odpory, v praxi se používá téměř jen proudová verze *[vlastní úvaha]*.

**Zdroje k otázce**

- [29] ŽÍDEK, J.; ŠUBRT, O. *ADC architectures overview*: [[29, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=11), [[29, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=12)
- [32] *ADC_DAC_souhrnna2026_v01*: [[32, s. 14]](https://moodle.fel.cvut.cz/pluginfile.php/619180/mod_resource/content/1/ADC_DAC_souhrnna2026_v01.pdf#page=14)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [19](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F19-ad-da-prevodniky.md).

## 37. SC D/A převodník s přerozdělováním náboje

> **Znění:** D/A převodník SC s přerozdělováním náboje. Načrtněte zjednodušené schéma a vysvětlete princip. Jaké jsou jeho reálné vlastnosti?

> **⚡ Rychlá odpověď**
>
> **Nakresli:** kondenzátory $C_U, 2C_U,\ldots,2^{n-1}C_U$ a zakončovací $C_U$ se společnou horní elektrodou (výstup a spínač reset na zem); spodní elektrody přepínané na $U_{ref}$ nebo zem [[29, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=13).
>
> ![](magistr/B2M31IASA/img/dac_sc.svg)
>
> *Podle: [[29, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=13)*
>
> **Princip:** po resetu horní uzel plave a jeho náboj se zachová. Připojením spodních elektrod na $U_{ref}$ se náboj přerozdělí (kapacitní dělič): $U_o = U_{ref}\dfrac{D}{2^n}$ *[vlastní výpočet podle* [[29, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=13)*]*.
>
> **Skutečné vlastnosti:** přesnost podle souběhu kapacit (asi 0,1 %, 10 bitů), plocha roste s $2^n$, parazitní kapacita horního uzlu = chyba zisku, injekce náboje = offset, šum $kT/C$, svod, nutný oddělovací stupeň. Výhoda: téměř nulový statický příkon, funguje i jako vzorkovač [[29, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=20), *[mimo podklady předmětu]*.


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #37 (3:48 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/6JMRwjl6oc0" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/6JMRwjl6oc0" title="IASA #37 – SC D/A převodník s přerozdělováním náboje" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Zapojení:** binárně vážené kondenzátory $C_U, 2C_U,\ldots,2^{n-1}C_U$ a jeden zakončovací $C_U$. Horní elektrody jsou společné (výstup), spodní se přepínají na $U_{ref}$ nebo zem. Celkem $C_{tot} = 2^nC_U$ [[29, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=13).

**Princip:**

1. **Reset (R):** horní elektrody i všechny spodní na zem, náboj je nula [[29, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=13).
2. **Převod:** reset se rozpojí, horní uzel plave a jeho **náboj se zachová**. Spodní elektrody s $b_i = 1$ se připojí na $U_{ref}$. Náboj se přerozdělí (kapacitní dělič) (odvozeno z [[29, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=13)):

$$
\sum_{b_i=1}C_i(U_o-U_{ref})+\sum_{\text{ostatní}}C_iU_o = 0\ \Rightarrow\ \boxed{U_o = U_{ref}\frac{\sum b_i2^iC_U}{2^nC_U} = U_{ref}\frac{D}{2^n}}
$$

### Použití v SAR a skutečné vlastnosti

**Použití v SAR:** pole nejdřív navzorkuje $U_{in}$, pak se zkouší bity a komparátor sleduje jen znaménko zbytku na horním uzlu. Příklad ($U_{in} = 0{,}29\,U_{ref}$): zbytky 0,21; −0,04; 0,085; 0,0225; −0,009; 0,007; −0,001 → kód **0100101** (0,289) [[29, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=15), [[29, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=16), [[29, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=17), [[29, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=18), [[29, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=19).

**Skutečné vlastnosti:**

- **souběh kapacit** určuje DNL a INL; jednotkové kondenzátory ve společném těžišti, přesnost asi 0,1 % → 10 bitů bez kalibrace *[mimo podklady předmětu]*,
- **plocha** roste jako $2^n$ (řešení: rozdělené pole s vazebním kondenzátorem) [[29, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=20), *[mimo podklady předmětu]*,
- **parazitní kapacita horního uzlu** $C_p$: $U_o = U_{ref}\frac{D}{2^n}\cdot\frac{C_{tot}}{C_{tot}+C_p}$, tedy jen chyba zisku *[mimo podklady předmětu]*; v SAR nevadí, protože se rozhoduje podle znaménka [[29, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=20).
- **injekce náboje** resetovacího spínače: offset *[mimo podklady předmětu]*,
- šum $kT/C_{tot}$ omezuje $C_U$ zdola *[mimo podklady předmětu]*,
- **svod**: hodnota se drží jen omezenou dobu → nejnižší kmitočet *[mimo podklady předmětu]*,
- výstup nesnese stejnosměrnou zátěž, nutný oddělovací stupeň *[vlastní úvaha]*,
- výhody: téměř nulový statický příkon, dobrá teplotní stálost, funguje i jako vzorkovač, kompenzuje offset komparátoru [[29, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=20), *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [29] ŽÍDEK, J.; ŠUBRT, O. *ADC architectures overview*: [[29, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=13), [[29, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=15), [[29, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=16), [[29, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=17), [[29, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=18), [[29, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=19), [[29, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=20)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [19](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F19-ad-da-prevodniky.md).

## 38. Převodníky A/D: přehled, aproximační a algoritmické
> **Znění:** Převodníky A/D v mikroelektronické realizaci: Napište jejich stručný přehled a nejpoužívanější typy, se zaměřením na aproximační a algoritmické převodníky.

> **⚡ Rychlá odpověď**
>
> **Přehled:** flash (1 takt, 6–8 bitů), pipeline (rychlý, zpoždění), **SAR** ($n$ taktů, 8–18 bitů), **algoritmický** ($n$ taktů, 8–12 bitů), dvojí integrace (pomalý, přesný), sigma-delta (16–24 bitů) [[31, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=1), *[mimo podklady předmětu]*.
>
> - **SAR:** stálý vzorek se porovnává s postupně upravovaným napětím z DAC (binární vyhledávání od MSB). Přesnost určuje DAC, v CMOS nejčastěji kapacitní [[29, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=10), [[29, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=14).
> - **Algoritmický:** reference je stálá, mění se signál: $x_{i+1} = 2x_i-b_iU_{ref}$, $b_i = 1$ pro $2x_i\ge U_{ref}$. Jeden stupeň v kruhu = nejmenší plocha, přesnost určuje násobení ×2 [[29, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=28). **RSD** (1,5 bitu) dovolí chybu komparátoru do $\pm U_{ref}/4$ [[29, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=22), [[29, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=26).


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #38 (3:24 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/30gocEZMd3c" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/30gocEZMd3c" title="IASA #38 – Převodníky A/D: přehled, aproximační a algoritmické" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

| Typ | Doba převodu | Bity | Klady a zápory |
|---|---|---|---|
| flash (paralelní) | 1 takt | 6–8 | nejrychlejší; $2^n-1$ komparátorů [[31, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=1), *[mimo podklady předmětu]* |
| pipeline (zřetězený) | 1 takt, zpoždění $n$ | 8–16 | rychlý; přesné zesilovače ×2 *[mimo podklady předmětu]* |
| **SAR** (aproximační) | $n$ taktů | 8–18 | malý příkon, jeden komparátor [[31, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=1), [[29, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=20), *[mimo podklady předmětu]* |
| **algoritmický** | $n$ taktů | 8–12 | nejmenší plocha; nutné přesné ×2 [[29, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=21), [[29, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=28), *[mimo podklady předmětu]* |
| s dvojí integrací | až $2^{n+1}$ taktů | 12–20 | přesný, pomalý, potlačí 50 Hz [[31, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=1), *[mimo podklady předmětu]* |
| sigma-delta | mnoho taktů | 16–24 | převzorkující; malé pásmo [[31, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=1), [[31, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=2) |

| Aproximační (SAR) | Činnost |
|---|---|
| Zapojení: ![Převodník s postupnou aproximací: vzorkovač, komparátor, logika a DAC](magistr/B2M31IASA/img/adc_sar.svg) | Porovnává **stálý vzorek** s postupně upravovaným napětím z DAC, tedy binární vyhledávání od MSB (½ rozsahu, další bit ¼…). Přesnost určuje **DAC**, v CMOS nejčastěji kapacitní. Příklad: 4 bity, $U_{ref}$ = 5 V, $U_{in}$ = 2,7 V → prahy 2,5 ✓; 3,75 ✗; 3,125 ✗; 2,81 ✗ → **1000** *[vlastní výpočet]*. *(podle: [[29, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=10))* |

| Algoritmický (cyklický), jeden stupeň | Činnost |
|---|---|
| Zapojení: ![Jeden stupeň algoritmického převodníku: vzorkovač, 1b ADC, 1b DAC, rozdíl, násobení](magistr/B2M31IASA/img/adc_pipeline.svg) | Reference zůstává **stálá** a mění se **signál**: zbytek se násobí dvěma a případně se odečte reference (bity od MSB): $x_{i+1} = 2x_i-b_i\,U_{ref}$, $\ b_i = 1$ pro $2x_i\ge U_{ref}$. Jeden stupeň v kruhu → malá plocha; tytéž stupně za sebou → pipeline. Omezení: chyba násobení ×2, offset komparátoru, nahromadění chyb. *(podle: [[32, s. 36]](https://moodle.fel.cvut.cz/pluginfile.php/619180/mod_resource/content/1/ADC_DAC_souhrnna2026_v01.pdf#page=36); [[29, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=21))* |

- **RSD** (redundantní, 1,5 bitu): dva prahy $\pm U_{ref}/4$ a číslice −1, 0, +1. Zbytek $x_{i+1} = 2x_i-D_iU_{ref}$ zůstane v rozsahu i při chybě komparátoru do $\pm U_{ref}/4$, stačí tedy jednoduché komparátory. Realizace: SC (dva takty na bit, poměr kapacit 1:1) nebo SI (otázka 39) [[29, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=21), [[29, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=22), [[29, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=26), [[29, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=27), [[29, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=28).

**Porovnání:** SAR mění referenci (DAC), chyby dělá souběh DAC a plocha je $2^nC_U$. Algoritmický mění signál, chyby dělá násobení ×2 a odečtení, plocha téměř nezávisí na $n$ *[vlastní úvaha]*.

**Zdroje k otázce**

- [29] ŽÍDEK, J.; ŠUBRT, O. *ADC architectures overview*: [[29, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=10), [[29, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=14), [[29, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=20), [[29, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=21), [[29, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=22), [[29, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=26), [[29, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=27), [[29, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=28)
- [31] *Základní vlastnosti a použití Σ–Δ převodníků*: [[31, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=1), [[31, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=2)
- [32] *ADC_DAC_souhrnna2026_v01*: [[32, s. 36]](https://moodle.fel.cvut.cz/pluginfile.php/619180/mod_resource/content/1/ADC_DAC_souhrnna2026_v01.pdf#page=36)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [19](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F19-ad-da-prevodniky.md).

## 39. Násobicí algoritmus a jeho realizace v SI
> **Znění:** Vysvětlete násobící algoritmus A/D převodu. Nakreslete schematický náčrt implementace tohoto algoritmu technikou SI (jednoduché schéma a příslušný časový diagram). Jakým způsobem jsou realizovány jednotlivé algoritmické operace?

> **⚡ Rychlá odpověď**
>
> **Algoritmus** (od MSB): vzorek zdvojnásob a porovnej s referencí. Je-li větší, bit = 1 a referenci odečti, jinak bit = 0. Zbytek jde do dalšího cyklu: $i_{k+1} = 2i_k-b_kI_{ref}$ [[26, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=17).
>
> **Realizace v SI. Nakresli:** společný uzel, na něm buňky N1, N2 (NMOS) a PN1 (PMOS), zdroj $I_{ref}$ se spínačem a komparátor [[26, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=19).
> - **násobení 2:** fáze 1 a 2 uloží tentýž proud do N1 a N2, ve fázi 3 se sečtou do PN1 [[26, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=18), [[26, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=20), [[26, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=21), [[26, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=22),
> - **porovnání:** fáze 4, znaménko $2i-I_{ref}$ určí bit [[26, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=18), [[26, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=23),
> - **odečtení:** spojení proudů v uzlu, spínač $I_{ref}$ řídí bit [[26, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=18), [[26, s. 24]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=24),
> - **paměť:** PN1 drží $2i$ do dalšího cyklu [[26, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=22), [[26, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=23).
>
> ![Schéma a časový diagram cyklického převodníku SI](magistr/B2M31IASA/img/si_adc.svg)
>
> *Zjednodušeno podle: [[26, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=19)*


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #39 (3:27 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/Fd1lJr_Q_pE" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/Fd1lJr_Q_pE" title="IASA #39 – Násobicí algoritmus a jeho realizace v SI" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Proč funguje:** násobení dvěma posune binární číslo o jedno místo doleva, porovnání zjistí bit, který „přetekl“ *[vlastní úvaha]*.

### Algoritmus (1 bit na cyklus, od MSB)

![Vývojový diagram](magistr/B2M31IASA/img/alg_2x.svg)

*Podle: [[26, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=17)*

Vzorek se **zdvojnásobí** a **porovná** s referencí. Je-li větší, bit je 1 a reference se **odečte**, jinak je bit 0 a hodnota zůstane. Zbytek vstupuje do dalšího cyklu ([[26, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=17)):

$$
\boxed{i_{k+1} = 2i_k-b_kI_{ref}}
$$

### Realizace technikou spínaných proudů

| Operace | Realizace |
|---|---|
| **násobení dvěma** | tentýž proud se postupně uloží do dvou buněk (N1, N2), ve 3. fázi se obě současně čtou do společného uzlu, součet $2i$ převezme třetí buňka (PN1) [[26, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=18), [[26, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=22) |
| **odečítání** | spojení výstupů buňky a zdroje $I_{ref}$ v uzlu (rozdíl proudů podle 1. Kirchhoffova zákona) [[26, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=18) |
| **porovnání** | odečte se $I_{ref}$ a detektor nuly určí **znaménko** rozdílu [[26, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=18) |
| **paměť zbytku** | PN1 drží $2i$ do dalšího cyklu [[26, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=20), [[26, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=23) |

**Čtyři fáze na bit:**

1. proud $i$ (při 1. bitu $I_{in}$, jinak zbytek z PN1) → N1 [[26, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=20),
2. totéž → N2 [[26, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=21),
3. PN1 zapíše $i_{N1}+i_{N2} = 2i$ [[26, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=22),
4. do komparátoru teče $2i-I_{ref}$; klopný obvod uloží bit a řídí F8 pro další cyklus [[26, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=23), [[26, s. 24]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=24).

**Příklad:** $I_{in}$ = 100 µA, $I_{ref}$ = 127,66 µA: 200 → 1, zbytek 72,3; 144,7 → 1, 17,0; 34,0 → 0; 68,1 → 0; 136,2 → 1, 8,5; 17 → 0; 34 → 0; 68 → 0. Kód **11001000** = 200 [[26, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=25), zpětně $\frac{200}{256}\cdot127{,}66$ = 99,7 µA *[vlastní výpočet]*.

**Vlastnosti:** + digitální CMOS, násobení **nezávisí na poměru kapacit** [[26, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=26) ani na souběhu tranzistorů (tytéž buňky zapisují i čtou), malá plocha *[vlastní úvaha]*. − chyby buněk (injekce, vodivosti) se násobí, proto buňky S³I-GGA-casc [[26, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=19); malý příkon by vyžadoval slabou inverzi, a ta má velký šum [[26, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=26).

**Zdroje k otázce**

- [26] ŠUBRT, O. *Technika spínaných proudů (Switched-Current, SI)*: [[26, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=17), [[26, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=18), [[26, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=19), [[26, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=20), [[26, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=21), [[26, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=22), [[26, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=23), [[26, s. 24]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=24), [[26, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=25), [[26, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=26)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [24](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F24-si-bunky-a-realne-vlivy.md), [19](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F19-ad-da-prevodniky.md).

## 40. Parametry a testování A/D převodníků

> **Znění:** Parametry a testování A/D převodníků. Vyjmenujte základní chybové parametry a uveďte jejich stručné definice (zejména INL a DNL).

> **⚡ Rychlá odpověď**
>
> - **DNL:** odchylka **šířky kódu** od 1 LSB, $DNL(c) = \frac{U(c+1)-U(c)}{U_{LSB}}-1$. $DNL = -1$ = chybějící kód [[29, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=4), [[29, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=32), [[30, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=6).
> - **INL:** odchylka **kódové hrany** od ideální přímky, $INL(c) = \frac{U(c)-U_{id}(c)}{U_{LSB}} = \sum_{k<c}DNL(k)$ [[29, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=4), [[29, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=32), [[30, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=6).
> - **Offset** (posun první hrany), **chyba zisku** (sklon přímky) *[mimo podklady předmětu]*, monotónnost [[29, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=5), kvantizační chyba $\pm\frac12$ LSB *[mimo podklady předmětu]*.
> - **Dynamické:** SNR (ideálně $6{,}02n+1{,}76$ dB), SNDR, $ENOB = \frac{SNDR-1{,}76}{6{,}02}$, SFDR, jitter [[29, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=6) [[31, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=2), THD *[mimo podklady předmětu]*.
> - **Testování:** histogramová metoda (otevřená smyčka), servosmyčka (uzavřená smyčka), FFT [[30, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=7), *[mimo podklady předmětu]*.


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #40 (3:31 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/M5f4ge4QiQA" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/M5f4ge4QiQA" title="IASA #40 – Parametry a testování A/D převodníků" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Kódová hrana** $U(c)$ je vstupní napětí, při kterém jsou kódy $c-1$ a $c$ stejně pravděpodobné [[30, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=5). $U_{LSB} = U_{FSR}/2^n$.

| INL a DNL na převodní charakteristice | Statické parametry |
|---|---|
| Graf: ![Převodní charakteristika převodníku s vyznačenou chybou DNL a INL v LSB](magistr/B2M31IASA/img/adc_inl.svg) | **DNL** (diferenciální nelinearita) = odchylka šířky kódu od 1 LSB: $\boxed{DNL(c) = \dfrac{U(c+1)-U(c)-U_{LSB}}{U_{LSB}}}$ **INL** (integrální nelinearita) = odchylka kódové hrany od ideální přímky (koncovými body nebo nejmenšími čtverci): $\boxed{INL(c) = \dfrac{U(c)-U_{id}(c)}{U_{LSB}} = \displaystyle\sum_{k<c}DNL(k)}$ *(podle: [[29, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=4); [[30, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=6))* |

**Další statické parametry:**

- **offset**: posun první hrany, **chyba zisku**: odchylka sklonu přímky; oba se dají zkalibrovat, **chybějící kód**: $DNL = -1$ LSB *[mimo podklady předmětu]*,
- **monotónnost**: kód s rostoucím vstupem neklesá [[29, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=5),
- **kvantizační chyba**: $\pm\frac12$ LSB, efektivně $U_{LSB}/\sqrt{12}$ (i u ideálního převodníku) [[31, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=2), *[mimo podklady předmětu]*.

(Zdroj [[29, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=4) přiřazuje DNL ke hraně na konci kódu, $DNL(C) = \frac{U(C)-U(C-1)}{U_{LSB}}-1$. Jde jen o posun indexu.)

**Dynamické parametry** (sinus na vstupu, FFT):

- **SNR**: signál k šumu, ideálně $6{,}02n+1{,}76$ dB; **SNDR (SINAD)**: signál k šumu a zkreslení [[31, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=2), [[29, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=6),
- **ENOB** $= \frac{SNDR-1{,}76}{6{,}02}$: efektivní počet bitů [[31, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=2), [[29, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=6),
- **SFDR**: odstup od největší rušivé složky [[29, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=6), [[29, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=8), **THD**: harmonické zkreslení *[mimo podklady předmětu]*,
- **aperturní jitter** $t_j$: $SNR_j = -20\log(2\pi f_{in}t_j)$ [[29, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=6), [[29, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=7), *[mimo podklady předmětu]*,

**Testování** (vždy se hledají kódové hrany):

- **otevřená smyčka**: počítání a vážení kódů, **histogramová metoda** (rychlá, i dynamické chyby) [[30, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=7),
- **uzavřená smyčka**: **servosmyčka** (přesná poloha hrany, statické chyby) [[30, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=7), FFT analýza pro dynamické parametry *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [29] ŽÍDEK, J.; ŠUBRT, O. *ADC architectures overview*: [[29, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=4), [[29, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=5), [[29, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=6), [[29, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=7), [[29, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=8), [[29, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=32)
- [30] ŠUBRT, O. *Úvod do techniky extrakce parametrů A/D převodníků*: [[30, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=5), [[30, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=6), [[30, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=7)
- [31] *Základní vlastnosti a použití Σ–Δ převodníků*: [[31, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=2)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [19](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F19-ad-da-prevodniky.md).

## 41. Servosmyčková a histogramová metoda
> **Znění:** Metody testování A/D převodníků. Nakreslete blokové schéma servosmyčkové a histogramové metody. Jak fungují a jaké jsou jejich vlastnosti a využití?

> **⚡ Rychlá odpověď**
>
> - **Servosmyčka. Nakresli kruh:** integrátor → ADC → číslicový komparátor s kódem $C_{REG}$ → 1bitový DAC → integrátor; na vstupu ADC voltmetr. Vstup se ustálí **kolem kódové hrany** a voltmetr ji změří. Přesná, statické chyby, pomalá pro mnoho bitů; laboratoř a simulace [[30, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=7), [[30, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=10).
> - **Histogram. Nakresli řetězec:** generátor (sinus, trojúhelník) → filtr → ADC → histogram → výpočet. Širší kód zachytí víc vzorků: $DNL(c) = \frac{h(c)}{h_{ref}(c)}-1$, $INL(c) = \sum_{k<c}DNL(k)$. Rychlý, i dynamické chyby, ale velký soubor dat, čistý signál a neodhalí nemonotónnost; výrobní testování [[30, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=7), [[30, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=8), *[vlastní úvaha]*.
>
> ![Servosmyčka](magistr/B2M31IASA/img/adc_servo.svg)
>
> *Podle: [[30, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=10)*
>
> ![Histogramová metoda](magistr/B2M31IASA/img/adc_histogram.svg)
>
> *Podle: [[30, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=8)*


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #41 (4:48 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/B18fijRKNks" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/B18fijRKNks" title="IASA #41 – Servosmyčková a histogramová metoda" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Servosmyčka (uzavřená smyčka, IEEE 1241)**

1. Do registru se zapíše hledaný kód $C_{REG}$ [[30, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=10).
2. Číslicový komparátor porovná výstup převodníku: pro $C_{ADC}\ge C_{REG}$ je výsledek 0 a integrátor klesá, jinak 1 a integrátor roste [[30, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=10).
3. Smyčka se ustálí tak, že vstup **kmitá kolem kódové hrany** $C_{REG}$ (50 % kódů nad, 50 % pod) [[30, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=5), [[30, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=10).
4. Voltmetr změří průměr na výstupu integrátoru = napětí hrany. Z hran všech kódů se spočítá DNL a INL [[30, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=6), [[30, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=10).

**Vylepšená verze:** diskrétní integrátor s proměnným krokem a řídicí logikou, počáteční hodnota z kalibračního DAC, detekce chybějících kódů [[30, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=11), [[30, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=12). Krok se s každou iterací zmenšuje, rozlišení po $N$ krocích je $\varepsilon^{N-1}$ LSB [[30, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=12). Pro 1 mLSB stačí asi 18 kroků [[30, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=13) ($\varepsilon = 2/3$ [[30, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=19)) místo 1000.

### Histogramová metoda (otevřená smyčka)

1. Generátor (a filtr) dodá čistý signál známého průběhu, který mírně přesahuje rozsah [[30, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=8), *[vlastní úvaha]*.
2. Zaznamená se velký počet vzorků a spočítá četnost $h(c)$ každého kódu [[30, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=8).
3. Porovná se s referenčním histogramem: **trojúhelník** má četnost stálou, **sinus** vanovou křivku $h_{ref}\propto\dfrac{1}{\sqrt{U_m^2-u^2}}$ (Mahoney). ([[30, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=8); [[29, s. 35–36]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=35))

$$
\boxed{DNL(c) = \frac{h(c)}{h_{ref}(c)}-1,\qquad INL(c) = \sum_{k<c}DNL(k)}
$$

Širší kód zachytí víc vzorků. Chybějící kód má $h = 0$ *[vlastní úvaha]*.

| | Servosmyčka | Histogram |
|---|---|---|
| zachytí | **statické** chyby | statické i **dynamické** (při skutečném $f_{in}$) [[30, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=7) |
| data | málo převodů na hranu, ale pro každý kód zvlášť | **velký soubor** (při rozlišení 0,01 LSB asi 100 vzorků na kód) [[30, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=8), [[30, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=9), *[vlastní úvaha]* |
| nároky | přesný voltmetr, stabilní smyčka | velmi čistý zdroj signálu, nesoudělné $f_{in}$ a $f_s$ *[mimo podklady předmětu]* |
| slabiny | pomalá pro mnoho bitů, šum v hraně | neodhalí nemonotónnost (kódy se jen počítají) *[vlastní úvaha]* |
| **využití** | laboratoř, **simulace** (převod trvá hodiny, důležitý je počet kroků) | **výrobní testování**, měření hotových čipů [[30, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=7), [[30, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=9) |

**Zdroje k otázce**

- [29] ŽÍDEK, J.; ŠUBRT, O. *ADC architectures overview*: [[29, s. 35–36]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=35)
- [30] ŠUBRT, O. *Úvod do techniky extrakce parametrů A/D převodníků*: [[30, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=5), [[30, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=6), [[30, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=7), [[30, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=8), [[30, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=9), [[30, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=10), [[30, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=11), [[30, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=12), [[30, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=13), [[30, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=19)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [19](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F19-ad-da-prevodniky.md).

