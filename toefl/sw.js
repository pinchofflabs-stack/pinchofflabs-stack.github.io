/* 토플 스터디 2026 service worker */
const V = 'v2';
const CORE = 'core-' + V, STATIC = 'static-v1';
const PRECACHE = ['./', 'index.html', 'bank.json', 'manifest.webmanifest', 'icons/icon-192.png', 'icons/icon-512.png', 'icons/apple-touch-icon.png'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CORE).then(c => c.addAll(PRECACHE)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('core-') && k !== CORE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const u = new URL(req.url);
  if (u.origin !== self.location.origin) return;
  const p = u.pathname;
  if (p.includes('/models/')) return; // the speech model caches itself
  if (p.includes('/lectures/') && p.endsWith('.mp4')) return; // videos stream from the network (range requests)
  if (/\/(audio|lib|icons|lectures)\//.test(p)) {
    // cache-first for large static files
    e.respondWith(caches.open(STATIC).then(async c => {
      const hit = await c.match(req);
      if (hit) return hit;
      const r = await fetch(req);
      if (r.ok) c.put(req, r.clone());
      return r;
    }));
    return;
  }
  // network-first for the page and question bank, so updates arrive; cache as offline fallback
  e.respondWith(fetch(req).then(r => {
    if (r.ok) { const cl = r.clone(); caches.open(CORE).then(c => c.put(req, cl)); }
    return r;
  }).catch(() => caches.match(req, { ignoreSearch: true }).then(r => r || caches.match('index.html'))));
});
