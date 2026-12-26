'use strict';
/* EK Učení: otázky z kartiček EK Viki po malých dávkách.
   Dávka = seznámení (minuta na otázku) a potom odpověď z hlavy s vlastním hodnocením. */

const PREDMETY = {
  NAIO: { nazev: 'Analogové integrované obvody', sady: ['magistr-naio'], zkousky: ['2027-01-04'] },
  AMP: { nazev: 'Aplikace mikroprocesorů', sady: ['magistr-amp'], zkousky: ['2027-01-05'] },
  EPL: { nazev: 'Elektronika pevných látek', sady: ['magistr-epl-komplet'], zkousky: ['2027-01-05', '2027-01-08'] },
  IASA: { nazev: 'Implementace analogových soustav', sady: ['magistr-iasa-obvody', 'magistr-iasa'], zkousky: ['2027-01-07'] },
  ZETA: { nazev: 'Návrh zakázkové elektroniky', sady: ['magistr-zeta'], zkousky: ['2027-01-08'] },
};
const EPL_PULKA = 43;        // zápočtový test je z první poloviny otázek
const DAVKA = 5;             // otázek v jedné dávce
const OPAKOVANI_MAX = 10;    // karet v jednom opakování
const MINUTA = 60;           // sekund na seznámení s jednou otázkou
const DNU_K_NAUCENI = 3;     // v kolika různých dnech musí karta vyjít
const ODSTUPY = [1, 2, 3];   // dnů do dalšího opakování po 1., 2. a dalším úspěchu
const KLIC = 'ekuc_v1';
/* Výzva podle typu minutové kartičky, viz uc/FORMAT.md. */
const VYZVY = {
  vysvetli: 'Řekni nebo napiš odpověď z hlavy.', nakresli: 'Nakresli to na papír a popiš.',
  vzorec: 'Napiš vzorec a řekni, co znamenají značky.', 'co-kdyz': 'Tipni si výsledek a řekni proč.',
  odhad: 'Odhadni číslo, stačí řád.', postup: 'Vyjmenuj kroky ve správném pořadí.', chyba: 'Najdi chybu a oprav ji.',
};

const app = document.getElementById('app');
const karty = {};            // předmět -> pole karet
const podleId = new Map();
let stav = nactiStav();
let casovac = null;

/**
 * Načte uložený postup.
 * @returns {{karty:Object, hra:?Object}} postup; při chybě nebo prvním spuštění prázdný
 */
function nactiStav() {
  try {
    const s = JSON.parse(localStorage.getItem(KLIC));
    if (s && s.karty) return s;
  } catch (e) { /* poškozený nebo nedostupný zápis */ }
  return { karty: {}, hra: null };
}

/** Uloží postup do prohlížeče. Nic nevrací; bez úložiště appka běží dál, jen si nic nepamatuje. */
function uloz() {
  try { localStorage.setItem(KLIC, JSON.stringify(stav)); } catch (e) { /* bez úložiště */ }
}

/**
 * Místní datum posunuté o počet dnů.
 * @param {number} [plus=0] posun ve dnech
 * @returns {string} datum RRRR-MM-DD
 */
function den(plus = 0) {
  const d = new Date();
  d.setDate(d.getDate() + plus);
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
}

/**
 * Počet dnů od dneška do data.
 * @param {string} datum RRRR-MM-DD
 * @returns {number} celé dny, záporné pro minulost
 */
function zaKolik(datum) {
  return Math.round((new Date(datum + 'T12:00') - new Date(den() + 'T12:00')) / 864e5);
}

/**
 * Stálý klíč karty z textu otázky (FNV-1a), nezávislý na pořadí v sadě.
 * @param {string} t text
 * @returns {string} hash v soustavě 36
 */
function hash(t) {
  let h = 0x811c9dc5;
  for (let i = 0; i < t.length; i++) h = Math.imul(h ^ t.charCodeAt(i), 0x01000193);
  return (h >>> 0).toString(36);
}

