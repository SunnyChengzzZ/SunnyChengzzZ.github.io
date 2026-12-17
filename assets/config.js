// 留言板服务地址（Netlify Functions + Waline）
window.WALINE_SERVER_URL = 'https://sunnycheng-waline.netlify.app/.netlify/functions/comment';

// 首页「英语四六级」按钮：直接进入四级听力真题库
(function () {
  document.addEventListener('click', function (e) {
    var t = e.target && e.target.closest ? e.target.closest('[data-go="cet"]') : null;
    if (!t) return;
    e.preventDefault();
    e.stopPropagation();
    location.href = './cet4/index.html';
  }, true);
  if (location.hash === '#cet') location.replace('./cet4/index.html');
})();
