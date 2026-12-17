import json,os,random,re,requests,concurrent.futures as cf,collections
import chunk
random.seed(2026)
R=chunk.run()
by=collections.defaultdict(list)
for x in R: by[x['did']].append(x)
dizin={json.loads(l)['basvuru_no']:json.loads(l) for l in open(chunk.B+'dizin.jsonl')}
eligible=[d for d,v in by.items() if sum(1 for c in v if c['sec']=='İNCELEME VE GEREKÇE')>=3 and any(c['sec']=='OLAY VE OLGULAR' for c in v) and any(c['sec']=='BAŞVURUNUN KONUSU' for c in v)]
print('uygun karar',len(eligible))
random.shuffle(eligible)
plan=['olay']*200+['hukuki']*170+['keyword']*130
random.shuffle(plan)
KEY=os.environ['ANTHROPIC_API_KEY']
P={'olay':"""Aşağıda Anayasa Mahkemesi bireysel başvuru kararından bir özet var. Bir avukatın emsal karar ararken arama kutusuna yazacağı TEK bir Türkçe arama sorgusu yaz: olayın somut özünü (hangi kurum/mahkeme türü, ne yaşandı, hangi hak) kendi cümlelerinle, KISA ve doğal (12-30 kelime) anlat. Metindeki cümleleri kopyalama; ad, başvuru numarası, kesin tarih ve tutar yazma. Sadece sorguyu yaz.

METİN:
{t}""",
'hukuki':"""Aşağıda Anayasa Mahkemesi bireysel başvuru kararının gerekçe bölümünden bir kısım var. Bir avukatın emsal karar ararken yazacağı, bu kısmın ele aldığı HUKUKİ MESELEYİ soran TEK bir Türkçe arama sorgusu yaz (soru ya da ifade, 8-25 kelime). Metindeki cümleleri kopyalama; isim, başvuru numarası, tarih, tutar yazma; meselenin özgün yönünü sor. Sadece sorguyu yaz.

METİN:
{t}""",
'keyword':"""Aşağıda Anayasa Mahkemesi bireysel başvuru kararından bir kısım var. Bir avukatın emsal karar ararken arama kutusuna yazacağı KISA anahtar kelime tarzı TEK bir Türkçe sorgu yaz (3-7 kelime, örnek tarz: "makul süre aşımı tutukluluk", "kamulaştırmasız el atma bedel"). Metinden cümle kopyalama; isim, numara, tarih yazma. Sadece sorguyu yaz.

METİN:
{t}"""}
def ask(p):
    for _ in range(4):
        r=requests.post('https://api.anthropic.com/v1/messages',headers={'x-api-key':KEY,'anthropic-version':'2023-06-01'},json={'model':'claude-haiku-4-5','max_tokens':200,'messages':[{'role':'user','content':p}]},timeout=60)
        if r.status_code==200:
            j=r.json(); return j['content'][0]['text'].strip(),j['usage']
    return None,None
def job(i):
    d=eligible[i]; typ=plan[i]; v=by[d]
    if typ=='olay': t=' '.join(c['text'] for c in v if c['sec'] in('BAŞVURUNUN KONUSU','OLAY VE OLGULAR'))[:2800]
    else:
        g=[c for c in v if c['sec']=='İNCELEME VE GEREKÇE']; c=random.Random(i).choice(g[len(g)//4:] or g)
        t=c['text'][:2400]
    q,u=ask(P[typ].format(t=t))
    if q: q=re.sub(r'^#+[^\n]*\n+','',q).strip().strip('"').replace('\n',' ')
    return dict(qid=i,type=typ,query=q,rel=d),u
with cf.ThreadPoolExecutor(8) as ex: res=list(ex.map(job,range(500)))
qs=[r for r,u in res if r['query']]
tin=sum(u['input_tokens'] for r,u in res if u);tout=sum(u['output_tokens'] for r,u in res if u)
print(len(qs),tin,tout,'maliyet~$',round(tin/1e6+tout/1e6*5,2))
with open('queries500.jsonl','w',encoding='utf8') as f:
    for q in qs: f.write(json.dumps(q,ensure_ascii=False)+'\n')
