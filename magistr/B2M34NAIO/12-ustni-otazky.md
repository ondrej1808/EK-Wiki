# 12 – Typické ústní otázky s odpovědí (AI)

> [!warning] Cvičné otázky (AI)
>
> Otázky jsou odhad podle náplně předmětu, ne seznam od zkoušejících. Odpověz nejdřív nahlas a s tužkou, potom porovnej. Ústní navazuje na písemku: připrav si hlavně vysvětlení toho, co ti v testu nevyšlo.

## Postup návrhu a ASIC (přednášky 01, 02)

**Projdi kroky návrhu analogového IO.** Specifikace, zapojení a simulace, layout, DRC a LVS, extrakce, post-layout simulace, GDSII, test. U každého řekni, proč se dá vrátit zpět.

**Proč se analogový návrh nedá automatizovat jako číslicový?** Hodně protichůdných kritérií, spojité veličiny, citlivost na parazity a shodu, silná závislost na technologii.

**Které typy ASIC znáš a kdy který zvolíš?** Plně zákaznický (analog, obří série), standardní buňky (velké série), hradlové pole (střední, vyrábí se jen kovy), FPGA (malé série, prototyp). Rozhoduje poměr fixních nákladů a ceny kusu.

**Rozdíl PLA, PAL, PROM?** Která matice je programovatelná: obě; jen AND; jen OR.

**Proč má EEPROM dva tranzistory na bit?** Prahové napětí po tunelování se špatně hlídá, buňku proto odděluje výběrový tranzistor.

**Co přináší SOI?** Menší parazitní kapacity a body effect, nižší napájení, žádný latch-up.

**K čemu je OPC a PSM?** Zlepšují rozlišení litografie: předkreslení masky a interference s opačnou fází.

## Zesilovací stupně (přednáška 03)

**Proč aktivní zátěž?** Velký odpor při malém úbytku; 1 MΩ při 100 µA by jinak potřeboval 100 V.

**Proč má sledovač zisk pod 1?** Hlavně kvůli body efektu: $\frac{g_{m1}}{g_{m1}+g_{s1}+g_{ds}}$.

**K čemu je stupeň se společným gatem?** Malý vstupní odpor $\approx1/g_m$: zakončení vedení, proudový vstup, kaskoda.

## MOSFET a gm/ID

**Proč se navrhuje přes gm/ID a ne přes $V_{OV}$?** Kvadratický zákon platí jen v silné inverzi. $g_m/I_D$ je spojité přes všechny oblasti, bere se ze simulace a přímo vstupuje do zisku.

**Jaké je maximum $g_m/I_D$ a proč?** $1/(nU_T)$, u HV NMOS asi 28 V⁻¹. Ve slabé inverzi je proud exponenciální jako u BJT, ale hradlo ovládá povrchový potenciál jen z části ($1/n$). BJT má $1/U_T\approx38{,}7$ V⁻¹.

**Závisí vlastní zisk na proudu?** Při stálém IC a L ne: $\frac{g_m}{I_D}V_A$. Při stálém W/L s proudem klesá, protože roste IC.

**Rozdíl mezi saturací a silnou inverzí?** Saturace: $V_{DS}>V_{DSAT}$. Silná inverze: IC > 10.

## Proudová zrcadla

**Proč zrcadlo v silné inverzi a pár ve slabé?** Chyba proudu je $\frac{g_m}{I_D}\Delta V_{TH}$ (chci malé), vstupní offset od proudové chyby je $\frac{\Delta I/I}{g_m/I_D}$ (chci velké).

**Proč poměr nedělat délkou L?** Efektivní L se liší o konstantu a $V_{TH}$ závisí na L, takže poměr nesedí. Stejné jednotky se zkreslí stejně.

**Co se stane, když $V_{OUT}$ klesne pod minimum?** Kaskoda nebo výstupní tranzistor přejde do triody, $R_{out}$ se zhroutí a proud klesá.

**Porovnej jednoduché, kaskódové a Wilsonovo zrcadlo.** $r_{ds}$; $g_mr_{ds}^2$; řádově totéž, asi polovina. Minimum výstupu $V_{ON}$; $V_T+2V_{ON}$; tabulka přednášky u Wilsona píše $2V_{ON}$, ze zapojení ale plyne $V_T+2V_{ON}$.

**Co se stane s proudem reference z odporu, když VDD vzroste o 10 %?** Vzroste taky asi o 10 % (citlivost ≈ 1), proto se dělá bandgap.

**Jak vznikne poměr 1 : 0,5?** Dva stejné tranzistory v sérii se společným hradlem se chovají jako jeden s 2L.

## Diferenční pár a OZ

**Odkud se bere plný zisk $g_mr_{out}$ u jednoduchého výstupu?** Zrcadlo převrátí proud druhé větve a přičte ho; bez něj by byl zisk poloviční.

**Co omezuje ICMR?** Dole $V_{DSAT}$ zdroje a $V_{GS}$ páru, nahoře $V_{GS}$ zátěže a saturace páru.

**Odvoď CMRR.** Pro souhlasný signál má každá polovina ve zdroji $2R_{ss}$, zisk $\frac{Rg_m}{1+2g_mR_{ss}}$; poměr dá $2g_mR_{ss}$. Zlepší ho větší odpor zdroje (L, kaskóda) a symetrie.

