# -*- coding: utf-8 -*-
import re, json

p = 'cet4/index.html'
s = open(p, encoding='utf-8').read()
keys = ['2017-06-2', '2019-06-2', '2026-06-2']
for k in keys:
    pat = re.compile(r'<article class="card" data-k="([^"]*)" data-set="' + re.escape(k) + r'">(.*?)</article>')
    m = pat.search(s)
    assert m, k + ' card missing'
    block = m.group(0)
    nb = block.replace(' 2、3套音频相同', '')
    nb = nb.replace('<span class="dup-badge">第 2、3 套听力音频相同，仅保留第 2 套</span>', '')
    assert nb != block, k + ' nothing removed'
    s = s[:m.start()] + nb + s[m.end():]

old = '；其余场次保留前两套，遇到第 2、3 套听力相同的也会在对应卡片上注明。'
new = '；其余场次保留前两套。'
assert old in s
s = s.replace(old, new, 1)
assert '第 2、3 套听力音频相同' not in s and '2、3套' not in s
assert s.count('dup-badge">') == 3
open(p, 'w', encoding='utf-8', newline='').write(s)

p = 'cet4/manifest.json'
data = json.load(open(p, encoding='utf-8'))
for it in data:
    if it['key'] in keys:
        it.pop('note', None)
assert len(data) == 38
open(p, 'w', encoding='utf-8', newline='').write(json.dumps(data, ensure_ascii=False, indent=1) + '\n')

p = 'cet4/sw.js'
s = open(p, encoding='utf-8').read()
assert "const CACHE = 'cet4-pages-v8';" in s
s = s.replace("const CACHE = 'cet4-pages-v8';", "const CACHE = 'cet4-pages-v9';", 1)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('removed 2/3-set badges, manifest notes and guide phrase; cache v9')
