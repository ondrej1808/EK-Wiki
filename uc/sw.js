/* Service worker appky EK Učení. Platí jen pro složku uc/, zbytek wiki neovlivňuje. */
const SKLAD = 'ek-uc-v1';
const KOSTRA = ['./', 'app.css', 'app.js', 'manifest.webmanifest', 'ikona-192.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(SKLAD).then(c => c.addAll(KOSTRA)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(k => Promise.all(k.filter(n => n.startsWith('ek-uc-') && n !== SKLAD).map(n => caches.delete(n))))
    .then(() => self.clients.claim()));
});

/**
 * Stáhne požadavek ze sítě a úspěšnou odpověď uloží.
 * @param {Request} req požadavek
 * @returns {Promise<Response>} odpověď sítě; při výpadku vyhodí chybu
 */
async function zeSite(req) {
  const r = await fetch(req);
  if (r.ok && r.status === 200) (await caches.open(SKLAD)).put(req, r.clone());
  return r;
}

/**
 * Nejdřív síť (nejvýš 4 s), při výpadku uložená kopie. Pro appku a otázky, aby byly čerstvé.
 * @param {Request} req požadavek
 * @returns {Promise<Response>} odpověď
 */
async function nejdrivSit(req) {
  const sit = zeSite(req);
  sit.catch(() => {});
  const limit = new Promise(ok => setTimeout(ok, 4000));
  try { const r = await Promise.race([sit, limit]); if (r) return r; } catch (e) { /* bez sítě */ }
  return (await caches.match(req, { ignoreSearch: true })) || sit;
}

self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET') return;
  const obrazek = u.origin === location.origin && /\.(svg|png|jpe?g|gif|webp)$/i.test(u.pathname);
  if (u.host === 'cdn.jsdelivr.net') {
    e.respondWith(caches.match(e.request).then(r => r || zeSite(e.request)));
  } else if (obrazek) {
    // Uložený obrázek hned, na pozadí se obnoví.
    const nove = zeSite(e.request);
    nove.catch(() => {});
    e.waitUntil(nove.catch(() => {}));
    e.respondWith(caches.match(e.request).then(r => r || nove));
  } else if (u.origin === location.origin) {
    e.respondWith(nejdrivSit(e.request));
  }
});
