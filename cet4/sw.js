/* CET4 Service Worker: 预缓存页面（不缓存音频），重复访问秒开 + 后台静默更新 */
const CACHE = 'cet4-pages-v20';
const PRECACHE = [
  "/ELSH/cet4/index.html",
  "/ELSH/cet4/2017-06-1/exam.html",
  "/ELSH/cet4/2017-06-1/listening.html",
  "/ELSH/cet4/2017-06-2/exam.html",
  "/ELSH/cet4/2017-06-2/listening.html",
  "/ELSH/cet4/2017-12-1/exam.html",
  "/ELSH/cet4/2017-12-1/listening.html",
  "/ELSH/cet4/2017-12-2/exam.html",
  "/ELSH/cet4/2017-12-2/listening.html",
  "/ELSH/cet4/2018-06-1/exam.html",
  "/ELSH/cet4/2018-06-1/listening.html",
  "/ELSH/cet4/2018-06-2/exam.html",
  "/ELSH/cet4/2018-06-2/listening.html",
  "/ELSH/cet4/2018-12-1/exam.html",
  "/ELSH/cet4/2018-12-1/listening.html",
  "/ELSH/cet4/2018-12-2/exam.html",
  "/ELSH/cet4/2018-12-2/listening.html",
  "/ELSH/cet4/2019-06-1/exam.html",
  "/ELSH/cet4/2019-06-1/listening.html",
  "/ELSH/cet4/2019-06-2/exam.html",
  "/ELSH/cet4/2019-06-2/listening.html",
  "/ELSH/cet4/2019-12-1/exam.html",
  "/ELSH/cet4/2019-12-1/listening.html",
  "/ELSH/cet4/2019-12-2/exam.html",
  "/ELSH/cet4/2019-12-2/listening.html",
  "/ELSH/cet4/2020-07/exam.html",
  "/ELSH/cet4/2020-07/listening.html",
  "/ELSH/cet4/2020-09-1/exam.html",
  "/ELSH/cet4/2020-09-1/listening.html",
  "/ELSH/cet4/2020-12-1/exam.html",
  "/ELSH/cet4/2020-12-1/listening.html",
  "/ELSH/cet4/2020-12-2/exam.html",
  "/ELSH/cet4/2020-12-2/listening.html",
  "/ELSH/cet4/2021-06-1/exam.html",
  "/ELSH/cet4/2021-06-1/listening.html",
  "/ELSH/cet4/2021-06-2/exam.html",
  "/ELSH/cet4/2021-06-2/listening.html",
  "/ELSH/cet4/2021-12-1/exam.html",
  "/ELSH/cet4/2021-12-1/listening.html",
  "/ELSH/cet4/2021-12-2/exam.html",
  "/ELSH/cet4/2021-12-2/listening.html",
  "/ELSH/cet4/2022-06-1/exam.html",
  "/ELSH/cet4/2022-06-1/listening.html",
  "/ELSH/cet4/2022-09-1/exam.html",
  "/ELSH/cet4/2022-09-1/listening.html",
  "/ELSH/cet4/2022-12-1/exam.html",
  "/ELSH/cet4/2022-12-1/listening.html",
  "/ELSH/cet4/2022-12-2/exam.html",
  "/ELSH/cet4/2022-12-2/listening.html",
  "/ELSH/cet4/2023-06-1/exam.html",
  "/ELSH/cet4/2023-06-1/listening.html",
  "/ELSH/cet4/2023-06-2/exam.html",
  "/ELSH/cet4/2023-06-2/listening.html",
  "/ELSH/cet4/2023-12-1/exam.html",
  "/ELSH/cet4/2023-12-1/listening.html",
  "/ELSH/cet4/2023-12-2/exam.html",
  "/ELSH/cet4/2023-12-2/listening.html",
  "/ELSH/cet4/2024-06-1/exam.html",
  "/ELSH/cet4/2024-06-1/listening.html",
  "/ELSH/cet4/2024-06-2/exam.html",
  "/ELSH/cet4/2024-06-2/listening.html",
  "/ELSH/cet4/2024-12-1/exam.html",
  "/ELSH/cet4/2024-12-1/listening.html",
  "/ELSH/cet4/2024-12-2/exam.html",
  "/ELSH/cet4/2024-12-2/listening.html",
  "/ELSH/cet4/2025-06-1/exam.html",
  "/ELSH/cet4/2025-06-1/listening.html",
  "/ELSH/cet4/2025-06-2/exam.html",
  "/ELSH/cet4/2025-06-2/listening.html",
  "/ELSH/cet4/2025-12-1/exam.html",
  "/ELSH/cet4/2025-12-1/listening.html",
  "/ELSH/cet4/2025-12-2/exam.html",
  "/ELSH/cet4/2025-12-2/listening.html",
  "/ELSH/cet4/2026-06-1/exam.html",
  "/ELSH/cet4/2026-06-1/listening.html",
  "/ELSH/cet4/2026-06-2/exam.html",
  "/ELSH/cet4/2026-06-2/listening.html"
];
const PRECACHE_ABS = PRECACHE.map(function (u) { return new URL(u, self.location.origin).href; });
let precaching = null;