/**
 * Nejbližší zkouška, které se karta týká.
 * @param {Object} k karta
 * @returns {string} datum RRRR-MM-DD
 */
function zkouska(k) {
  let z = PREDMETY[k.predmet].zkousky;
  if (k.predmet === 'EPL' && k.cislo > EPL_PULKA) z = z.slice(1);
  return z.find(d => d >= den()) || z[z.length - 1];
}

/**
 * Přidělí karty předmětu do dávek podle tématu; delší téma rozdělí rovnoměrně.
 * @param {Object[]} seznam karty předmětu v původním pořadí
 * @returns {{nazev:string, karty:Object[]}[]} dávky
 */
function davky(seznam) {
  if (seznam.some(k => k.davka)) {
    const ds = new Map();
    for (const k of seznam) ds.set(k.davka, [...(ds.get(k.davka) || []), k]);
    return [...ds].map(([nazev, ks]) => ({ nazev, karty: ks }));
  }
  const temata = new Map();
  for (const k of seznam) {
    if (!temata.has(k.tema)) temata.set(k.tema, []);
    temata.get(k.tema).push(k);
  }
  const vysledek = [];
  for (const [tema, ks] of temata) {
    const n = Math.ceil(ks.length / DAVKA);
    for (let i = 0; i < n; i++) {
      const cast = ks.slice(Math.round(i * ks.length / n), Math.round((i + 1) * ks.length / n));
      const [a, b] = [cast[0].oznaceni, cast[cast.length - 1].oznaceni];
      const nazev = a ? `Otázky ${a.split('–')[0]}–${b.split('–').pop()}` : n > 1 ? `${tema} ${i + 1}/${n}` : tema;
      vysledek.push({ nazev, karty: cast });
    }
  }
  return vysledek;
}

/**
 * Převede minutovou kartičku (uc/FORMAT.md) na vnitřní podobu karty a zapíše ji do `podleId`.
 * @param {string} predmet zkratka předmětu
 * @param {string} davka název dávky
 * @param {Object} m kartička ze souboru uc-<předmět>.json
 * @returns {Object} karta
 */
function minutova(predmet, davka, m) {
  const text = [m.jadro, (m.body || []).map(b => '- ' + b).join('\n'), m.proc && `**Proč:** ${m.proc}`, m.zdroj && `*${m.zdroj}*`];
  const k = {
    id: `${predmet}-${m.id}`, predmet, davka, tema: davka, typ: m.typ, otazka: m.otazka,
    oznaceni: m.zkouska || '', cislo: parseInt(m.zkouska, 10) || 0,
    casti: [{ text: text.slice(0, 2).filter(Boolean).join('\n'), image: m.obrazek }, { title: '', text: text.slice(2).filter(Boolean).join('\n'), image: null, hned: true }],
  };
  podleId.set(k.id, k);
  return k;
}

/** Stáhne sady kartiček z EK Viki a naplní `karty` a `podleId`. Vyhodí chybu, když se některá nenačte. */
async function nactiKarty() {
  await Promise.all(Object.entries(PREDMETY).map(async ([predmet, p]) => {
    const vlastni = await fetch(`../json/uc-${predmet.toLowerCase()}.json`).catch(() => null);
    if (vlastni && vlastni.ok) {
      karty[predmet] = (await vlastni.json()).davky.flatMap(d => d.karty.map(k => minutova(predmet, d.nazev, k)));
      return;
    }
    const sady = await Promise.all(p.sady.map(async s => {
      const r = await fetch(`../json/${s}.json`);
      if (!r.ok) throw new Error(`${s}: ${r.status}`);
      return (await r.json()).questions;
    }));
    karty[predmet] = sady.flat().map(q => {
      const m = q.question.match(/^Otázk[ay]\s+([\d–-]+)\.?\s*:?\s*/);
      const k = {
        id: predmet + '-' + hash(q.question), predmet,
        oznaceni: m ? m[1].replace('-', '–') : '', cislo: m ? parseInt(m[1], 10) : 0,
        otazka: m ? q.question.slice(m[0].length) : q.question,
        tema: (q.subsetPath || [])[1] || predmet,
        casti: q.answer_parts.map(a => ({ ...a, image: a.image && (a.image.src || a.image) })),
      };
      podleId.set(k.id, k);
      return k;
    });
  }));
}

