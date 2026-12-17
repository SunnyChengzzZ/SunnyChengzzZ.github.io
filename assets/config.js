// 留言板服务地址（Netlify Functions + Waline）
window.WALINE_SERVER_URL = 'https://sunnycheng-waline.netlify.app/.netlify/functions/comment';

// 「英语四六级」按钮保留原四六级笔记页（含翻译等章节），并在页首加入四级听力入口
(function () {
  function addCetEntry() {
    var view = document.getElementById('cetView');
    if (!view || document.getElementById('cet4EntryCard')) return;
    var host = view.querySelector('.doc-layout') || view;
    var a = document.createElement('a');
    a.id = 'cet4EntryCard';
    a.href = './cet4/index.html';
    a.innerHTML = '<span class="cet4-entry-t">🎧 四级听力真题库</span><span class="cet4-entry-d">2017–2026 · 41 套 · 先模拟，后精听</span><span class="cet4-entry-go">进入 →</span>';
    var css = document.createElement('style');
    css.textContent = '#cet4EntryCard{display:flex;align-items:center;gap:14px;margin:0 0 28px;padding:18px 20px;border:1px solid var(--accent,#7a2a14);border-radius:14px;background:#fffdf7;color:var(--ink,#2a231c);text-decoration:none;box-shadow:0 6px 22px rgba(42,35,28,.06);transition:transform .18s ease,box-shadow .18s ease}#cet4EntryCard:hover{transform:translateY(-2px);box-shadow:0 10px 28px rgba(42,35,28,.12)}.cet4-entry-t{font-weight:600;font-size:17px;white-space:nowrap}.cet4-entry-d{flex:1;font-size:13px;color:var(--muted,#7d6f60)}.cet4-entry-go{font-size:14px;color:var(--accent,#7a2a14);font-weight:600;white-space:nowrap}@media(max-width:640px){#cet4EntryCard{flex-wrap:wrap;gap:6px 12px}.cet4-entry-d{flex-basis:100%;order:3}}';
    document.head.appendChild(css);
    host.insertBefore(a, host.firstChild);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', addCetEntry); else addCetEntry();
})();
