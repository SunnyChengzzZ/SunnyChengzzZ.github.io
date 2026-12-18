import os,re
BASE=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
CET4=os.path.join(BASE,'cet4')
p=os.path.join(CET4,'index.html')
s=open(p,encoding='utf-8').read()
n0=len(re.findall(r'<div class="cs">',s))
s=re.sub(r'<div class="cs">[^<]*</div>','',s)
assert '<div class="cs">' not in s, 'cs row left'
# tighten card spacing now that subtitle is gone
s=s.replace('.card{background:var(--paper);border:1px solid var(--line);border-radius:12px;padding:14px 14px 12px;display:flex;flex-direction:column;gap:6px;min-height:122px}',
            '.card{background:var(--paper);border:1px solid var(--line);border-radius:12px;padding:16px 14px 12px;display:flex;flex-direction:column;gap:8px;min-height:96px;justify-content:space-between}')
open(p,'w',encoding='utf-8').write(s)
print('removed subtitle rows',n0)
swp=os.path.join(CET4,'sw.js')
sw=open(swp,encoding='utf-8').read()
msw=re.search(r'cet4-pages-v(\d+)',sw)
assert msw
if int(msw.group(1))<12:
    sw=re.sub(r'cet4-pages-v\d+','cet4-pages-v12',sw,count=1)
    open(swp,'w',encoding='utf-8').write(sw)
    print('sw bumped to v12')
else:
    print('sw already',msw.group(0))
