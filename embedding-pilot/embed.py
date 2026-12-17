"""Kullanim: python embed.py bge-m3|bilge   (kesilirse ayni komutla kaldigi yerden devam eder)"""
import json,sys,os,time,numpy as np,torch
os.environ.setdefault('HF_HUB_OFFLINE','1')
from sentence_transformers import SentenceTransformer
name=sys.argv[1]
CFG={'bge-m3':dict(model='BAAI/bge-m3',dtype=torch.float16,bs=32,trust=False,pp=''),
     'bilge':dict(model='BILGEM-AI/Bilge-embedding-1B',dtype=torch.bfloat16,bs=16,trust=True,pp=' ')}[name]
SH=4096
chunks=[json.loads(l) for l in open('chunks.jsonl',encoding='utf8')]
N=len(chunks)
order=np.argsort([-len(c['text']) for c in chunks],kind='stable')   # uzundan kisaya: padding azalir
d='vec_'+name; os.makedirs(d,exist_ok=True)
log=open('embed_%s.log'%name,'a',encoding='utf8')
def P(*a):
    s=' '.join(str(x) for x in a); print(s,flush=True); log.write(time.strftime('%H:%M:%S ')+s+'\n'); log.flush()
nsh=(N+SH-1)//SH
done=[i for i in range(nsh) if os.path.exists('%s/s%04d.npy'%(d,i))]
P('basla',name,'chunk',N,'shard',nsh,'tamam',len(done))
if len(done)<nsh:
    m=SentenceTransformer(CFG['model'],device='cuda',trust_remote_code=CFG['trust'],model_kwargs=dict(torch_dtype=CFG['dtype']))
    m.max_seq_length=512
    bs=CFG['bs']; t0=time.time(); cnt=0
    for i in range(nsh):
        f='%s/s%04d.npy'%(d,i)
        if os.path.exists(f): continue
        idx=order[i*SH:(i+1)*SH]; txt=[CFG['pp']+chunks[j]['text'] for j in idx]
        while True:
            try: v=m.encode(txt,batch_size=bs,normalize_embeddings=True,convert_to_numpy=True,show_progress_bar=False); break
            except torch.cuda.OutOfMemoryError:
                torch.cuda.empty_cache(); bs=max(1,bs//2); P('OOM, bs=',bs)
        np.save(f+'.tmp.npy',v.astype(np.float16)); os.replace(f+'.tmp.npy',f)
        cnt+=len(idx); el=time.time()-t0; left=N-sum(1 for k in range(nsh) if os.path.exists('%s/s%04d.npy'%(d,k)))*SH
        P('shard %d/%d | %.1f chunk/sn | gecen %.0f dk | kalan ~%.0f dk | vram %.1fGB'%(i+1,nsh,cnt/el,el/60,max(left,0)/(cnt/el)/60,torch.cuda.max_memory_allocated()/2**30))
    P('encode suresi (bu calistirma) sn:',round(time.time()-t0))
# birlestir
V=np.concatenate([np.load('%s/s%04d.npy'%(d,i)) for i in range(nsh)])
out=np.zeros_like(V); out[order]=V
np.save('vec_%s.npy'%name,out); P('bitti',out.shape)
