# -*- coding: utf-8 -*-
"""合并同一场考试听力相同的套题，只保留一套并在目录页标注。"""
import re, json, os, glob

DUP = {
    '2020-09-2': ('2020-09-1', '2020 年 9 月 · 第 1 套'),
    '2022-06-2': ('2022-06-1', '2022 年 6 月 · 第 1 套'),
    '2022-09-2': ('2022-09-1', '2022 年 9 月 · 第 1 套'),
}
ANNOTATIONS = {
    '2017-06-2': ('第 2、3 套听力音频相同，仅保留第 2 套', '2、3套音频相同'),
    '2019-06-2': ('第 2、3 套听力音频相同，仅保留第 2 套', '2、3套音频相同'),
    '2026-06-2': ('第 2、3 套听力音频相同，仅保留第 2 套', '2、3套音频相同'),
    '2020-09-1': ('3 套听力音频相同，仅保留一套', '3套音频相同'),
    '2022-06-1': ('3 套听力音频相同，仅保留一套', '3套音频相同'),
    '2022-09-1': ('3 套听力音频相同，仅保留一套', '3套音频相同'),
}

# 1) 目录页
p = 'cet4/index.html'
s = open(p, encoding='utf-8').read()
old_cs = '.cs em.warn{background:#f6e4d9;color:#8a3b1c}'
new_cs = old_cs + '\n.dup-badge{display:inline-block;font-size:11px;line-height:1.6;padding:1px 7px;border-radius:999px;background:#f6e4d9;color:#8a3b1c;white-space:normal}'
assert old_cs in s and '.dup-badge{' not in s
s = s.replace(old_cs, new_cs, 1)

old_total = '<p>2017 – 2026 · 共 <b>41</b> 套 · 已生成 <b>41</b> 套（带音频） · 先模拟，后精听</p>'
new_total = '<p>2017 – 2026 · 共 <b>38</b> 套 · 已生成 <b>38</b> 套（带音频） · 先模拟，后精听</p>'
assert old_total in s
s = s.replace(old_total, new_total, 1)

assert '<section class="year" data-year="2022"><h2>2022 年 <span>6 套</span></h2>' in s
s = s.replace('<section class="year" data-year="2022"><h2>2022 年 <span>6 套</span></h2>', '<section class="year" data-year="2022"><h2>2022 年 <span>4 套</span></h2>', 1)
assert '<section class="year" data-year="2020"><h2>2020 年 <span>5 套</span></h2>' in s
s = s.replace('<section class="year" data-year="2020"><h2>2020 年 <span>5 套</span></h2>', '<section class="year" data-year="2020"><h2>2020 年 <span>4 套</span></h2>', 1)

for bad in DUP:
    pat = re.compile(r'<article class="card" data-k="[^"]*" data-set="' + re.escape(bad) + r'">.*?</article>')
    ms = pat.findall(s)
    assert len(ms) == 1, (bad, len(ms))
    s = pat.sub('', s, count=1)

for key, (note, keyword) in ANNOTATIONS.items():
    pat = re.compile(r'<article class="card" data-k="([^"]*)" data-set="' + re.escape(key) + r'">(.*?)</article>')
    m = pat.search(s)
    assert m, key + ' card missing'
    block = m.group(0)
    assert 'dup-badge' not in block, key + ' already annotated'
    newblock = block.replace('data-k="' + m.group(1) + '"', 'data-k="' + m.group(1) + ' ' + keyword + '"', 1)
    cs_pat = re.compile(r'(<div class="cs">)(.*?)(</div>)')
    cm = cs_pat.search(newblock)
    assert cm, key + ' cs missing'
    newblock = newblock[:cm.start()] + cm.group(1) + cm.group(2) + '<span class="dup-badge">' + note + '</span>' + cm.group(3) + newblock[cm.end():]
    s = s[:m.start()] + newblock + s[m.end():]

