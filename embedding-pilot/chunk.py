import json,re,sys,statistics,collections
import os
B=os.environ.get('AYM_DIR','./')
SKIP={'BAŞVURU SÜRECİ','HÜKÜM'}   # usulî boilerplate
def clean(s):
    s=re.sub(r'\\(.)',r'\1',s); s=re.sub(r'[*]','',s); s=re.sub(r'[ \t]+',' ',s); return s.strip()
def norm_head(h):
    h=re.sub(r'^[IVX]+\.\s*','',h).strip().upper()
    for k,v in [('OLAYLAR VE OLGULAR','OLAY VE OLGULAR'),('İNCELENME VE GEREKÇE','İNCELEME VE GEREKÇE'),('DEĞERLENDİRME','İNCELEME VE GEREKÇE'),('BAŞVURUNUN ÖZETİ','BAŞVURUNUN KONUSU')]:
        if h==k: return v
    return h
def chunks_of(text,target,overlap):
    # paragraflara bol, hedef karakterde paketle, sonraki chunk son paragrafi (<=overlap) tekrar eder
    paras=[p for p in re.split(r'\n\s*\n',text) if p.strip()]
    out=[];cur=[];n=0
    for p in paras:
        p=clean(p)
        if not p: continue
        while len(p)>target*1.4:   # cok uzun paragraf
            cut=p.rfind(' ',0,target); cut=cut if cut>target//2 else target
            if cur: out.append(' '.join(cur));cur=[];n=0
            out.append(p[:cut]); p=p[max(cut-overlap,0):] if len(p)-cut>0 else ''
            p=p.strip()
        if not p: continue
        if n+len(p)>target and cur:
            out.append(' '.join(cur))
            last=cur[-1]; cur=[last] if len(last)<=overlap else []; n=sum(map(len,cur))
        cur.append(p); n+=len(p)+1
    if cur: out.append(' '.join(cur))
    return out
def run(target=2200,overlap=250,cap=40,hukuk_cap=2):
    rows=[json.loads(l) for l in open(B+'dizin.jsonl')]
    res=[]
    for r in rows:
        t=open(B+r['path'],encoding='utf8').read()
        if t.startswith('---'): t=t.split('\n---\n',1)[1]
        parts=re.split(r'^## ',t,flags=re.M)
        secs=[(norm_head(p.partition('\n')[0]),p.partition('\n')[2]) for p in parts[1:]]
        k=0
        for h,body in secs:
            if h in SKIP or not body.strip(): continue
            cs=[c for c in chunks_of(body,target,overlap) if len(c)>=120]
            if h=='İLGİLİ HUKUK': cs=cs[:hukuk_cap]
            for c in cs:
                if k>=cap: break
                res.append(dict(cid=len(res),did=r['basvuru_no'],sec=h,text=c)); k+=1
    return res
if __name__=='__main__':
    res=run()
    with open('chunks.jsonl','w',encoding='utf8') as f:
        for x in res: f.write(json.dumps(x,ensure_ascii=False)+'\n')
    print(len(res),len(set(x['did'] for x in res)),statistics.mean(len(x['text']) for x in res))
    print(collections.Counter(x['sec'] for x in res).most_common(8))
