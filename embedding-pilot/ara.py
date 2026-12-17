"""Arama araci: iki modeli yan yana gosterir (karar duzeyinde, chunk max-sim).
  python ara.py "sorgu metni"          -> tek sorgu
  python ara.py                        -> etkilesimli (bos satir = cikis)
  python ara.py -k 5 "sorgu"           -> ilk 5
Not: embedding calismasi surerken GPU doludur; o durumda otomatik CPU kullanir (daha yavas ama calisir)."""
import json,sys,os,argparse,numpy as np,torch
os.environ.setdefault('HF_HUB_OFFLINE','1'); os.environ.setdefault('PYTHONIOENCODING','utf-8')
try: sys.stdout.reconfigure(encoding='utf-8')
except Exception: pass
from sentence_transformers import SentenceTransformer
ap=argparse.ArgumentParser(); ap.add_argument('query',nargs='*'); ap.add_argument('-k',type=int,default=10); ap.add_argument('--cpu',action='store_true')
a=ap.parse_args()
H=os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
free=torch.cuda.mem_get_info()[0]/2**30 if torch.cuda.is_available() else 0
dev='cpu' if a.cpu or free<4.5 else 'cuda'
print('cihaz:',dev,'(bos VRAM %.1f GB)'%free)
QP="Yönerge: Bir soru verildiğinde, soruyu yanıtlayan pasajları getirin\nSorgu: "
CFG={'bge-m3':dict(model='BAAI/bge-m3',trust=False,qp=''),'bilge':dict(model='BILGEM-AI/Bilge-embedding-1B',trust=True,qp=QP)}
chunks=[json.loads(l) for l in open('chunks.jsonl',encoding='utf8')]
dids=sorted({c['did'] for c in chunks}); di={d:i for i,d in enumerate(dids)}
cd=np.array([di[c['did']] for c in chunks])
meta={}
for l in open('veri/dizin.jsonl',encoding='utf8'):
    d=json.loads(l); meta[d['basvuru_no']]=d
M={}
for n,c in CFG.items():
    print('yukleniyor',n,'...',flush=True)
    dt=torch.bfloat16 if n=='bilge' else torch.float16
    if dev=='cpu': dt=torch.float32
    m=SentenceTransformer(c['model'],device=dev,trust_remote_code=c['trust'],model_kwargs=dict(torch_dtype=dt)); m.max_seq_length=512
    V=torch.from_numpy(np.load('vec_%s.npy'%n)).to(dev if dev=='cuda' else 'cpu')
    V=V if dev=='cuda' else V.float()
    M[n]=(m,V,c['qp'])
def top(n,q,k):
    m,V,qp=M[n]; e=m.encode([qp+q],normalize_embeddings=True,convert_to_tensor=True).to(V.dtype)
    s=(V@e[0]).float().cpu().numpy()
    best={}
    for i in np.argsort(-s)[:k*40]:
        d=chunks[i]['did']
        if d not in best: best[d]=(float(s[i]),i)
        if len(best)>=k: break
    return list(best.items())
def show(q):
    R={n:top(n,q,a.k) for n in M}
    for n in M:
        print('\n=== %s ==='%n)
        for r,(d,(sc,i)) in enumerate(R[n],1):
            x=meta.get(d,{}); c=chunks[i]
            print('%2d. %s (%s, %s) %.3f | %s'%(r,d,x.get('year','?'),x.get('sonuc','?'),sc,'; '.join(x.get('haklar',[])[:2])))
            print('      [%s] %s...'%(c['sec'],c['text'][:170].replace('\n',' ')))
    a_=[d for d,_ in R['bge-m3']]; b_=[d for d,_ in R['bilge']]
    print('\nOrtak karar sayisi (ilk %d): %d'%(a.k,len(set(a_)&set(b_))))
if a.query: show(' '.join(a.query))
else:
    while True:
        q=input('\nsorgu> ').strip()
        if not q: break
        show(q)
