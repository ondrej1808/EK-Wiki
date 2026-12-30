/* Skryté vtipy: klik na sigmu nebo na chlor v obrázku otevře písničku. Schválně beze změny vzhledu a kurzoru. */
(function () {
  const CIL = 'https://open.spotify.com/track/3vxAEiFGsoRxouayl21AYU';
  // Chlor v obrázku k EPL ot. 39: [vlevo, nahoře, vpravo, dole] jako zlomky obrázku.
  // Čísla vypisuje MAG/epl/otazky_latex/obrazky_elektronegativita.py, po překreslení je přepiš.
  const CHLOR = 'https://open.spotify.com/track/23OXdR7YuUBVWh5hSnYJau';
  const CHLOR_PLOCHY = [
    [0.635, 0.079, 0.684, 0.140],
    [0.835, 0.349, 0.947, 0.499],
    [0.817, 0.738, 0.980, 0.950],
  ];
  const SIGMA = /^[σςΣ]$/;

  /**
   * Zjistí, jestli je přesně pod kliknutím znak sigma (ve vzorci KaTeX i v běžném textu).
   * @param {MouseEvent} e událost kliknutí
   * @returns {boolean} true, když uživatel trefil sigmu
   */
  function jeSigma(e) {
    if (!e.detail) return false; // klik z klávesnice
    const el = document.elementFromPoint(e.clientX, e.clientY) || e.target; // karta v EK Učení si klik přebírá
    if (!el || !el.closest || el.closest('a, button, input, textarea, select, summary')) return false;
    // Ve vzorci se hledá podle polohy v celém vzorci: KaTeX přes zlomky pokládá prázdnou vrstvu.
    const vzorec = el.closest('.katex');
    const uzly = [];
    if (vzorec) {
      const w = document.createTreeWalker(vzorec.querySelector('.katex-html') || vzorec, NodeFilter.SHOW_TEXT);
      while (w.nextNode()) uzly.push(w.currentNode);
    } else {
      uzly.push(...[...el.childNodes].filter(u => u.nodeType === Node.TEXT_NODE));
    }
    for (const uzel of uzly) {
      for (let i = 0; i < uzel.data.length; i++) {
        if (!SIGMA.test(uzel.data[i])) continue;
        const r = document.createRange();
        r.setStart(uzel, i);
        r.setEnd(uzel, i + 1);
        for (const o of r.getClientRects()) {
          if (e.clientX >= o.left && e.clientX <= o.right && e.clientY >= o.top && e.clientY <= o.bottom) return true;
        }
      }
    }
    return false;
  }

  /**
   * Zjistí, jestli uživatel klikl na chlor v obrázku elektronegativity.
   * @param {MouseEvent} e událost kliknutí
   * @returns {boolean} true, když bod leží v některé z ploch CHLOR_PLOCHY
   */
  function jeChlor(e) {
    if (!e.detail) return false;
    const pod = document.elementFromPoint(e.clientX, e.clientY);
    const img = pod && (pod.closest('img') || pod.querySelector(':scope > img'));
    if (!img || !/\/elektronegativita\.svg([?#]|$)/.test(img.src)) return false;
    const o = img.getBoundingClientRect();
    const x = (e.clientX - o.left) / o.width, y = (e.clientY - o.top) / o.height;
    return CHLOR_PLOCHY.some(p => x >= p[0] && y >= p[1] && x <= p[2] && y <= p[3]);
  }

  document.addEventListener('click', e => {
    const cil = jeSigma(e) ? CIL : jeChlor(e) ? CHLOR : '';
    if (!cil) return;
    if (String(window.getSelection())) return; // označování textu ke kopírování neruší
    e.preventDefault();
    e.stopPropagation();
    window.open(cil, '_blank', 'noopener');
  }, true);
})();
