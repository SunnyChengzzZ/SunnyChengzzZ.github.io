import os,re,json
BASE=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
CET4=os.path.join(BASE,'cet4')

p=os.path.join(CET4,'index.html')
s=open(p,encoding='utf-8').read()
n0=s.count('套听力音频相同')
s=re.sub(r'<span class="dup-badge">[^<]*</span>','',s)
s=s.replace(' 3套音频相同','')
s=re.sub(r'\.dup-badge\{[^}]*\}\n','',s)
s=s.replace('（2020 年 9 月、2022 年 6 月、2022 年 9 月，均为 3 套相同），<b>只保留一套</b>，并在卡片上标注“3 套听力音频相同”；',
            '（2020 年 9 月、2022 年 6 月、2022 年 9 月），<b>只保留一套</b>；')
assert '套听力音频相同' not in s, 'index still has badge text'
open(p,'w',encoding='utf-8').write(s)
print('index cleaned, prior hits',n0)

mp=os.path.join(CET4,'manifest.json')
m=json.load(open(mp,encoding='utf-8'))
c=0
for it in m:
    if 'note' in it:
        del it['note']; c+=1
json.dump(m,open(mp,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('manifest notes removed',c,'entries',len(m))

swp=os.path.join(CET4,'sw.js')
sw=open(swp,encoding='utf-8').read()
msw=re.search(r'cet4-pages-v(\d+)',sw)
assert msw
if int(msw.group(1))<11:
    sw=re.sub(r'cet4-pages-v\d+','cet4-pages-v11',sw,count=1)
    open(swp,'w',encoding='utf-8').write(sw)
    print('sw bumped to v11')
else:
    print('sw already',msw.group(0))
