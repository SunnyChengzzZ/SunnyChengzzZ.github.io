import os,re,json,sys
BASE=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
CET4=os.path.join(BASE,'cet4')
import base64,gzip
DATA_B64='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'
raw=json.loads(gzip.decompress(base64.b64decode(DATA_B64)).decode('utf-8'))
pgmap={k:[ [[int(x) for x in g.split(',')] for g in ps.split('|')] for ps in arr] for k,arr in raw.items()}

NEW_CSS='''.para{display:grid;grid-template-columns:52px 1fr;gap:11px;padding:9px 10px 10px;border-radius:10px;transition:background .15s}
.para:hover{background:rgba(38,34,31,.03)}
.para.on{background:rgba(158,58,32,.05);box-shadow:inset 2px 0 0 rgba(158,58,32,.45)}
.para .t{font-size:10.5px;color:var(--faint);font-variant-numeric:tabular-nums;padding-top:4px}
.para .en{font-family:Georgia,"Times New Roman","Songti SC",serif;font-size:15.5px;line-height:1.68;letter-spacing:.01em}
.para .zh{font-size:12.5px;line-height:1.68;color:var(--muted);margin-top:4px}
.para.q .en{color:var(--muted)}
.sent{display:inline;cursor:pointer;padding:1px 2px;margin:0 -2px;border-radius:4px;-webkit-box-decoration-break:clone;box-decoration-break:clone;transition:background .12s}
.sent:hover{background:rgba(38,34,31,.07)}
.sent.on{background:rgba(158,58,32,.13);box-shadow:inset 0 -1.5px 0 rgba(158,58,32,.35)}
.para .zsent{cursor:pointer;border-radius:3px;transition:color .12s,background .12s}
.para .zsent.on{color:#7a2a14;font-weight:600;background:rgba(158,58,32,.08)}
body.hide-zh .para .zh{display:none}'''

NEW_JS='''  /* 逐段（按说话人 / 停顿分段，句内可点击定位） */
  const sBox = document.getElementById('sents');
  sBox.innerHTML = '';
  if (p.label) {
    const hd = document.createElement('div');
    hd.className = 'p-title';
    hd.textContent = p.label;
    sBox.appendChild(hd);
  }
  const pg = (p.pg && p.pg.length) ? p.pg : p.sents.map((_, i) => [i]);
  pg.forEach(grp => {
    const first = grp[0], fs = p.sents[first];
    const para = document.createElement('div');
    para.className = 'para';
    const enBox = document.createElement('div');
    enBox.className = 'en';
    const zhBox = document.createElement('div');
    zhBox.className = 'zh';
    let firstEn = '';
    grp.forEach((si, k) => {
      const s = p.sents[si];
      const gi = ALL.findIndex(x => x.pi === no-1 && x.si === si);
      let en = s.en, zh = s.zh || '';
      if (si === 0) {
        en = en.replace(/^(?:News\\s*Report|Conversation|Passage)\\s*(?:One|Two|Three|Four|[1-4])\\s*[\\.:：\\-]?\\s*/i, '');
        zh = zh.replace(/^(?:新闻(?:报道)?|对话|短文|篇章)\\s*[一二三四1234]?\\s*[：:]\\s*/, '');
      }
      if (k === 0) firstEn = en.replace(/<[^>]+>/g, '');
      const es = document.createElement('span');
      es.className = 'sent';
      es.dataset.i = gi;
      es.title = tmm(s.t);
      es.innerHTML = en;
      const zs = document.createElement('span');
      zs.className = 'zsent';
      zs.dataset.i = gi;
      zs.innerHTML = zh;
      const go = () => { cur = gi; seekTo(gi, true); };
      es.addEventListener('click', go);
      zs.addEventListener('click', go);
      enBox.appendChild(es);
      enBox.appendChild(document.createTextNode(' '));
      zhBox.appendChild(zs);
    });
    if (/^Question\\s*\\d+/i.test(firstEn)) para.className = 'para q';
    const tEl = document.createElement('div');
    tEl.className = 't';
    tEl.textContent = tmm(fs.t);
    para.appendChild(tEl);
    const body = document.createElement('div');
    body.appendChild(enBox);
    body.appendChild(zhBox);
    para.appendChild(body);
    sBox.appendChild(para);
  });'''

