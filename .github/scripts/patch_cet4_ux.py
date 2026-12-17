# -*- coding: utf-8 -*-
import re, glob, os

# ---------- 1) 四级听力真题库首页：返回上一级 + 移动端布局优化 ----------
p = 'cet4/index.html'
s = open(p, encoding='utf-8').read()
old_link = '<a class="guide-btn" href="https://sunnychengzzz.github.io/" style="text-decoration:none">← 返回主页</a>'
new_link = '<a class="guide-btn" href="../index.html#cet" style="text-decoration:none">← 返回上一级</a>'
assert old_link in s, 'index back link missing'
s = s.replace(old_link, new_link, 1)
old_media = """@media(max-width:640px){
  .wrap{padding-top:26px}
  .hero{padding-top:42px}
  .guide-btn{top:0}
  h1{font-size:28px}
}"""
new_media = """@media(max-width:640px){
  .wrap{padding:24px 16px 48px}
  .hero{padding-top:0;padding-bottom:18px;margin-bottom:14px}
  .hero-actions{position:static;display:flex;flex-wrap:wrap;gap:8px;margin-bottom:14px;justify-content:flex-start}
  .guide-btn{top:0;height:36px;padding:0 14px;font-size:13.5px}
  h1{font-size:28px}
  .hero p{font-size:13.5px}
  .toolbar{gap:8px}
  input#q{flex:1 1 100%;width:100%}
  .grid{grid-template-columns:1fr;gap:10px}
  .card{min-height:0}
  .gmask{padding:12px}
  .gmodal{max-height:88vh;border-radius:14px}
  .ghead{padding:14px 16px}
  .gbody{padding:6px 16px 16px;font-size:13px;line-height:1.75}
  .admin-row input{max-width:none}
}"""
assert old_media in s, 'index mobile media missing'
s = s.replace(old_media, new_media, 1)
assert '返回上一级' in s and '返回主页' not in s
open(p, 'w', encoding='utf-8', newline='').write(s)

# ---------- 2) 精听页：单独提示栏 + 首次进入弹窗（每台设备只弹一次）+ 三端优化 ----------
LISTEN_CSS = """.listen-tip{display:flex;align-items:flex-start;gap:10px;margin:0 0 14px;padding:11px 14px;border:1px solid rgba(158,58,32,.28);border-left:4px solid var(--accent);border-radius:10px;background:rgba(158,58,32,.055);font-size:13px;line-height:1.65;color:#5b453a}
.listen-tip .tip-ico{flex:0 0 auto;width:22px;height:22px;border-radius:50%;background:var(--accent);color:#fffdf8;font-size:13px;font-weight:700;display:inline-flex;align-items:center;justify-content:center;margin-top:1px}
.listen-tip b{color:var(--accent);font-weight:600}
.listen-modal{position:fixed;inset:0;z-index:100;background:rgba(38,34,31,.5);-webkit-backdrop-filter:blur(2px);backdrop-filter:blur(2px);display:flex;align-items:center;justify-content:center;padding:20px}
.listen-modal[hidden]{display:none}
.listen-modal-card{width:100%;max-width:400px;background:#fffdf8;border:1px solid var(--line);border-radius:16px;padding:24px 22px 20px;box-shadow:0 20px 50px rgba(38,34,31,.25)}
.listen-modal-ico{width:38px;height:38px;border-radius:50%;background:rgba(158,58,32,.12);color:var(--accent);display:flex;align-items:center;justify-content:center;font-size:20px;font-weight:700;margin-bottom:10px}
.listen-modal-card h2{margin:0 0 10px;font-size:18px;color:var(--ink)}
.listen-modal-card p{margin:0;font-size:14px;line-height:1.8;color:var(--muted)}
.listen-modal-card p b{color:var(--accent);font-weight:600}
.listen-modal-actions{display:flex;justify-content:flex-end;margin-top:18px}
.listen-modal-actions .btn{height:38px;padding:0 22px;font-size:13.5px}
body.modal-open{overflow:hidden}
"""
LISTEN_MOBILE_CSS = """@media(max-width:640px){
  .top{flex-wrap:wrap;gap:10px}
  .top h1{width:100%}
  .side{width:100%;flex-direction:row;flex-wrap:wrap;align-items:center;gap:8px 10px}
  .top-actions{flex-wrap:nowrap}
  .score{margin-left:auto}
  .setnav{width:100%;margin-top:0}
  .setjump{width:100%;max-width:100%;height:34px;font-size:13px}
  .listen-tip{font-size:12.5px;padding:10px 12px;margin-bottom:12px;border-radius:9px;gap:8px}
  .listen-tip .tip-ico{width:20px;height:20px;font-size:12px}
  .listen-modal{padding:16px}
  .listen-modal-card{padding:22px 18px 18px;border-radius:14px}
  .listen-modal-card h2{font-size:17px}
  .listen-modal-card p{font-size:13.5px;line-height:1.75}
  .listen-modal-actions .btn{width:100%;height:40px}
}"""
LISTEN_MODAL_HTML = """<div class="listen-modal" id="listenNotice" hidden role="dialog" aria-modal="true" aria-labelledby="listenNoticeTitle">
  <div class="listen-modal-card">
    <div class="listen-modal-ico" aria-hidden="true">!</div>
    <h2 id="listenNoticeTitle">精听提醒</h2>
    <p>精听模式会<b>直接从文段开头开始朗读</b>，没有留给你读题或反应的时间。宝子自己注意一下，先看好题目再开始。</p>
    <div class="listen-modal-actions"><button type="button" class="btn primary" id="listenNoticeOk">知道了</button></div>
  </div>
</div>"""
LISTEN_MODAL_JS = """<script>
(function(){
  var modal = document.getElementById('listenNotice');
  if (!modal) return;
  var KEY = 'cet4_listen_notice_seen_v1';
  var seen = false;
  try { seen = localStorage.getItem(KEY) === '1'; } catch(e) {}
  if (seen) return;
  modal.hidden = false;
  document.body.classList.add('modal-open');
  function close(){
    try { localStorage.setItem(KEY, '1'); } catch(e) {}
    modal.hidden = true;
    document.body.classList.remove('modal-open');
  }
  var ok = document.getElementById('listenNoticeOk');
  if (ok) { ok.addEventListener('click', close); ok.focus(); }
  modal.addEventListener('click', function(e){ if (e.target === modal) close(); });
  document.addEventListener('keydown', function(e){ if (!modal.hidden && e.key === 'Escape') close(); });
})();
</script>"""