/**
 * Zneškodní HTML v textu.
 * @param {string} t text
 * @returns {string} text bezpečný pro innerHTML
 */
function esc(t) {
  return t.replace(/[&<>"]/g, z => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[z]));
}

/**
 * Převede text karty (vzorce $…$, tučné, kód, odkazy, seznamy) na HTML.
 * @param {string} text zdrojový text
 * @returns {string} HTML
 */
function html(text) {
  const vz = [];
  const uloz = h => `\u0001${vz.push(h) - 1}\u0002`;
  let t = text.replace(/\r/g, '')
    .replace(/`([^`\n]+)`/g, (_, c) => uloz(`<code>${esc(c)}</code>`))
    .replace(/\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g, (cele, blok, radek) => {
      if (!window.katex) return uloz(`<code>${esc(blok || radek)}</code>`);
      const h = katex.renderToString(blok || radek, { displayMode: !!blok, throwOnError: false });
      return uloz(`<span class="vz${blok ? ' blok' : ''}">${h}</span>`);
    });
  t = esc(t)
    .replace(/\[([^\]\n]+)\]\(([^)\s]+)\)/g, (_, popis, url) => {
      const cil = /^https?:/.test(url) ? url : /^[\w./-]+(\.html|\.pdf)?([?#]|$)/.test(url) ? '../' + url : '#';
      return `<a href="${cil}" target="_blank" rel="noopener">${popis}</a>`;
    })
    .replace(/\*\*([^\n]+?)\*\*/g, '<b>$1</b>')
    .replace(/(^|[\s(])\*([^*\n]+)\*(?=[\s).,;:]|$)/g, '$1<i>$2</i>');
  let ven = '', seznam = '';
  for (const r of t.split('\n')) {
    const m = r.match(/^\s*(?:([-•])|(\d+)[.)])\s+(.*)$/);
    const druh = m ? (m[1] ? 'ul' : 'ol') : '';
    if (druh !== seznam) {
      ven += (seznam ? `</${seznam}>` : '') + (druh ? `<${druh}${druh === 'ol' ? ` start="${m[2]}"` : ''}>` : '');
      seznam = druh;
    }
    if (m) ven += `<li>${m[3]}</li>`;
    else if (r.trim()) ven += `<p>${r.replace(/^#+\s*/, '')}</p>`;
  }
  if (seznam) ven += `</${seznam}>`;
  while (/\u0001\d+\u0002/.test(ven)) ven = ven.replace(/\u0001(\d+)\u0002/g, (_, i) => vz[i]);
  return ven;
}

/**
 * HTML jedné části odpovědi (text a obrázek).
 * @param {{text:string, image:?string}} c část
 * @returns {string} HTML
 */
function castHtml(c) {
  const obr = c.image ? `<button class="obr" aria-label="Zvětšit obrázek"><img src="../${esc(c.image)}" alt="Obrázek k odpovědi"></button>` : '';
  return html(c.text || '') + obr;
}

/**
 * HTML celé odpovědi: rychlá odpověď hned, zbytek pod „Vysvětlení“.
 * @param {Object} k karta
 * @returns {string} HTML
 */
function odpovedHtml(k) {
  const [rychla, ...zbytek] = k.casti;
  const hned = zbytek.filter(c => c.hned).map(castHtml).join('');
  const vic = zbytek.filter(c => !c.hned && (c.text || c.image))
    .map(c => (c.title && !/Vysvětlení/.test(c.title) ? `<h3>${html(c.title).replace(/<\/?p>/g, '')}</h3>` : '') + castHtml(c)).join('');
  return `<div class="odpoved">${castHtml(rychla)}${hned}${vic ? `<details><summary>Vysvětlení</summary>${vic}</details>` : ''}</div>`;
}

/**
 * Vykreslí obrazovku a posune ji nahoru.
 * @param {string} obsah HTML
 * @param {boolean} [hra=false] pevná výška přes celý displej
 */
function ukaz(obsah, hra = false) {
  clearInterval(casovac);
  app.className = hra ? 'hra' : '';
  app.innerHTML = obsah;
  if (!hra) scrollTo(0, 0);
}

/**
 * Pověsí obsluhu kliknutí na prvek.
 * @param {string} sel selektor uvnitř appky
 * @param {function(Element)} fn obsluha, dostane prvek
 */
function klik(sel, fn) {
  app.querySelectorAll(sel).forEach(e => { e.onclick = () => fn(e); });
}

/**
 * Spočítá postup v seznamu karet.
 * @param {Object[]} ks karty
 * @returns {{umim:number, videno:number, dnes:Object[]}} naučené, začaté a dnes k opakování
 */
function postup(ks) {
  const s = ks.map(k => [k, stav.karty[k.id]]).filter(x => x[1]);
  return {
    umim: s.filter(x => x[1].dny.length >= DNU_K_NAUCENI).length,
    videno: s.length,
    dnes: s.filter(x => x[1].dalsi <= den()).map(x => x[0]),
  };
}

/** Úvodní obrazovka: rozdělaná dávka a předměty seřazené podle nejbližší zkoušky. */
function obrazovkaDomu() {
  const radky = Object.entries(PREDMETY).map(([zkr, p]) => {
    const dalsi = p.zkousky.find(d => d >= den());
    return { zkr, p, za: dalsi ? zaKolik(dalsi) : Infinity };
  }).sort((a, b) => a.za - b.za).map(({ zkr, p, za }) => {
    const s = postup(karty[zkr]), n = karty[zkr].length;
    const kdy = za === Infinity ? 'po zkoušce' : za === 0 ? 'dnes' : za === 1 ? 'zítra' : `za ${za} ${za < 5 ? 'dny' : 'dnů'}`;
    return `<button class="radek" data-p="${zkr}"><span><b>${zkr}</b><small>${p.nazev}</small>
      <small>${s.dnes.length ? `${s.dnes.length} k opakování, ` : ''}začato ${s.videno}, umíš ${s.umim} z ${n}</small>
      <span class="mira" style="display:block"><i style="width:${s.videno / n * 100}%"></i></span></span><span class="cislo">${kdy}</span></button>`;
  }).join('');
  const h = stav.hra && stav.hra.fronta.every(id => podleId.has(id)) ? stav.hra : null;
  ukaz(`<h1>EK Učení</h1><p class="tlum">Minuta na seznámení, pak odpověď z hlavy.</p>
    ${h ? `<button class="hlavni" id="dal">Pokračovat: ${esc(h.nazev)}</button>` : ''}
    <h2>Předměty</h2>${radky}
    <p class="tlum">Postup se ukládá jen v tomto zařízení. Odpovědi psala AI, sporné si ověř ve <a href="../wiki.html?kap=magistr">wiki</a>.</p>`);
  klik('#dal', () => { location.hash = 'hra'; });
  klik('[data-p]', e => { location.hash = e.dataset.p; });
}

/**
 * Obrazovka předmětu: opakování a seznam dávek.
 * @param {string} zkr zkratka předmětu
 */
function obrazovkaPredmet(zkr) {
  const ds = davky(karty[zkr]), s = postup(karty[zkr]);
  const dalsi = ds.findIndex(d => postup(d.karty).videno < d.karty.length);
  ukaz(`<button class="zpet" id="zpet">‹ Předměty</button><h1>${zkr}</h1><p class="tlum">${PREDMETY[zkr].nazev}</p>
    ${s.dnes.length ? `<button class="hlavni" id="opak">Opakovat (${Math.min(s.dnes.length, OPAKOVANI_MAX)})</button>`
      : dalsi >= 0 ? `<button class="hlavni" id="nova">Další dávka: ${esc(ds[dalsi].nazev)}</button>` : ''}
    <h2>Dávky</h2>${ds.map((d, i) => {
      const p = postup(d.karty);
      return `<button class="radek" data-d="${i}"><span><b>${esc(d.nazev)}</b><small>${p.videno ? `začato ${p.videno}, umíš ${p.umim}` : 'nová'}</small></span><span class="cislo">${d.karty.length} ot.</span></button>`;
    }).join('')}
    <button id="offline">Stáhnout obrázky pro offline</button>`);
  klik('#zpet', () => { location.hash = ''; });
  klik('#opak', () => zacni(zkr, 'Opakování ' + zkr, zamichej(s.dnes).slice(0, OPAKOVANI_MAX), false));
  klik('#nova', () => zacni(zkr, ds[dalsi].nazev, ds[dalsi].karty, true));
  klik('[data-d]', e => { const d = ds[e.dataset.d]; zacni(zkr, d.nazev, d.karty, true); });
  klik('#offline', e => stahni(zkr, e));
}

/**
 * Stáhne všechny obrázky předmětu do mezipaměti service workeru.
 * @param {string} zkr zkratka předmětu
 * @param {HTMLButtonElement} b tlačítko, kde se ukazuje průběh
 */
async function stahni(zkr, b) {
  if (!navigator.serviceWorker || !navigator.serviceWorker.controller) {
    b.textContent = 'Offline režim ještě není připravený, zkus stránku obnovit';
    return;
  }
  const obr = [...new Set(karty[zkr].flatMap(k => k.casti.map(c => c.image).filter(Boolean)))];
  let hotovo = 0, chyby = 0;
  const pracuj = async () => {
    while (obr.length) {
      try { if (!(await fetch('../' + obr.pop())).ok) chyby++; } catch (e) { chyby++; }
      b.textContent = `Staženo ${++hotovo}`;
    }
  };
  await Promise.all([pracuj(), pracuj(), pracuj(), pracuj()]);
  b.textContent = chyby ? `${chyby} obrázků se nestáhlo, zkus to znovu` : `Hotovo, ${hotovo} obrázků je offline`;
}

/**
 * Náhodně zamíchá kopii pole.
 * @param {Array} pole vstup
 * @returns {Array} nové zamíchané pole
 */
function zamichej(pole) {
  const p = [...pole];
  for (let i = p.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [p[i], p[j]] = [p[j], p[i]]; }
  return p;
}

/**
 * Založí dávku a otevře ji.
 * @param {string} predmet zkratka
 * @param {string} nazev název dávky
 * @param {Object[]} ks karty
 * @param {boolean} seznameni true = nejdřív minuta na každou otázku
 */
function zacni(predmet, nazev, ks, seznameni) {
  const ids = ks.map(k => k.id);
  stav.hra = { predmet, nazev, faze: seznameni ? 'seznam' : 'test', i: 0, zbyva: MINUTA, vse: ids, fronta: ids, chyby: [], hotovo: 0, napoprve: 0 };
  uloz();
  if (location.hash === '#hra') hraj(); else location.hash = 'hra';
}

/** Vykreslí rozdělanou dávku podle její fáze; bez dávky se vrátí domů. */
function hraj() {
  const h = stav.hra;
  if (!h || !h.vse.every(id => podleId.has(id))) { location.hash = ''; return; }
  if (h.faze === 'seznam') seznam(h);
  else if (h.faze === 'mezi') predTestem(h);
  else if (h.fronta.length) test(h);
  else konec(h);
}

/**
 * Seznámení: otázka i odpověď, minuta na kartu, po vypršení automaticky dál.
 * @param {Object} h rozdělaná dávka
 */
function seznam(h) {
  const k = podleId.get(h.vse[h.i]);
  let pauza = false;
  ukaz(`<div class="prouzky" aria-hidden="true">${h.vse.map((_, i) => `<i style="--w:${i < h.i ? 100 : 0}%"></i>`).join('')}</div>
    <div class="lista"><button id="ven" aria-label="Ukončit">✕</button><span>Seznam se s otázkou ${h.i + 1} z ${h.vse.length}</span><button id="cas" class="cas" aria-label="Pozastavit čas"></button></div>
    <div class="karta"><div class="obsah">${otazkaHtml(k)}${odpovedHtml(k)}</div></div>
    <div class="tlacitka"><button id="zpatky">Zpět</button><button id="dalsi" class="hlavni">${h.i + 1 < h.vse.length ? 'Další' : 'Jdu si to zkusit'}</button></div>`, true);
  const jdi = o => {
    if (h.i + o < 0) return;
    h.i += o; h.zbyva = MINUTA;
    if (h.i >= h.vse.length) { h.faze = 'mezi'; h.i = 0; }
    uloz(); hraj();
  };
  const prouzek = app.querySelectorAll('.prouzky i')[h.i], cas = app.querySelector('#cas');
  const kresli = () => {
    cas.textContent = pauza ? `▶ ${Math.ceil(h.zbyva)} s` : `${Math.ceil(h.zbyva)} s`;
    prouzek.style.setProperty('--w', (100 - h.zbyva / MINUTA * 100) + '%');
  };
  let posledni = Date.now();
  casovac = setInterval(() => {
    const ted = Date.now(), dt = (ted - posledni) / 1000;
    posledni = ted;
    if (pauza || document.hidden || dt > 2 || !lupa.hidden) return;
    h.zbyva -= dt;
    if (h.zbyva <= 0) jdi(1); else kresli();
  }, 200);
  kresli();
  klik('#cas', () => { pauza = !pauza; kresli(); });
  klik('#ven', ven); klik('#zpatky', () => jdi(-1)); klik('#dalsi', () => jdi(1));
  obrazky();
  tahani(app.querySelector('.karta'), smer => { if (smer > 0 && !h.i) return false; jdi(smer < 0 ? 1 : -1); return true; });
}

/**
 * Předěl mezi seznámením a testem.
 * @param {Object} h rozdělaná dávka
 */
function predTestem(h) {
  ukaz(`<div class="stred"><h1>Teď z hlavy</h1><p class="tlum">Vezmi si papír. Odpověď napiš, nakresli nebo řekni nahlas, teprve pak ji odkryj.</p>
    <button class="hlavni" id="jed">Začít, ${h.vse.length} ot.</button></div>`, true);
  klik('#jed', () => { h.faze = 'test'; h.fronta = zamichej(h.vse); uloz(); hraj(); });
}

/**
 * HTML zadání karty.
 * @param {Object} k karta
 * @returns {string} HTML
 */
function otazkaHtml(k) {
  return `<p class="tlum">${esc(k.predmet)} · ${esc(k.oznaceni ? 'otázka ' + k.oznaceni : k.tema)}</p><div class="otazka">${html(k.otazka)}</div>`;
}

/**
 * Test jedné karty: otázka, odkrytí a hodnocení tlačítkem nebo tažením.
 * @param {Object} h rozdělaná dávka
 */
function test(h) {
  const k = podleId.get(h.fronta[0]);
  const vyzva = VYZVY[k.typ] || VYZVY[/nakresl|načrtn|zobraz|schéma/i.test(k.otazka) ? 'nakresli' : 'vysvetli'];
  ukaz(`<div class="prouzky" aria-hidden="true">${h.vse.map((_, i) => `<i style="--w:${i < h.hotovo ? 100 : 0}%"></i>`).join('')}</div>
    <div class="lista"><button id="ven" aria-label="Ukončit">✕</button><span>Hotovo ${h.hotovo} z ${h.vse.length}</span><span style="min-width:48px"></span></div>
    <div class="karta"><div class="razitko"><span></span></div><div class="obsah">${otazkaHtml(k)}<p class="vyzva">${vyzva}</p></div></div>
    <div class="tlacitka"><button class="hlavni" id="ukaz">Ukázat odpověď</button></div>`, true);
  klik('#ven', ven);
  klik('#ukaz', () => {
    const karta = app.querySelector('.karta');
    karta.querySelector('.vyzva').remove();
    karta.querySelector('.obsah').insertAdjacentHTML('beforeend', odpovedHtml(k));
    app.querySelector('.tlacitka').innerHTML = `<button class="t-ne" data-h="0">Neumím</button><button class="t-pul" data-h="1">Napůl</button><button class="t-ano" data-h="2">Umím</button>`;
    klik('[data-h]', e => ohodnot(h, k, +e.dataset.h));
    obrazky();
    tahani(karta, smer => { ohodnot(h, k, smer > 0 ? 2 : 0); return true; }, true);
  });
}

/**
 * Zapíše hodnocení, naplánuje další opakování a ukáže další kartu.
 * @param {Object} h rozdělaná dávka
 * @param {Object} k karta
 * @param {number} znamka 0 neumím, 1 napůl, 2 umím
 */
function ohodnot(h, k, znamka) {
  const z = stav.karty[k.id] || { dny: [], dalsi: den(1) };
  h.fronta = h.fronta.slice(1);
  if (znamka === 2) {
    h.hotovo++;
    const napoprve = !h.chyby.includes(k.id);
    if (napoprve) {
      h.napoprve++;
      if (!z.dny.includes(den())) z.dny.push(den());
    }
    // Den před zkouškou se karta vrátí vždy; po naučení už jen tehdy.
    const predZk = zaKolik(zkouska(k)) - 1;
    const odstup = !napoprve ? 1 : z.dny.length >= DNU_K_NAUCENI ? Math.max(predZk, 1) : ODSTUPY[z.dny.length - 1];
    z.dalsi = den(predZk >= 1 ? Math.min(odstup, predZk) : 1);
  } else {
    if (!h.chyby.includes(k.id)) h.chyby.push(k.id);
    if (znamka === 0) z.dny = [];
    z.dalsi = den(1);
    h.fronta.splice(znamka ? h.fronta.length : Math.min(3, h.fronta.length), 0, k.id);
  }
  stav.karty[k.id] = z;
  uloz(); hraj();
}

/**
 * Souhrn dávky.
 * @param {Object} h dokončená dávka
 */
function konec(h) {
  const slabe = h.chyby.map(id => podleId.get(id));
  ukaz(`<div style="margin:auto 0"><h1>Dávka hotová</h1><p>Napoprvé z hlavy ${h.napoprve} z ${h.vse.length}.</p>
    ${slabe.length ? `<h2>Zítra se vrátí</h2>${slabe.map(k => `<p>${html(k.otazka).replace(/<\/?p>/g, '')}</p>`).join('')}` : ''}
    <button class="hlavni" id="hotovo" style="width:100%">Hotovo</button></div>`);
  stav.hra = null; uloz();
  klik('#hotovo', () => { location.hash = h.predmet; });
}

/** Odejde z dávky na předmět; rozdělaná dávka zůstane uložená. */
function ven() { uloz(); location.hash = stav.hra ? stav.hra.predmet : ''; }

/**
 * Tažení karty do stran. Svislý posun zůstává prohlížeči.
 * @param {HTMLElement} karta prvek karty
 * @param {function(number):boolean} fn dostane směr −1 vlevo, 1 vpravo; false = kartu vrátit
 * @param {boolean} [hodnoceni=false] ukazovat razítko Umím/Neumím
 */
function tahani(karta, fn, hodnoceni = false) {
  let x0 = null, y0 = 0, dx = 0, tahne = false;
  const raz = karta.querySelector('.razitko');
  const vrat = () => {
    x0 = null; tahne = false; karta.classList.remove('tahne'); karta.classList.add('zpatky');
    karta.style.transform = ''; if (raz) raz.style.opacity = 0;
  };
  karta.onpointerdown = e => {
    // Širokým vzorcem se posouvá, ne hodnotí.
    const v = e.target.closest('.vz');
    if (!e.isPrimary || e.button || (v && v.scrollWidth > v.clientWidth + 1)) return;
    x0 = e.clientX; y0 = e.clientY; dx = 0; karta.classList.remove('zpatky');
  };
  karta.onpointermove = e => {
    if (x0 === null) return;
    dx = e.clientX - x0;
    if (!tahne) {
      if (Math.abs(dx) < 12 || Math.abs(dx) < 1.5 * Math.abs(e.clientY - y0)) return;
      tahne = true; karta.classList.add('tahne'); karta.setPointerCapture(e.pointerId);
    }
    karta.style.transform = `translateX(${dx}px) rotate(${dx / 40}deg)`;
    if (raz && hodnoceni) {
      const s = raz.firstChild;
      s.textContent = dx > 0 ? 'Umím' : 'Neumím';
      s.style.color = dx > 0 ? 'var(--ano)' : 'var(--ne)';
      raz.style.opacity = Math.min(1, Math.abs(dx) / 90);
    }
  };
  karta.onpointercancel = vrat;
  karta.onpointerup = () => {
    if (!tahne) { x0 = null; return; }
    const smer = Math.sign(dx);
    if (Math.abs(dx) < Math.min(110, karta.clientWidth * .3)) { vrat(); return; }
    x0 = null; tahne = false;
    // Po tažení nesmí doběhnout klik na odkaz nebo obrázek pod prstem.
    addEventListener('click', stop, { capture: true, once: true });
    setTimeout(() => removeEventListener('click', stop, { capture: true }), 60);
    karta.classList.add('pryc'); karta.style.transform = `translateX(${smer * 120}%) rotate(${smer * 12}deg)`;
    setTimeout(() => { if (karta.isConnected && fn(smer) === false) { karta.classList.remove('pryc'); vrat(); } }, 200);
  };
}

/**
 * Zastaví jedno kliknutí.
 * @param {Event} e událost
 */
function stop(e) { e.preventDefault(); e.stopPropagation(); }

const lupa = document.getElementById('lupa');
/** Připojí zvětšení ke všem obrázkům na obrazovce. */
function obrazky() {
  klik('.obr', e => {
    lupa.querySelector('img').src = e.querySelector('img').src;
    lupa.classList.remove('velke'); lupa.hidden = false;
    document.getElementById('lupa-zavrit').focus();
  });
}
document.getElementById('lupa-zavrit').onclick = () => { lupa.hidden = true; };
lupa.querySelector('img').onclick = () => lupa.classList.toggle('velke');
addEventListener('keydown', e => { if (e.key === 'Escape') lupa.hidden = true; });

/** Vybere obrazovku podle adresy za #, takže funguje i tlačítko zpět na mobilu. */
function smeruj() {
  lupa.hidden = true;
  const h = location.hash.slice(1);
  if (h === 'hra') hraj(); else if (PREDMETY[h]) obrazovkaPredmet(h); else obrazovkaDomu();
}

addEventListener('hashchange', smeruj);
addEventListener('pagehide', uloz);
nactiKarty().then(smeruj).catch(e => {
  ukaz(`<div class="stred"><p>Otázky se nenačetly. Zkontroluj připojení.</p><p class="tlum">${esc(String(e.message))}</p><button class="hlavni" id="znovu">Zkusit znovu</button></div>`);
  klik('#znovu', () => location.reload());
});
if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(() => { /* appka běží i bez offline */ });
