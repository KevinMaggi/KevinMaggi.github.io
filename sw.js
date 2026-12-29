---
# Front matter so that Jekyll fills in the version of each build
layout: null
sitemap: false
---
const VERSION = '{{ site.time | date: "%s" }}';
const CACHE = 'site-' + VERSION;
const CDN_CACHE = 'cdn';
const OFFLINE_URL = '{{ "/offline/" | relative_url }}';

const PAGES = [
  '{{ "/" | relative_url }}',
  '{{ "/cv/" | relative_url }}',
  '{{ "/works/" | relative_url }}',
  '{{ "/quotations/" | relative_url }}',
  OFFLINE_URL
];

const ASSETS = [
  {%- assign theme_files = "/assets/css/main.css,/assets/js/main.min.js,/assets/js/lunr/lunr.min.js,/assets/js/lunr/lunr-store.js,/assets/js/lunr/lunr-en.js" | split: "," %}
  {%- for path in theme_files %}
  '{{ path | relative_url }}',
  {%- endfor %}
  '{{ "/assets/js/a11y.js" | relative_url }}?v=' + VERSION,
  '{{ "/site.webmanifest" | relative_url }}',
  '{{ site.logo | relative_url }}',
  '{{ site.author.avatar | relative_url }}'
];

const CDN = [
  '{{ site.fontawesome_css }}',
  '{{ site.fontawesome_css | replace: "css/all.min.css", "webfonts/fa-solid-900.woff2" }}',
  '{{ site.fontawesome_css | replace: "css/all.min.css", "webfonts/fa-brands-400.woff2" }}',
  '{{ site.fontawesome_css | replace: "css/all.min.css", "webfonts/fa-regular-400.woff2" }}',
  '{{ site.bootstrap_css }}',
  '{{ site.academicons_css }}'
];

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    await cache.addAll([...PAGES, ...ASSETS].map((url) => new Request(url, { cache: 'reload' })));
    // a CDN that does not answer must not stop the installation
    const cdn = await caches.open(CDN_CACHE);
    await Promise.allSettled(CDN.map(async (url) => (await cdn.match(url)) || cdn.add(url)));
    // Hidden pages are not listed here, not to advertise them: those already saved on the device are saved again
    const hidden = [];
    for (const name of await caches.keys()) {
      const requests = await (await caches.open(name)).keys();
      hidden.push(...requests.map((r) => r.url).filter((url) => /\/(card|private)\//.test(new URL(url).pathname)));
    }
    await Promise.allSettled(hidden.map((url) => cache.add(new Request(url, { cache: 'reload' }))));
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    // The caches are shared by every site on this domain: leave those of /Squadra-di-Matematica-del-Kope/
    const names = await caches.keys();
    await Promise.all(names
      .filter((name) => name !== CACHE && name !== CDN_CACHE && !name.startsWith('squadra-kope-'))
      .map((name) => caches.delete(name)));
    if (self.registration.navigationPreload) await self.registration.navigationPreload.enable();
    await self.clients.claim();
  })());
});

function save(cacheName, request, response) {
  if (response.status !== 200) return Promise.resolve();
  const copy = response.clone();
  return caches.open(cacheName).then((cache) => cache.put(request, copy));
}

// Pages, styles and scripts: the network first, so that they are up to date, then the cached copy
async function networkFirst(event) {
  try {
    const response = (await event.preloadResponse) || (await fetch(event.request));
    event.waitUntil(save(CACHE, event.request, response));
    return response;
  } catch (error) {
    const page = event.request.mode === 'navigate';
    const cached = await caches.match(event.request, { ignoreSearch: page });
    if (cached) return cached;
    if (page) return caches.match(OFFLINE_URL);
    throw error;
  }
}

// Files whose URL changes when their content does: the cached copy is always good
async function immutable(event, cacheName) {
  const cached = await caches.match(event.request);
  if (cached) return cached;
  const response = await fetch(event.request);
  event.waitUntil(save(cacheName, event.request, response));
  return response;
}

// Answer from the cache and refresh it for next time
async function revalidate(event, cacheName, request) {
  const cached = await caches.match(request);
  const fresh = fetch(request).then(async (response) => {
    await save(cacheName, request, response);
    return response;
  });
  if (!cached) return fresh;
  event.waitUntil(fresh.catch(() => {}));
  return cached;
}

self.addEventListener('fetch', (event) => {
  const { request } = event;
  if (request.method !== 'GET' || request.headers.has('range')) return;
  const url = new URL(request.url);

  if (url.origin === 'https://cdn.jsdelivr.net') {
    event.respondWith(immutable(event, CDN_CACHE));
    return;
  }
  if (url.origin !== self.location.origin) return;
  // documents and interactive material are too big to keep on the device
  if (url.pathname.endsWith('.pdf') || url.pathname.includes('/assets/interactives/')) return;

  if (url.searchParams.has('v')) event.respondWith(immutable(event, CACHE));
  else if (request.mode === 'navigate' || /\.(css|js)$/.test(url.pathname)) event.respondWith(networkFirst(event));
  else event.respondWith(revalidate(event, CACHE, request));
});
