// Colora con me — Service Worker per PWA offline
const CACHE = 'colora-v2';

// File sempre presenti
const CORE = [
  './',
  './index.html',
  './manifest.json',
  './assets/icons/icon-192.png',
  './assets/icons/icon-512.png',
  './assets/icons/apple-touch-icon.png'
];

// Disegni opzionali aggiunti nel repository (cartella assets/disegni/)
const OPTIONAL = [
  './assets/disegni/manifest.json',
  ...Array.from({ length: 12 }, (_, i) =>
    ['png', 'jpg', 'jpeg', 'webp', 'svg'].map(ext => `./assets/disegni/${i + 1}.${ext}`)
  ).flat()
];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE).then(async cache => {
      await Promise.all(
        [...CORE, ...OPTIONAL].map(u =>
          cache.add(new Request(u, { cache: 'reload' })).catch(() => null)
        )
      );
      return self.skipWaiting();
    })
  );
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', event => {
  if (event.request.method !== 'GET') return;
  const url = new URL(event.request.url);
  if (url.origin !== location.origin) return;
  // Il file di sincronizzazione va sempre letto dalla rete, mai dalla cache offline
  if (url.pathname.endsWith('/gallery-sync.json')) {
    event.respondWith(fetch(event.request, { cache: 'no-store' }));
    return;
  }

  event.respondWith(
    caches.match(event.request).then(cached => {
      const network = fetch(event.request).then(resp => {
        if (resp && resp.status === 200 && resp.type === 'basic') {
          const clone = resp.clone();
          caches.open(CACHE).then(c => c.put(event.request, clone)).catch(() => null);
        }
        return resp;
      }).catch(() => cached);
      return cached || network;
    })
  );
});
