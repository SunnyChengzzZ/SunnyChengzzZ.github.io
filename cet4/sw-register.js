(function () {
  if (!('serviceWorker' in navigator)) return;
  function start() {
    navigator.serviceWorker.register('/cet4/sw.js', { scope: '/cet4/' }).then(function (reg) {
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
