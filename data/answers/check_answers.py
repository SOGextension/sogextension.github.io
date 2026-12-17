# Checks every short answer against the KJV, BSB and WEB text. Run: python3 data/answers/check_answers.py --write
import json, re, os, sys
D='/home/user/sog-web/'
def flat(t): return ''.join(x if isinstance(x,str) else (' ' if x[1]&16 else x[0]) for x in t)
def load(tr):
    base=D+('data/' if tr=='kjv' else f'data/tr/{tr}/'); out={}
    for f in os.listdir(base+'books'):
        bk=json.load(open(base+'books/'+f)); code=f[:-5]
        for ch in bk['chapters']:
            for v in ch['verses']: out[(code,ch['n'],v['v'])]=re.sub(r'\s+',' ',flat(v['t']).replace('¶','')).strip()
            if ch.get('title') and ch['verses']: out[(code,ch['n'],1)]=flat(ch['title'])+' '+out[(code,ch['n'],1)]
    return out
T={t:load(t) for t in ('kjv','bsb','web')}
norm=lambda s:' '+re.sub(r'\s+',' ',re.sub(r'[^a-z0-9 ]+',' ',s.lower().replace('’',"'").replace("'",''))).strip()+' '
def keys(r):
    c,ch,vs=r.split('.'); a,b=(list(map(int,vs.split('-')))+[None])[:2]
    return [(c,int(ch),v) for v in range(a,(b or a)+1)]
STOP=set('a an the and of his her then mostly near from yes no about to god by through with into of'.split())
out=[]; fails=0
for n,line in enumerate(open(D+'data/answers/answers_src.txt'),1):
    line=line.strip()
    if not line or line.startswith('#'): continue
    parts=[x.strip() for x in line.split('|')]; q,a,refs,must=parts[:4]; alt=[x.strip() for x in parts[4].split(';')] if len(parts)>4 and parts[4] else []
    R=refs.split(','); problems=[]
    for r in R:
        for k in keys(r):
            if k not in T['kjv']: problems.append('no verse '+r)
    texts={t:norm(' '.join(T[t].get(k,'') for r in R for k in keys(r))) for t in T}
    for m in must.split(','):
        alts=[norm(x) for x in m.split('/')]
        if not any(al.strip() and (' '+al.strip()+' ' in tx or al.strip() in tx) for al in alts for tx in texts.values()):
            problems.append('missing "'+m+'"')
    # the answer's own key words must be in the verses too (names, places, things)
    aw=[w for w in norm(re.sub(r'\(.*?\)','',a)).split() if w not in STOP and not w.isdigit()]
    nums=set('one two three five seven ten twelve twenty thirty forty fifty seventy hundred thousand six eight ninety fourteen'.split())
    miss=[w for w in aw if w not in nums and not any(w in tx or w.rstrip('s') in tx or w.replace('man','men') in tx for tx in texts.values())]
    if miss: problems.append('answer word not in verses: '+' '.join(miss))
    if problems: fails+=1; print(f'{n}: {q} -> {a} :: '+'; '.join(problems))
    e={'q':q,'a':a,'r':R}
    if alt: e['alt']=alt
    out.append(e)
print('entries',len(out),'with problems',fails)
if fails==0 and '--write' in sys.argv:
    json.dump(out,open(D+'data/answers/answers.json','w'),ensure_ascii=False,separators=(',',':')); print('written')
