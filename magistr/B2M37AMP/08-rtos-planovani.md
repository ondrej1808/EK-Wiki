# Cvičení 8: RTOS – úlohy, plánování, přepínání kontextu a synchronizace

## Procvičovací otázky – Lab 08

### 1. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Rozdíl mezi `SysTick` a `PendSV` při přepínání kontextu na ARM Cortex-M
- **`SysTick`** tvoří pravidelný tik plánovače a rozhoduje *„kdy“* se má přepnout úloha (nastaví požadavek `PENDSVSET`) [[1, s. 177]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=182), [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183), [[10, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=72).
- **`PendSV`** má **nejnižší prioritu** ze všech přerušení a provádí vlastní přepnutí kontextu (*„jak“*: uloží `R4`–`R11` na `PSP` staré úlohy, přepne `PSP` na novou úlohu a obnoví její `R4`–`R11`), aby nikdy neblokovalo hardwarová přerušení s vyšší prioritou [[1, s. 177]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=182), [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183), [[10, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=72), [[10, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=76).

### 2. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Rozdíl mezi mutexem, semaforem a frontou a co je *inverze priority*?
- **Mutex:** Vzájemné vyloučení, má *vlastníka*, podporuje dědění priority (*priority inheritance*) [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=50), [[10, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=54).
- **Semafor:** Nemá vlastníka, slouží k signalizaci (binární, např. z ISR do úlohy) nebo správě $N$ zdrojů (čítací) [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=50).
- **Fronta (*queue*):** Bezpečný přenos dat mezi úlohami/ISR [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=62).
- **Inverze priority:** Vysokoprioritní úloha H čeká na mutex držený nízkoprioritní L a mezitím je L preemptována středněprioritní M (klasika: Mars Pathfinder 1997). Řešení: *priority inheritance* (L dočasně zdědí prioritu H) [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=53), [[10, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=54).

### 3. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Kritérium plánovatelnosti RMS (*Rate-Monotonic Scheduling*)
RMS přiřazuje staticky vyšší prioritu úloze s kratší periodou $T_i$. Pro $n$ nezávislých periodických úloh s $D_i = T_i$ platí dostatečná podmínka utilizace [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174), [[10, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=28):

$$U = \sum_{i=1}^{n} \frac{C_i}{T_i} \le n\left(2^{1/n} - 1\right) \xrightarrow{n \to \infty} \ln 2 \approx 0{,}693$$

(Nutná podmínka je vždy $U \le 1$.) [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174), [[10, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=28)

### 4. <span style="color:#d93025;font-weight:700">AI</span> (3 b – Praktická úloha) Odložené zpracování z ISR do RTOS úlohy + ochrana $\text{I}^2\text{C}$ mutexem
```c
SemaphoreHandle_t btn_sem;
SemaphoreHandle_t i2c_mutex;

void EXTI15_10_IRQHandler(void) {
    BaseType_t woken = pdFALSE;
    EXTI->PR = (1u << 13);
    // Z ISR se vzdy vola varianta ...FromISR()
    // (nesmi blokovat!)
    xSemaphoreGiveFromISR(btn_sem, &woken);
    portYIELD_FROM_ISR(woken);
}

void task_sensor(void *arg) {
    for (;;) {
        // Ceka ve stavu BLOCKED (0 % CPU),
        // dokud ISR neda semafor
        if (xSemaphoreTake(btn_sem,
                portMAX_DELAY) == pdTRUE) {
            if (xSemaphoreTake(i2c_mutex,
                pdMS_TO_TICKS(100)) == pdTRUE) {
                uint16_t val;
                val = i2c_read_sensor();
                // vzdy uvolnit mutex!
                xSemaphoreGive(i2c_mutex);
                update_display(val);
            }
        }
    }
}
```

Předání z ISR variantou `...FromISR()` a přepnutí přes `portYIELD_FROM_ISR` podle [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=65), ochrana sdílené sběrnice mutexem podle [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=50). Kombinace obou je *[vlastní návrh]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174), [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[1, s. 177]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=182), [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=28), [[10, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=50), [[10, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=53), [[10, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=54), [[10, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=62), [[10, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=65), [[10, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=72), [[10, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=76)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
