// 留言板服务地址（Netlify Functions + Waline）
window.WALINE_SERVER_URL = 'https://sunnycheng-waline.netlify.app/.netlify/functions/comment';

// 首页和英语页面：目前只有听力内容
(function () {
  function updateCoverEntry() {
    var btn = document.querySelector('.entry[data-go="cet"]');
    if (!btn) return;
    btn.setAttribute('aria-label', '打开英语四六级听力');
    var title = btn.querySelector('.entry-title');
    if (title) title.textContent = '英语四六级听力';
    var desc = btn.querySelector('.entry-desc');
    if (desc) desc.textContent = '四级 / 六级听力真题，先模拟、后精听';
    var ch = btn.querySelector('.entry-chapters');
    if (ch) ch.textContent = '2017–2026 · 38 套四级 + 38 套六级 · 精听 / 模拟';
    var meta = btn.querySelector('.entry-meta');
    if (meta) meta.textContent = '四级 38 套 · 六级 38 套';
  }

  function setupCetPage() {
    var view = document.getElementById('cetView');
    if (!view) return;

    // 1) 只保留听力章节，隐藏其他章节和底部残留内容
    ['e1', 'e2', 'e4', 'e5', 'e6'].forEach(function (id) {
      var sec = view.querySelector('#' + id);
      if (sec) sec.style.display = 'none';
    });
    Array.prototype.slice.call(view.querySelectorAll('.cta, footer.end')).forEach(function (el) {
      el.style.display = 'none';
    });

    // 2) 侧边目录只保留「听力」，并排在最上面
    var toc = view.querySelector('nav.toc');
    var listenLink = null;
    if (toc) {
      Array.prototype.slice.call(toc.querySelectorAll('a')).forEach(function (a) {
        if (a.getAttribute('href') === '#e3') {
          listenLink = a;
          a.textContent = '听力';
          a.style.display = '';
        } else {
          a.style.display = 'none';
        }
      });
      if (listenLink) toc.insertBefore(listenLink, toc.firstChild);
      if (toc.setActive) toc.setActive('#e3');
      else if (listenLink) listenLink.classList.add('is-active');
    }

    // 3) 首屏文案改成听力页
    var h1 = view.querySelector('header.hero h1');
    if (h1) h1.innerHTML = '英语四六级：<em>听力真题</em>';
    var lede = view.querySelector('header.hero .lede');
    if (lede) lede.textContent = '四级 38 套 + 六级 38 套听力真题，先模拟、后精听；完整听完模拟，才能解锁本套原文。同一场考试多套听力相同的只保留一套。';
    var meta = view.querySelector('header.hero .meta');
    if (meta) meta.innerHTML = '<li>四级 38 套 · 六级 38 套</li><li>2017–2026</li><li>先模拟，后精听</li>';

    // 4) 把四级 / 六级听力入口放到页面最上面（topbar 下方）
    if (!document.getElementById('cet4EntryCard')) {
      var a = document.createElement('a');
      a.id = 'cet4EntryCard';
      a.href = './cet4/index.html';
      a.innerHTML = '<span class="cet4-entry-t">🎧 四级听力真题库</span><span class="cet4-entry-d">2017–2026 · 38 套 · 先模拟，后精听</span><span class="cet4-entry-go">进入 →</span>';
      var css = document.createElement('style');
      css.textContent = '#cet4EntryCard,#cet6EntryCard{display:flex;align-items:center;gap:14px;margin:18px 0 0;padding:18px 20px;border:1px solid var(--accent,#7a2a14);border-radius:14px;background:#fffdf7;color:var(--ink,#2a231c);text-decoration:none;box-shadow:0 6px 22px rgba(42,35,28,.06);transition:transform .18s ease,box-shadow .18s ease;position:relative;z-index:2}#cet4EntryCard:hover,#cet6EntryCard:hover{transform:translateY(-2px);box-shadow:0 10px 28px rgba(42,35,28,.12)}#cet6EntryCard{border-color:#1f4e79;margin-top:12px}#cet6EntryCard .cet4-entry-go{color:#1f4e79}.cet4-entry-t{font-weight:600;font-size:18px;white-space:nowrap}.cet4-entry-d{flex:1;font-size:13px;color:var(--muted,#7d6f60)}.cet4-entry-go{font-size:14px;color:var(--accent,#7a2a14);font-weight:600;white-space:nowrap}@media(max-width:640px){#cet4EntryCard,#cet6EntryCard{flex-wrap:wrap;gap:6px 12px;margin-top:14px;padding:15px 16px}#cet6EntryCard{margin-top:10px}.cet4-entry-d{flex-basis:100%;order:3}.cet4-entry-t{font-size:16px}}';
      document.head.appendChild(css);
      var topbar = view.querySelector('.topbar');
      var layout = view.querySelector('.doc-layout');
      if (topbar && topbar.parentNode === view) topbar.insertAdjacentElement('afterend', a);
      else if (layout && layout.parentNode === view) view.insertBefore(a, layout);
      else view.insertBefore(a, view.firstChild);
    }
    if (!document.getElementById('cet6EntryCard')) {
      var b = document.createElement('a');
      b.id = 'cet6EntryCard';
      b.href = './cet6/index.html';
      b.innerHTML = '<span class="cet4-entry-t">🎧 六级听力真题库</span><span class="cet4-entry-d">2017–2026 · 38 套 · 先模拟，后精听</span><span class="cet4-entry-go">进入 →</span>';
      var c4 = document.getElementById('cet4EntryCard');
      if (c4 && c4.parentNode) c4.insertAdjacentElement('afterend', b);
      else view.insertBefore(b, view.firstChild);
    }
  }

  function init() {
    updateCoverEntry();
    setupCetPage();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();