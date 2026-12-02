# Cvičení 8: RTOS – úlohy, plánování, přepínání kontextu a synchronizace

## Procvičovací otázky – Lab 08

### 1. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Rozdíl mezi `SysTick` a `PendSV` při přepínání kontextu na ARM Cortex-M
- **`SysTick`** tvoří pravidelný tik plánovače a rozhoduje *„kdy“* se má přepnout úloha (nastaví požadavek `PENDSVSET`).
- **`PendSV`** má **nejnižší prioritu** ze všech přerušení a provádí vlastní přepnutí kontextu (*„jak“*: uloží `R4`–`R11` na `PSP` staré úlohy, přepne `PSP` na novou úlohu a obnoví její `R4`–`R11`), aby nikdy neblokovalo hardwarová přerušení s vyšší prioritou.

*Zdroje:* [Prezentace 9, s. 42](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=42) · [Skripta, kap. 9.6, str. 178](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183)

### 2. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Rozdíl mezi mutexem, semaforem a frontou a co je *inverze priority*?
- **Mutex:** Vzájemné vyloučení, má *vlastníka*, podporuje dědění priority (*priority inheritance*).
- **Semafor:** Nemá vlastníka, slouží k signalizaci (binární, např. z ISR do úlohy) nebo správě $N$ zdrojů (čítací).
- **Fronta (*queue*):** Bezpečný přenos dat mezi úlohami/ISR.
- **Inverze priority:** Vysokoprioritní úloha H čeká na mutex držený nízkoprioritní L a mezitím je L preemptována středněprioritní M (klasika: Mars Pathfinder 1997). Řešení: *priority inheritance* (L dočasně zdědí prioritu H).

*Zdroje:* [Prezentace 9, s. 50 & 53](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=50) · [Skripta, kap. 9.5, str. 173–175](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178)

### 3. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Kritérium plánovatelnosti RMS (*Rate-Monotonic Scheduling*)
RMS přiřazuje staticky vyšší prioritu úloze s kratší periodou $T_i$. Pro $n$ nezávislých periodických úloh s $D_i = T_i$ platí dostatečná podmínka utilizace:

$$U = \sum_{i=1}^{n} \frac{C_i}{T_i} \le n\left(2^{1/n} - 1\right) \xrightarrow{n \to \infty} \ln 2 \approx 0{,}693$$

(Nutná podmínka je vždy $U \le 1$.)

*Zdroje:* [Prezentace 9, s. 27](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=27) · [Skripta, kap. 9.3, str. 169–170](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174)

### 4. <span style="color:#d93025;font-weight:700">AI</span> (3 b – Praktická úloha) Odložené zpracování z ISR do RTOS úlohy + ochrana $\text{I}^2\text{C}$ mutexem
```c
SemaphoreHandle_t btn_sem;
SemaphoreHandle_t i2c_mutex;

void EXTI15_10_IRQHandler(void) {
    BaseType_t woken = pdFALSE;
    EXTI->PR = (1u << 13);
    // Z ISR se vzdy vola varianta ...FromISR() (nesmi blokovat!)
    xSemaphoreGiveFromISR(btn_sem, &woken);
    portYIELD_FROM_ISR(woken);
}

void task_sensor(void *arg) {
    for (;;) {
        // Ceka ve stavu BLOCKED (0 % CPU), dokud ISR neda semafor
        if (xSemaphoreTake(btn_sem, portMAX_DELAY) == pdTRUE) {
            if (xSemaphoreTake(i2c_mutex, pdMS_TO_TICKS(100)) == pdTRUE) {
                uint16_t val = i2c_read_sensor();
                xSemaphoreGive(i2c_mutex); // vzdy uvolnit mutex!
                update_display(val);
            }
        }
    }
}
```

*Zdroje:* [Prezentace 9, s. 57](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=57) · [Skripta, kap. 9.5, str. 174–175](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179)