listen_files = sorted(glob.glob('cet4/*/listening.html'))
assert len(listen_files) == 41, len(listen_files)
for p in listen_files:
    s = open(p, encoding='utf-8').read()
    marker = '/* ---------- 窄屏：单栏 ---------- */'
    assert marker in s and '.listen-tip{' not in s, p + ' css marker'
    s = s.replace(marker, LISTEN_CSS + marker, 1)
    old_grid = '@media(max-width:740px){\n  .grid{grid-template-columns:1fr;gap:26px}\n}'
    new_grid = '@media(max-width:900px){\n  .tabs{flex-wrap:wrap;overflow-x:visible}\n  .grid{grid-template-columns:1fr;gap:26px}\n}'
    assert old_grid in s, p + ' grid 740'
    s = s.replace(old_grid, new_grid, 1)
    old640 = '@media(max-width:640px){.top{flex-wrap:wrap}.side{align-items:flex-start}.setjump{max-width:170px}}'
    assert old640 in s, p + ' mobile 640'
    s = s.replace(old640, LISTEN_MOBILE_CSS, 1)
    old_nav = '  </div>\n\n  <nav class="tabs" id="tabs"></nav>'
    tip = '  <div class="listen-tip" role="note"><span class="tip-ico" aria-hidden="true">!</span><span><b>精听提醒：</b>精听会直接从文段开头开始朗读，没有留给你读题和反应的时间，宝子自己注意一下，先看好题目再开始。</span></div>\n\n  <nav class="tabs" id="tabs"></nav>'
    assert s.count(old_nav) == 1, p + ' nav marker'
    s = s.replace(old_nav, '  </div>\n\n' + tip, 1)
    old_scripts = '\n<script>\nconst D'
    assert s.count(old_scripts) == 1, p + ' script marker'
    s = s.replace(old_scripts, '\n' + LISTEN_MODAL_HTML + '\n<script>\nconst D', 1)
    old_kd = "  if (e.target.tagName === 'INPUT') return;"
    new_kd = "  if (document.body.classList.contains('modal-open') || e.target.tagName === 'INPUT') return;"
    assert s.count(old_kd) == 1, p + ' keydown guard'
    s = s.replace(old_kd, new_kd, 1)
    swtag = '<script src="/cet4/sw-register.js" defer></script>'
    assert s.count(swtag) == 1, p + ' sw tag'
    s = s.replace(swtag, LISTEN_MODAL_JS + '\n' + swtag, 1)
    assert s.count('id="listenNotice"') == 1 and s.count('class="listen-tip"') == 1 and s.count('cet4_listen_notice_seen_v1') == 1
    open(p, 'w', encoding='utf-8', newline='').write(s)

# ---------- 3) 模拟页：移动端 / iPad / 桌面端优化 ----------
EXAM_MOBILE_CSS = """@media(max-width:640px){
  .top{flex-wrap:wrap;gap:10px}
  .top h1{width:100%}
  .side{width:100%;flex-direction:row;flex-wrap:wrap;align-items:center;gap:8px 10px}
  .top-actions{flex-wrap:nowrap}
  .score{margin-left:auto}
  .setnav{width:100%;margin-top:0}
  .setjump{width:100%;max-width:100%;height:34px;font-size:13px}
}"""
exam_files = sorted(glob.glob('cet4/*/exam.html'))
assert len(exam_files) == 41, len(exam_files)
for p in exam_files:
    s = open(p, encoding='utf-8').read()
    old640 = '@media(max-width:640px){.top{flex-wrap:wrap}.side{align-items:flex-start}.setjump{max-width:170px}}'
    assert old640 in s, p + ' exam mobile 640'
    s = s.replace(old640, EXAM_MOBILE_CSS, 1)
    old_sb = '  border-top:1px solid var(--line);padding:10px 0;\n}'
    new_sb = '  border-top:1px solid var(--line);padding:10px 0 calc(10px + env(safe-area-inset-bottom));\n}'
    assert old_sb in s, p + ' submitbar'
    s = s.replace(old_sb, new_sb, 1)
    open(p, 'w', encoding='utf-8', newline='').write(s)

# ---------- 4) 缓存版本升级，确保新页面立即生效 ----------
p = 'cet4/sw.js'
s = open(p, encoding='utf-8').read()
assert "const CACHE = 'cet4-pages-v5';" in s, 'cache v5 missing'
s = s.replace("const CACHE = 'cet4-pages-v5';", "const CACHE = 'cet4-pages-v6';", 1)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('updated index, 41 listening pages, 41 exam pages; cache v6')
