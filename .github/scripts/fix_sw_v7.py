# -*- coding: utf-8 -*-
# 1) sw.js: bump cache to v7, use network-first for HTML so updates appear on first load, and never intercept sw files
p = 'cet4/sw.js'
s = open(p, encoding='utf-8').read()
s = s.replace("const CACHE = 'cet4-pages-v6';", "const CACHE = 'cet4-pages-v7';", 1)
old_fetch = '''self.addEventListener('fetch', function (event) {
  if (event.request.method !== 'GET') return;
  const url = new URL(event.request.url);
  if (url.origin !== self.location.origin) return;
  if (url.pathname.indexOf('/cet4/') !== 0) return;
  if (/\\.(mp3|wav|m4a|ogg)$/i.test(url.pathname)) return;

  event.respondWith((async function () {
    const cache = await caches.open(CACHE);
    const key = cacheKey(event.request.url);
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
});'''
new_fetch = '''self.addEventListener('fetch', function (event) {
  if (event.request.method !== 'GET') return;
  const url = new URL(event.request.url);
  if (url.origin !== self.location.origin) return;
  if (url.pathname.indexOf('/cet4/') !== 0) return;
  if (/\\.(mp3|wav|m4a|ogg)$/i.test(url.pathname)) return;
  if (url.pathname === '/cet4/sw.js' || url.pathname === '/cet4/sw-register.js') return;

  event.respondWith((async function () {
    const cache = await caches.open(CACHE);
    const key = cacheKey(event.request.url);
    const isDoc = event.request.mode === 'navigate' || /\\.html$/i.test(url.pathname) || url.pathname === '/cet4/' || url.pathname === '/cet4';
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
});'''
assert old_fetch in s, 'fetch block not found'
s = s.replace(old_fetch, new_fetch, 1)
open(p, 'w', encoding='utf-8', newline='').write(s)

# 2) sw-register.js: reload once when a new service worker takes control
r = '''(function () {
  if (!('serviceWorker' in navigator)) return;
  var reloading = false;
  if (navigator.serviceWorker.controller) {
    navigator.serviceWorker.addEventListener('controllerchange', function () {
      if (reloading) return;
      reloading = true;
      location.reload();
    });
  }
  function start() {
    navigator.serviceWorker.register('/cet4/sw.js', { scope: '/cet4/' }).then(function (reg) {
      try { reg.update(); } catch (e) {}
      function kick() {
        var worker = reg.active || navigator.serviceWorker.controller;
        if (worker) worker.postMessage({ type: 'CET4_PRECACHE' });
      }
      if (reg.active) kick();
      navigator.serviceWorker.ready.then(kick);
    }).catch(function () {});
  }
  if (document.readyState === 'complete') start();
  else window.addEventListener('load', start, { once: true });
})();
'''
open('cet4/sw-register.js', 'w', encoding='utf-8', newline='').write(r)
print('sw v7 and auto-reload register updated')