NEW_PAINT='''function paint(allowScroll){
  document.querySelectorAll('.sent.on,.zsent.on,.para.on').forEach(r => r.classList.remove('on'));
  const hit = document.querySelector('.sent[data-i="' + cur + '"]') || document.querySelector('.sent');
  if (hit) {
    hit.classList.add('on');
    const zh = document.querySelector('.zsent[data-i="' + cur + '"]');
    if (zh) zh.classList.add('on');
    const para = hit.closest('.para');
    if (para) para.classList.add('on');
    if (allowScroll) {
      const rect = hit.getBoundingClientRect();
      if (rect.top < 190 || rect.bottom > window.innerHeight - 40) {
        hit.scrollIntoView({block:'center', behavior:'smooth'});
      }
    }
  }
}'''

changed=[]
for key in sorted(os.listdir(CET4)):
    fp=os.path.join(CET4,key,'listening.html')
    if not os.path.exists(fp): continue
    s=open(fp,encoding='utf-8').read()
    m=re.search(r'const D = (\{.*?\});\n',s,re.S)
    if not m:
        print('skip redirect/noD',key); continue
    D=json.loads(m.group(1))
    if key not in pgmap:
        print('NO PG MAP',key); continue
    for pi,p in enumerate(D['passages']):
        g=pgmap[key][pi]
        # ensure coverage
        flat=[i for gr in g for i in gr]
        assert flat==list(range(len(p['sents']))), (key,pi)
        p['pg']=g
    newD='const D = '+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';\n'
    s=s[:m.start()]+newD+s[m.end():]
    # CSS main block
    css_re=re.compile(r'\.sent\{display:grid;grid-template-columns:52px 1fr;gap:11px;padding:8px 10px;border-radius:8px;cursor:pointer\}.*?body\.hide-zh \.sent \.zh\{display:none\}',re.S)
    s,n1=css_re.subn(NEW_CSS,s,count=1)
    assert n1==1,(key,'css')
    # JS buildSeg block
    js_re=re.compile(r"  /\* 逐句 \*/\n  const sBox = document\.getElementById\('sents'\);.*?\n  /\* 进度条标出本段 \*/",re.S)
    def jsrepl(mo):
        block=mo.group(0)
        block=block.replace("  /* 逐句 */", NEW_JS, 1)
        # remove old build code between NEW_JS and progress marker: we replaced only first line; easier rebuild
        return NEW_JS+"\n\n  /* 进度条标出本段 */"
    s,n2=js_re.subn(jsrepl,s,count=1)
    assert n2==1,(key,'js')
    # paint function
    paint_re=re.compile(r"function paint\(allowScroll\)\{.*?\n\}",re.S)
    s,n3=paint_re.subn(NEW_PAINT,s,count=1)
    assert n3==1,(key,'paint')
    # media queries
    s=s.replace('.sent .en{font-size:15px}','.para .en{font-size:15px}')
    s=s.replace('.sent{grid-template-columns:44px 1fr;gap:8px}','.para{grid-template-columns:44px 1fr;gap:8px;padding:8px 8px 9px}')
    # make sure no leftover .sent grid CSS or old build markers
    assert '.sent{display:grid' not in s, (key,'leftover css')
    assert "row.className = 'sent'" not in s, (key,'leftover js')
    open(fp,'w',encoding='utf-8').write(s)
    changed.append(key)
print('patched',len(changed),changed[:3],changed[-3:])
assert len(changed)==38, ('expected 38 listening pages, got',len(changed))
swp=os.path.join(CET4,'sw.js')
sw=open(swp,encoding='utf-8').read()
msw=re.search(r"cet4-pages-v(\d+)",sw)
assert msw, 'unexpected sw cache version'
if int(msw.group(1)) < 10:
    sw=re.sub(r"cet4-pages-v\d+","cet4-pages-v10",sw,count=1)
    open(swp,'w',encoding='utf-8').write(sw)
    print('sw bumped to v10')
else:
    print('sw already v'+msw.group(1))
