(function () {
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
    navigator.serviceWorker.register('/ELSH/cet6/sw.js', { scope: '/ELSH/cet6/' }).then(function (reg) {
      try { reg.update(); } catch (e) {}
      function kick() {
        var worker = reg.active || navigator.serviceWorker.controller;
        if (worker) worker.postMessage({ type: 'CET6_PRECACHE' });
      }
      if (reg.active) kick();
      navigator.serviceWorker.ready.then(kick);
    }).catch(function () {});
  }
  if (document.readyState === 'complete') start();
  else window.addEventListener('load', start, { once: true });
})();