old_rule = '<li>收录近十年大学英语四级真题听力，<b>只保留每年/每次考试的前两套</b>，共 41 套；原始资料中出现的“第三套”全部忽略（听力只有前两套）。</li>'
new_rule = '<li>收录近十年大学英语四级真题听力，共 <b>38</b> 套：同一场考试多套听力音频完全相同的（2020 年 9 月、2022 年 6 月、2022 年 9 月，均为 3 套相同），<b>只保留一套</b>，并在卡片上标注“3 套听力音频相同”；其余场次保留前两套，遇到第 2、3 套听力相同的也会在对应卡片上注明。</li>'
assert old_rule in s
s = s.replace(old_rule, new_rule, 1)
assert s.count('data-set="2022-06-2"') == 0 and s.count('data-set="2022-09-2"') == 0 and s.count('data-set="2020-09-2"') == 0
assert s.count('dup-badge">') == 6
open(p, 'w', encoding='utf-8', newline='').write(s)

# 2) 首页配置脚本中的套数文案
p = 'assets/config.js'
s = open(p, encoding='utf-8').read()
assert s.count('41 套') == 5, s.count('41 套')
s = s.replace('41 套', '38 套')
old_lede = "38 套四级听力真题，先模拟、后精听；完整听完模拟，才能解锁本套原文。"
new_lede = "38 套四级听力真题，先模拟、后精听；完整听完模拟，才能解锁本套原文。同一场考试多套听力相同的只保留一套。"
assert old_lede in s
s = s.replace(old_lede, new_lede, 1)
open(p, 'w', encoding='utf-8', newline='').write(s)

# 3) manifest.json
p = 'cet4/manifest.json'
data = json.load(open(p, encoding='utf-8'))
new_data = []
for it in data:
    if it['key'] in DUP:
        continue
    if it['key'] in ANNOTATIONS:
        it['note'] = ANNOTATIONS[it['key']][0]
    new_data.append(it)
assert len(new_data) == len(data) - 3 == 38, (len(new_data), len(data))
open(p, 'w', encoding='utf-8', newline='').write(json.dumps(new_data, ensure_ascii=False, indent=1) + '\n')

# 4) sw.js 缓存版本和预缓存列表
p = 'cet4/sw.js'
s = open(p, encoding='utf-8').read()
assert "const CACHE = 'cet4-pages-v7';" in s
s = s.replace("const CACHE = 'cet4-pages-v7';", "const CACHE = 'cet4-pages-v8';", 1)
for bad in DUP:
    for mode in ('exam.html', 'listening.html'):
        line = '  "/cet4/%s/%s",\n' % (bad, mode)
        assert s.count(line) == 1, line
        s = s.replace(line, '', 1)
open(p, 'w', encoding='utf-8', newline='').write(s)

# 5) 所有保留页面的切换套题下拉框移除重复项
pages = sorted(glob.glob('cet4/*/listening.html') + glob.glob('cet4/*/exam.html'))
assert len(pages) >= 76, len(pages)
for p in pages:
    key = os.path.basename(os.path.dirname(p))
    if key in DUP:
        continue
    s = open(p, encoding='utf-8').read()
    for bad in DUP:
        pat = re.compile(r'<option value="' + re.escape(bad) + r'"[^>]*>.*?</option>')
        ms = pat.findall(s)
        assert len(ms) == 1, (p, bad, len(ms))
        s = pat.sub('', s, count=1)
    open(p, 'w', encoding='utf-8', newline='').write(s)

# 6) 被合并的重复套题页面改成跳转页
for bad, (good, title) in DUP.items():
    for mode, label in (('listening.html', '精听'), ('exam.html', '模拟')):
        html = '''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>已合并到 {title}</title>
<meta http-equiv="refresh" content="0;url=../{good}/{mode}">
<style>body{{margin:0;padding:40px 20px;background:#f8f5ee;color:#26221f;font-family:-apple-system,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;line-height:1.8;text-align:center}}a{{color:#9e3a20;font-weight:600}}</style>
</head><body>
<p>这一场考试的 3 套听力音频相同，已合并为「{title}」。</p>
<p><a href="../{good}/{mode}">前往 {title}（{label}）→</a></p>
<script>location.replace('../{good}/{mode}' + (location.hash || ''));</script>
</body></html>
'''.format(title=title, good=good, mode=mode, label=label)
        open('cet4/%s/%s' % (bad, mode), 'w', encoding='utf-8', newline='').write(html)

print('dedupe done: 38 sets, 3 duplicate sets redirected, cache v8')