**Proč je pětitranzistorový OTA stabilní bez kompenzace?** Má jediný uzel s velkou impedancí; dominantní pól dělá $C_L$.

**Kdy potřebuji CMFB?** U plně diferenčního výstupu se zátěží z proudových zdrojů, jehož souhlasná úroveň není ničím určená.

**Proč se 2. stupeň s malým $R_L$ nedá zachránit délkou L?** $r_{out}\approx R_L$. Pomůže větší $g_m$ (proud) nebo výstupní sledovač.

**Jak vznikne systematický offset?** $V_{GS}$ 2. stupně neodpovídá napětí na diodě zátěže. Řeší se stejnou proudovou hustotou M6 a M3/M4.

**Kde je na OZ neinvertující vstup?** Na straně páru, která vede přímo do STAGE1 (dvě inverze za sebou).

**Který požadavek určuje který tranzistor?** SR → $I_5$; GB → M1, M2; max. ICMR → M3, M4; min. ICMR → M5; PM a max. výstup → M6; min. výstup → M7.

**Jak zvětšíš zisk, aniž bys přidal stupeň?** Menší $I_5$ a $I_6$, větší $S_{1}$ a $S_6$, delší L, kaskody.

## Kompenzace

**Vysvětli rozštěpení pólů.** $C_C$ se Millerovým jevem zvětší v uzlu 1. stupně (pól dolů) a na vysokých kmitočtech propojí drain a hradlo M6, takže výstup vidí odpor $1/g_{m6}$ (pól nahoru).

**Proč vadí nula v pravé polorovině?** Zvedá modul a ubírá fázi, tedy posune průchod nulou dál a zmenší PM.

**Co udělá větší $C_L$ s jednostupňovým a dvoustupňovým OZ?** U jednostupňového je na $C_L$ dominantní pól: PM roste, GBW klesá. U dvoustupňového klesne $p_2$: PM klesá.

**Proč ne prostě větší $C_C$?** Klesne GBW i SR a roste plocha.

## Bandgap

**Proč vyjde vždy asi 1,2 V?** Nulový teplotní koeficient nastane, když se součet rovná extrapolovanému napětí zakázaného pásu křemíku plus malý člen s $U_T$.

**Co dělá OZ?** Vyrovná kolektorová napětí, a tím proudy.

**K čemu je startup?** Obvod má i stabilní stav s nulovým proudem.

**Závisí výstup na absolutní hodnotě odporů?** V prvním řádu ne, jen na poměru. Mění se proud a s ním slabě $V_{BE}$.

**Proč je křivka parabola?** Vyruší se jen lineární člen, v $V_{BE}$ zůstane $T\ln T$.

## Šum, layout, verifikace

**Jak snížit 1/f šum?** Větší WL, PMOS vstup, chopper.

**Co ABBA neodstraní?** Náhodný mismatch a gradienty vyššího řádu.

**Proč dummy a kam připojit?** Stejné okolí krajních prstů; na VSS/VDD, aby byly zavřené a neplavaly.

**Kde je u anténního efektu chyba a jak ji opravíš?** Dlouhý kov připojený jen k hradlu; dioda nebo přeskok do vyššího kovu u hradla.

**Co je WPE a proč víc vadí páru?** Posun $V_{TH}$ u hrany jámy; u páru jde rozdíl $V_{TH}$ přímo do offsetu.

**DRC je čisté, LVS ne. Co to znamená?** Layout je vyrobitelný, ale není to obvod ze schématu: hledej zkrat, rozpojení, parametry, piny.

**Co ti ukáže post-layout simulace?** Vliv parazitních R a C: menší PM a GBW, offset, přeslechy.

**Corners, nebo Monte Carlo?** Corners pro globální extrémy, Monte Carlo pro mismatch a výtěžnost. Potřebuji obojí.

**Pět pravidel DRC?** Width, space, enclosure, overlap, extension.

**Proč se testuje už na waferu?** Vadné čipy se nepouzdří, pouzdro a test něco stojí.

## Assertions (přednáška Šťastný)

**Co je assertion a co s ní udělá syntéza?** Vždy platné tvrzení v návrhu; syntéza ho ignoruje.

**Black box proti white box?** Black box vidí jen výstupy, chyba se tam musí dostat. White box kontroluje vnitřní stavy.

**Jaký je rozdíl mezi `assert`, `assume` a `cover`?** Kontroluj; předpokládej (formální nástroj); změř, že se to stalo.

**Je 100 % code coverage důkaz správnosti?** Ne, říká jen, že se kód vykonal. Chybějící funkci neodhalí; k tomu je funkční pokrytí.

**Co je constrained random verification?** Náhodné stimuly v povolených mezích, model a komparátor, funkční pokrytí; opakovatelnost přes semínko.

## Kreslení z paměti (samokontrola)

1. Malosignálový model MOS.
2. Jednoduché, kaskódové a Wilsonovo zrcadlo.
3. Pětitranzistorový OTA.
4. Dvoustupňový OZ s $C_C$ a $R_Z$.
5. Bode bez kompenzace a s ní.
6. Brokawova buňka se správnou polaritou OZ.
7. ABBA s dummy.
8. Řez CMOS s parazitním tyristorem.
9. Stupně CS, CD, CG.
10. Pět pravidel DRC.
