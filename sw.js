const prefix = 'repolens-' + self.registration.scope + '-';
const cacheName = prefix + '1.3.0-r2';
const shell = [
  'index.html', 'repolens.html', 'manifest.webmanifest', 'icon-192.png',
  'icon-512.png', 'vendor/chart.umd.js',
  'vendor/plus-jakarta-sans.woff2', 'vendor/jetbrains-mono.woff2'
].map(path => new URL(path, self.registration.scope).href);

self.addEventListener('install', event => {
  event.waitUntil((async () => {
    const cache = await caches.open(cacheName);
    await cache.addAll(shell);
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', event => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter(key => key.startsWith(prefix) && key !== cacheName)
      .map(key => caches.delete(key)));
    await self.clients.claim();
  })());
});

// Keep user roadmaps and arbitrary HTTP manifests out of the app cache.
self.addEventListener('fetch', event => {
  if (event.request.method !== 'GET') return;
  const url = new URL(event.request.url);
  url.search = '';
  url.hash = '';
  const path = url.href === self.registration.scope ? shell[0] : url.href;
  if (!shell.includes(path)) return;
  event.respondWith((async () => {
    const cache = await caches.open(cacheName);
    try {
      const fresh = await fetch(event.request);
      if (fresh.ok) cache.put(path, fresh.clone());
      return fresh;
    } catch {
      return await cache.match(path);
    }
  })());
});
