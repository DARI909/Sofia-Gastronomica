const CACHE = 'sofia-v2';
const assets = [
  './', './index.html', './app.js', './catalogo.js', './style.css',
  './manifest.webmanifest', './icon-192.png', './icon-512.png', './osservatorio.json'
];

self.addEventListener('install', event => {
  event.waitUntil(caches.open(CACHE).then(cache => cache.addAll(assets)));
});

self.addEventListener('activate', event => {
  event.waitUntil(caches.keys().then(keys => Promise.all(
    keys.filter(key => key.startsWith('sofia-v') && key !== CACHE).map(key => caches.delete(key))
  )).then(() => self.clients.claim()));
});

self.addEventListener('fetch', event => {
  const request = event.request;
  if (request.method !== 'GET' || !assets.some(path => new URL(path, self.registration.scope).href === request.url)) return;
  event.respondWith((async () => {
    const cache = await caches.open(CACHE);
    try {
      const response = await fetch(request);
      if (response.ok) {
        await cache.put(request, response.clone());
        return response;
      }
    } catch {}
    return (await cache.match(request)) || Response.error();
  })());
});