self.addEventListener('install', function () {
  self.skipWaiting();
});

self.addEventListener('activate', function (event) {
  event.waitUntil((async function () {
    const keys = await caches.keys();
    await Promise.all(keys.filter(function (k) {
      return k.indexOf('cet4-pages-') === 0 && k !== CACHE;
    }).map(function (k) { return caches.delete(k); }));
    await self.clients.claim();
  })());
});

self.addEventListener('message', function (event) {
  if (event.data && event.data.type === 'CET4_PRECACHE') {
    const p = precacheAll();
    if (event.waitUntil) event.waitUntil(p);
  }
});

function precacheAll() {
  if (precaching) return precaching;
  precaching = (async function () {
    const cache = await caches.open(CACHE);
    const queue = PRECACHE_ABS.slice();
    async function worker() {
      while (queue.length) {
        const url = queue.shift();
        try {
          if (await cache.match(url)) continue;
          const resp = await fetch(url);
          if (resp && resp.ok) await cache.put(url, resp.clone());
        } catch (err) {}
      }
    }
    await Promise.all(Array.from({ length: 4 }, worker));
  })();
  precaching.catch(function () {}).then(function () { precaching = null; });
  return precaching;
}

function cacheKey(url) {
  const u = new URL(url, self.location.origin);
  u.hash = '';
  u.search = '';
  if (u.pathname === '/ELSH/cet4' || u.pathname === '/ELSH/cet4/') u.pathname = '/ELSH/cet4/index.html';
  return u.href;
}

self.addEventListener('fetch', function (event) {
  if (event.request.method !== 'GET') return;
  const url = new URL(event.request.url);
  if (url.origin !== self.location.origin) return;
  if (url.pathname.indexOf('/ELSH/cet4/') !== 0) return;
  if (/\.(mp3|wav|m4a|ogg)$/i.test(url.pathname)) return;
  if (url.pathname === '/ELSH/cet4/sw.js' || url.pathname === '/ELSH/cet4/sw-register.js') return;

  event.respondWith((async function () {
    const cache = await caches.open(CACHE);
    const key = cacheKey(event.request.url);
    const isDoc = event.request.mode === 'navigate' || /\.html$/i.test(url.pathname) || url.pathname === '/ELSH/cet4/' || url.pathname === '/ELSH/cet4';
    if (isDoc) {
      try {
        const resp = await fetch(event.request, { cache: 'no-store' });
        if (resp && resp.ok) await cache.put(key, resp.clone());
        return resp;
      } catch (err) {
        const cached = await cache.match(key);
        if (cached) return cached;
        return new Response('离线状态下暂无缓存', { status: 503, headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
      }
    }
    const cached = await cache.match(key);
    const networkP = fetch(event.request).then(async function (resp) {
      if (resp && resp.ok) await cache.put(key, resp.clone());
      return resp;
    }).catch(function () { return null; });
    if (cached) {
      event.waitUntil(networkP);
      return cached;
    }
    const resp = await networkP;
    return resp || new Response('离线状态下暂无缓存', { status: 503, headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
  })());
});
