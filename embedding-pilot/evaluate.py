import json,sys,os,time,numpy as np,torch,collections
os.environ.setdefault('HF_HUB_OFFLINE','1')
from sentence_transformers import SentenceTransformer
QP="Yönerge: Bir soru verildiğinde, soruyu yanıtlayan pasajları getirin\nSorgu: "
CFG={'bge-m3':dict(model='BAAI/bge-m3',dtype=torch.float16,trust=False,qp=''),
     'bilge':dict(model='BILGEM-AI/Bilge-embedding-1B',dtype=torch.bfloat16,trust=True,qp=QP)}
chunks=[json.loads(l) for l in open('chunks.jsonl',encoding='utf8')]
dids=sorted({c['did'] for c in chunks}); di={d:i for i,d in enumerate(dids)}
cd=torch.tensor([di[c['did']] for c in chunks],device='cuda')
qs=[json.loads(l) for l in open('queries500.jsonl',encoding='utf8')]
qs=[q for q in qs if q['rel'] in di]
types=['olay','hukuki','keyword']
out={'n_chunks':len(chunks),'n_decisions':len(dids),'n_queries':len(qs)}
only=sys.argv[1:] or list(CFG)
for name,c in CFG.items():
    if name not in only: continue
    V=torch.from_numpy(np.load('vec_%s.npy'%name)).cuda()
    m=SentenceTransformer(c['model'],device='cuda',trust_remote_code=c['trust'],model_kwargs=dict(torch_dtype=c['dtype'])); m.max_seq_length=512
    t=time.time(); Q=m.encode([c['qp']+q['query'] for q in qs],batch_size=32,normalize_embeddings=True,convert_to_tensor=True).to(torch.float16); torch.cuda.synchronize(); tq=time.time()-t
    del m; torch.cuda.empty_cache()
    t=time.time(); ranks=[]
    for i in range(0,len(qs),50):
        S=Q[i:i+50]@V.T                                   # (b, chunks)
        D=torch.full((S.shape[0],len(dids)),-2.0,device='cuda',dtype=torch.float16)
        D.scatter_reduce_(1,cd.expand(S.shape[0],-1),S,'amax')   # karar duzeyinde max-sim
        for j in range(S.shape[0]):
            q=qs[i+j]; tr=D[j,di[q['rel']]]; ranks.append(int((D[j]>tr).sum())+1)
    torch.cuda.synchronize(); ts=time.time()-t
    ranks=np.array(ranks); res={'dim':int(V.shape[1]),'query_encode_sn':round(tq,2),'arama_sn_toplam':round(ts,2)}
    def met(mask):
        r=ranks[mask]; return {'n':int(mask.sum()),'R@1':round(float((r<=1).mean()),4),'R@5':round(float((r<=5).mean()),4),'R@10':round(float((r<=10).mean()),4),'MRR@10':round(float(np.where(r<=10,1/r,0).mean()),4)}
    tp=np.array([q['type'] for q in qs]); res['tumu']=met(np.ones(len(qs),bool))
    for t_ in types: res[t_]=met(tp==t_)
    out[name]=res; np.save('ranks_%s.npy'%name,ranks); print(name,json.dumps(res,ensure_ascii=False),flush=True)
    del V; torch.cuda.empty_cache()
fn='sonuc_pilot.json'
old=json.load(open(fn)) if os.path.exists(fn) else {}
old.update(out); json.dump(old,open(fn,'w'),indent=1,ensure_ascii=False)
