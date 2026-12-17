<div align="center">

# ⚖️ AYM Bireysel Başvuru Kararları

**Anayasa Mahkemesi bireysel başvuru kararlarının tamamı, yapay zekâ ve büyük dil modelleriyle kullanıma uygun Markdown biçiminde.**

`18.177 karar` · `2012–2026` · `YAML künye + tam metin` · `AYM'nin kendi etiketleri`

</div>

---

## 📖 Hakkında

Bu depo, [Anayasa Mahkemesi Kararlar Bilgi Bankası](https://kararlarbilgibankasi.anayasa.gov.tr/kbb/pages/search/BireyselBasvuru)'ndaki bireysel başvuru kararlarının tamamını içerir: **18.177 karar** (indirme günü AYM listesindeki sayı). Kararlar AYM'nin kendi herkese açık API'sinden indirilmiş ve Markdown'a çevrilmiştir. Son güncelleme: **11.12.2026**. AYM'nin bu tarihten sonra yayımlayacağı kararlar bu depoda bulunmaz.

Amaç, kararları arama, metin madenciliği, anlamsal arama (embedding) ve büyük dil modelleriyle çalışma (RAG, özetleme, sınıflandırma) için düzenli ve makinece okunabilir hale getirmektir. Her karar dosyası, AYM'nin kendi sınıflandırmasını taşıyan bir YAML künyesiyle başlar; altında kararın tam metni yer alır.

## 📁 Depo düzeni

```text
.
├── README.md
├── AGENTS.md                   # yapay zekâ ajanları için rehber
├── dizin.jsonl                  # karar başına bir satırlık arama dizini
├── kararlar/
│   ├── 2012/
│   │   └── 2012-22.md
│   ├── 2013/
│   ├── ...
│   └── 2026/
│       └── <başvuru-no>.md
├── kategoriler/                 # etiket ve mevzuat dizin sayfaları, kategoriler.jsonl
├── ozetler/                     # yapay zekâ özetleri (Google Vertex AI Search), son 1 yıl
├── parcalar/                    # Vertex metin parçaları (başlık hiyerarşili), son 1 yıl
└── embedding-pilot/             # Bilge-embedding-1B ile bge-m3 karşılaştırması
```

- **`kararlar/<karar yılı>/<başvuru-no>.md`**: her karar ayrı bir dosyadır. Başvuru numarasındaki `/` işareti `-` olarak yazılır (örnek: `2025/6785` → `2025-6785.md`). Yıl, **karar tarihinin** yılıdır (başvuru yılının değil). Aynı yılda aynı başvuru numarası ikinci kez çıkarsa dosya adının sonuna AYM kimliği eklenmesi öngörülmüştür (`<başvuru-no>-<aym_id>.md`); bu sette böyle bir çakışma olmamıştır (0 çakışma) ve bütün dosya adları başvuru numarasıyla birebir eşleşir.
- **`dizin.jsonl`**: her satırda bir karar (18.177 satır): `path`, `basvuru_no`, `year`, `birim`, `sonuc`, `haklar`. Önce dizinde arayıp sonra ilgili dosyayı açmak için kullanılır.

  ```json
  {"path": "kararlar/2012/2012-388.md", "basvuru_no": "2012/388", "year": 2012, "birim": "İkinci Bölüm", "sonuc": "Kabul Edilemezlik vd.", "haklar": ["Mülkiyet hakkı"]}
  ```

- **`kategoriler/`**: kararları hak, müdahale türü, sonuç, giderim, birim ve atıf yapılan mevzuata göre listeleyen dizin sayfaları; ayrıca yapay zekâ ile üretilmiş hukuk alanı ve konu etiketi dizinleri (`alan/`, `konu/`, `ai/`) ([kategoriler/README.md](kategoriler/README.md)).
- **`embedding-pilot/`**: aşağıdaki [embedding pilotu](#-embedding-pilotu-bilge-embedding-1b-ile-bge-m3).
- **[`AGENTS.md`](AGENTS.md)**: bu depoyu kullanan veya düzenleyen yapay zekâ ajanları için rehber (arama örnekleri, veri kaynakları ve düzenleme kuralları).

## 🧾 Dosya biçimi

Her dosya YAML künyesiyle başlar, altında kararın tam metni gelir.

**Künye alanları:** `basvuru_no`, `basvuru_adi`, `basvuru_tarihi`, `karar_tarihi`, `yayin_tarihi`, `birim`, `sonuc`, `haklar`, `sikayetler`, `atiflar`, `kaynak`, `aym_id`. Kısıtlı gizlilik işaretli kararlarda ayrıca `gizlilik` alanı bulunur (1.252 karar).

| Alan | Açıklama |
|---|---|
| `basvuru_no` | Başvuru numarası (`yıl/sıra`) |
| `basvuru_adi` | Başvurucu adı, AYM'nin yayımladığı haliyle |
| `basvuru_tarihi`, `karar_tarihi`, `yayin_tarihi` | Başvuru, karar ve yayım tarihleri |
| `birim` | Kararı veren birim: Birinci Bölüm, İkinci Bölüm veya Genel Kurul |
| `sonuc` | Kararın genel sonucu (AYM sınıflandırması) |
| `haklar` | Kararda incelenen haklar (AYM'nin hak listesi) |
| `sikayetler` | Her şikâyet için AYM'nin kendi etiketleri: `hak`, `mudahale`, `sonuc`, `giderim`, `tazminat_tl`, `karsi_oy`, `farkli_gerekce` |
| `atiflar` | Kararda atıf yapılan kararların başvuru numaraları |
| `kaynak` | Kararın AYM Kararlar Bilgi Bankası'ndaki bağlantısı |
| `aym_id` | AYM'nin iç kimliği |
| `gizlilik` | Yalnızca kısıtlı gizlilik işaretli kararlarda |

Etiket adları AYM'nin hak, müdahale, sonuç ve giderim tanım listelerinden alınmıştır. Kategori uydurulmamıştır; AYM'de etiketi olmayan alan boş bırakılmıştır. Başvurucu adları AYM'nin yayımladığı haliyle bırakılmıştır; maskeleme yapılmamıştır.

### Örnek künye

`kararlar/2025/2020-10703.md` dosyasının başı (kısaltılmıştır):

```yaml
---
basvuru_no: 2020/10703
basvuru_adi: MEHMET AYDOĞAN
basvuru_tarihi: '2020-03-02'
karar_tarihi: '2025-01-08'
yayin_tarihi: '2025-07-09T00:00:00'
birim: İkinci Bölüm
sonuc: Esas (İhlal)
haklar:
- Kötü muamele yasağı
- Kişi hürriyeti ve güvenliği hakkı
sikayetler:
- hak: Kötü muamele yasağı
  mudahale: Yakalama ve/veya gözaltı sırasında güç kullanımı
  sonuc: İhlal
  giderim:
  - Yeniden soruşturma
  tazminat_tl: []
  karsi_oy: false
  farkli_gerekce: false
- hak: Kişi hürriyeti ve güvenliği hakkı
  mudahale: Tutukluluk (suç süphesi ve tutuklama nedeni)
  sonuc: Başvuru Yollarının Tüketilmemesi
  giderim: []
  tazminat_tl: []
  karsi_oy: false
  farkli_gerekce: false
atiflar:
- 2014/14061
- 2015/144
- 2013/1631
  # ...
kaynak: https://kararlarbilgibankasi.anayasa.gov.tr/kbb/pages/search/BireyselBasvuru?id=...&type=BireyselBasvuru
aym_id: 86453114-f471-e2a0-eae6-83739c7db973
---

**TÜRKİYE CUMHURİYETİ**

**ANAYASA MAHKEMESİ**
...
```

> Müdahale etiketindeki "süphesi" yazımı AYM'nin kendi etiketinden olduğu gibi alınmıştır.

## 📊 Sayılarla

### Karar yılına göre

| Yıl | Karar |
|---|---:|
| 2012 | 4 |
| 2013 | 146 |
| 2014 | 651 |
| 2015 | 908 |
| 2016 | 1.242 |
| 2017 | 1.432 |
| 2018 | 1.240 |
| 2019 | 1.104 |
| 2020 | 1.961 |
| 2021 | 1.080 |
| 2022 | 1.586 |
| 2023 | 1.696 |
| 2024 | 1.818 |
| 2025 | 1.882 |
| 2026 | 1.427 |
| **Toplam** | **18.177** |

### Kararı veren birime göre

| Birim | Karar |
|---|---:|
| Birinci Bölüm | 8.785 |
| İkinci Bölüm | 8.769 |
| Genel Kurul | 623 |

### Genel sonuca göre

| Sonuç | Karar |
|---|---:|
| Esas (İhlal) | 10.445 |
| Kabul Edilemezlik vd. | 6.441 |
| Esas (İhlal Olmadığı) | 1.291 |

Kararlarda toplam **32.296 şikâyet** kaydı ve **23 farklı hak** etiketi vardır. En sık görülen haklar: *Adil yargılanma hakkı (Medeni Hak ve Yükümlülükler)* (7.004 karar), *Adil yargılanma hakkı (Suç İsnadı)* (3.544), *Mülkiyet hakkı* (3.345), *Kişi hürriyeti ve güvenliği hakkı* (2.262) ve *Özel hayata ve aile hayatına saygı hakkı* (1.843). Bir karar birden fazla hak içerebildiği için hak sayıları toplamı karar sayısını aşar.

## 🗂️ Kategoriler

[`kategoriler/`](kategoriler/README.md) klasörü, kararları dosyaları taşımadan konuya göre gezmek için hazırlanmış dizin sayfalarıdır. Her sayfa ilgili kararlara göreli bağlantı verir ve karar tarihine göre sıralıdır.

- **AYM'nin kendi etiketleri:** 23 hak, 209 müdahale türü, sonuç, giderim ve birim. Etiketler AYM'nin yazdığı biçimde korunmuştur; sayfa adları ASCII'ye çevrilmiştir (`ifade-ozgurlugu.md`).
- **Mevzuat ve atıflar:** karar metinlerinden düzenli ifadelerle çıkarılan Anayasa, AİHS ve kanun maddeleri ([`kategoriler/mevzuat/`](kategoriler/mevzuat/README.md)) ile en çok atıf yapılan AYM ve AİHM kararları ([`atiflar.md`](kategoriler/atiflar.md)). Bu bölüm AYM'nin etiketi değil, otomatik çıkarımdır; rastgele seçilip elle kontrol edilen 30 atıfın tamamı doğruydu, ancak "aynı Kanun'un 12. maddesi" gibi kısaltılmış atıflarda hata payı daha yüksektir ve eksik atıflar olabilir.
- **Yapay zekâ sınıflandırması:** her karar için hukuk alanı (11 alan), kontrollü listeden konu etiketleri, ilgili kurum, kısa özet ve kilit ilke ([`kategoriler/alan/`](kategoriler/alan/README.md), [`kategoriler/konu/`](kategoriler/konu/README.md), [`kategoriler/ai/haiku_siniflandirma.jsonl`](kategoriler/ai/haiku_siniflandirma.jsonl)). Bu alanlar **claude-haiku-5-5** modeli (effort: high) ile **11.12.2026** tarihinde otomatik olarak üretilmiştir ve **hata içerebilir**. AYM'nin kendi etiketleri esastır ve bağlayıcı olan onlardır.
- **[`kategoriler/kategoriler.jsonl`](kategoriler/kategoriler.jsonl):** karar başına bir satır (`basvuru_no`, `path`, `hak`, `mudahale`, `sonuc`, `giderim`, `birim`, `yil`, `mevzuat`, `aym_atif`, `aihm_atif`, ayrıca yapay zekâ alanları `hukuk_alani`, `konu_etiketleri`, `diger_etiket`, `ilgili_kurum`, `ozet`, `kilit_ilke`). `mevzuat` alanındaki değerler `<mevzuat-sayfası>/<madde>` biçimindedir (örnek: `5237-tck/299`); sayfası olmayan nadir kanunlar yalnızca numarayla yazılır.

## 📝 Metin dönüşümü

Karar metni AYM'nin yayımladığı HTML'den Markdown'a çevrilmiştir. Kelimeler değiştirilmemiştir; yalnızca Word biçim kodu, boş etiketler, görünmez karakterler (sıfır genişlikli boşluk vb.) ve fazla boş satırlar temizlenmiştir. Kararın kendi başlıkları (I., A., 1. gibi, kalın yazılmış olanlar) Markdown başlığına çevrilmiştir. Kapak ve taraf tabloları satır satır metne indirilmiştir.

**Doğrulama:** her kararda, kaynak HTML'nin düz metni ile Markdown'ın yeniden düz metne çevrilmiş hali (boşluklar ve görünmez karakterler yok sayılarak) karşılaştırılmıştır. Bu sette 18.177 kararın 18.173'ünde metin birebir eşleşmiştir; 4 kararda fark yalnızca işaretlemeden kaynaklanır (tek başına duran madde numarası satırı veya yerel dosya bağlantısı); kelimeler yine korunmuştur.

## 🛠️ Kullanım

### Komut satırında arama

```bash
# Dizinde belirli bir sonucu olan kararları bul
grep '"sonuc": "Esas (İhlal)"' dizin.jsonl | wc -l

# Metinde ifade araması (dosya adıyla birlikte)
grep -ril "makul sürede yargılanma" kararlar/

# Belirli bir kararı aç
cat kararlar/2025/2020-10703.md
```

[`ripgrep`](https://github.com/BurntSushi/ripgrep) kuruluysa `rg` ile daha hızlı arama yapılabilir.

### Python ile yükleme

```python
# pip install pyyaml
import json
from pathlib import Path
import yaml

KOK = Path(".")

def karar_oku(path):
    """Bir karar dosyasını (künye, metin) olarak döndürür."""
    metin = (KOK / path).read_text(encoding="utf-8")
    _, kunye, govde = metin.split("---", 2)
    return yaml.safe_load(kunye), govde.strip()

# Dizini oku
dizin = [json.loads(s) for s in (KOK / "dizin.jsonl").open(encoding="utf-8")]
print(len(dizin), "karar")

# Örnek: Genel Kurul'un ihlal kararlarını listele
for k in dizin:
    if k["birim"] == "Genel Kurul" and k["sonuc"] == "Esas (İhlal)":
        kunye, govde = karar_oku(k["path"])
        print(kunye["basvuru_no"], kunye["karar_tarihi"], kunye["haklar"])
```

Şikâyet düzeyinde süzme örneği:

```python
for k in dizin:
    kunye, _ = karar_oku(k["path"])
    for s in kunye["sikayetler"]:
        if s["hak"] == "İfade özgürlüğü" and s["sonuc"] == "İhlal":
            print(kunye["basvuru_no"], s["mudahale"], s["giderim"])
            break
```

### Büyük dil modelleri ve RAG ile kullanım

- **Süzme:** önce `dizin.jsonl` veya künye alanlarıyla (hak, sonuç, birim, yıl) aday kararları daraltın; sonra yalnızca ilgili dosyaları modele verin.
- **Parçalama:** uzun kararları bölüm başlıklarından veya sabit uzunlukta parçalara bölün. Pilot çalışmada kullanılan yöntem `embedding-pilot/chunk.py` içindedir (yaklaşık 2.200 karakterlik, 250 karakter örtüşmeli parçalar).
- **Kaynak gösterme:** her parçaya `basvuru_no`, `karar_tarihi` ve `kaynak` bağlantısını ekleyin; böylece modelin yanıtı AYM'nin özgün kararına kadar izlenebilir.
- **Atıf ağı:** `atiflar` alanı, kararlar arasındaki atıfları izlemek ve ilgili içtihadı bulmak için kullanılabilir.

## 🤖 Yapay zekâ özetleri ve metin parçaları (Vertex AI Search)

[`ozetler/`](ozetler/README.md) ve `parcalar/` klasörleri, son bir yılın kararları için (karar tarihi 23.12.2025–4.11.2026) **Google Vertex AI Search ile üretilmiş** çıktıları içerir: **1.624 kararın 1.624 özeti** ve **12.255 metin parçası**.

- **Özetler** (`ozetler/<karar yılı>/<başvuru-no>.json`): uyuşmazlık konusu, sonuç, dayanılan maddeler, bölüm/Genel Kurul ve başvuru numarası başlıklarıyla Markdown özet. Özetteki `[n]` işaretleri özetin dayandığı metin parçalarını gösterir.
- **Metin parçaları** (`parcalar/<karar yılı>/<başvuru-no>.jsonl`): kararın başlık hiyerarşisini koruyan parçaları; anlamsal arama ve RAG için hazırdır.
- Her kayıtta, üretildiği karar dosyasının **SHA-256** değeri (`kaynak_sha256`) ve "Google Vertex AI Search ile üretildi, yapay zekâ çıktısıdır" notu bulunur.

> ⚠️ Özetler **yapay zekâ çıktısıdır**; AYM'nin resmî özeti değildir ve hata içerebilir. Rastgele seçilen 20 özetin 18'inde künye ve hüküm bilgileri tam doğru çıkmıştır. Hukuki kullanımda daima kararın tam metnine başvurun.

## 🔎 Embedding pilotu: Bilge-embedding-1B ile bge-m3

[`embedding-pilot/`](embedding-pilot/) klasöründe, TÜBİTAK BİLGEM'in **Bilge-embedding-1B** modeli ile **BAAI/bge-m3** modelinin bu kararlar üzerinde karşılaştırıldığı yerel pilotun betikleri ve sonuçları yer alır. Ayrıntılar için [`embedding-pilot/README.md`](embedding-pilot/README.md).

**Kurulum kısaca:** 203.202 parça, 18.175 karar (2 karar kullanılabilir gövde metni vermedi); kararlardan Claude Haiku ile üretilmiş 500 sorgu (200 olay anlatımı, 170 hukuki mesele, 130 anahtar kelime). Her sorgunun doğru cevabı, üretildiği tek karardır. Ölçüt karar düzeyinde aramadır.

| Sorgu türü | n | Bilge R@10 | bge-m3 R@10 |
|---|---:|---:|---:|
| Tümü | 500 | 0,424 | **0,428** |
| Olay anlatımı | 200 | 0,575 | **0,660** |
| Hukuki mesele | 170 | **0,388** | 0,335 |
| Anahtar kelime | 130 | **0,238** | 0,192 |

- **Genel:** iki model neredeyse başa baş (MRR@10: Bilge 0,271, bge-m3 0,270).
- **Sorgu türü:** Bilge hukuki mesele ve anahtar kelime sorgularında, bge-m3 olay anlatımı sorgularında önde.
- **Maliyet:** RTX 4060 üzerinde 203.202 parçayı gömme süresi bge-m3 için 2.438 sn (yaklaşık 41 dk), Bilge için 6.778 sn (yaklaşık 113 dk); bge-m3 yaklaşık 2,8 kat hızlı. bge-m3 vektörleri 1024, Bilge vektörleri 2048 boyutludur.
- **Sınır:** sorgular yapay zekâyla üretilmiştir, tek bir veri seti kullanılmıştır ve her sorgunun tek bir doğru kararı vardır; mutlak oranlar bu yüzden gerçekte olduğundan düşük çıkabilir.

**Veriler:**

- 🤗 Hugging Face (herkese açık): [hasanimer/aym-bireysel-basvuru-embeddings](https://huggingface.co/datasets/hasanimer/aym-bireysel-basvuru-embeddings)

> **Built with Bilge — https://bilge.gov.tr/license**
> Bilge vektörleri TÜBİTAK BİLGEM'in `BILGEM-AI/Bilge-embedding-1B` modeliyle üretilmiştir.

## 🔗 Kaynak ve hukuki not

- Kaynak: [AYM Kararlar Bilgi Bankası – Bireysel Başvuru](https://kararlarbilgibankasi.anayasa.gov.tr/kbb/pages/search/BireyselBasvuru)
- Kararlar, AYM tarafından yayımlanan herkese açık resmî metinlerdir.
- Bu depo **resmî bir yayım değildir**. Metin dönüşümünden kaynaklanabilecek farklara karşı, hukuki kullanımda her zaman kararın [kararlarbilgibankasi.anayasa.gov.tr](https://kararlarbilgibankasi.anayasa.gov.tr) adresindeki özgün halini esas alın; her dosyanın künyesindeki `kaynak` alanı ilgili karara bağlanır.

## 🏛️ Hazırlayan

[**Legaluga**](https://legaluga.com) tarafından hazırlanmıştır.

---

## 🇬🇧 English summary

This repository contains all **18,177** individual application decisions of the Constitutional Court of Türkiye (Anayasa Mahkemesi, AYM), downloaded from the Court's public Kararlar Bilgi Bankası API and converted to Markdown for AI/LLM use (last updated 11 December 2026). Each decision is a separate file at `kararlar/<decision year>/<application-no>.md` (e.g. `2025/6785` → `2025-6785.md`), with a YAML front matter followed by the full text. The front matter carries the Court's own metadata and tags: application number and name, dates, chamber (`birim`), overall outcome (`sonuc`), rights (`haklar`), per-complaint tags (`sikayetler`: `hak`, `mudahale`, `sonuc`, `giderim`, `tazminat_tl`, `karsi_oy`, `farkli_gerekce`), cited decisions (`atiflar`), source link and AYM id. `dizin.jsonl` is a one-line-per-decision index. Decision text was converted from HTML without changing words; 18,173 of 18,177 files match the source plain text exactly, and the 4 differences are markup-only.

The [`embedding-pilot/`](embedding-pilot/) folder documents a local retrieval pilot comparing TÜBİTAK BİLGEM's **Bilge-embedding-1B** with **BAAI/bge-m3** on 203,202 chunks from 18,175 decisions and 500 LLM-generated queries. R@10 overall: Bilge 0.424 vs bge-m3 0.428; narrative queries: 0.575 vs 0.660; legal-issue queries: 0.388 vs 0.335; keyword queries: 0.238 vs 0.192. bge-m3 encoded the corpus about 2.8× faster and uses half-size vectors. Data: [Hugging Face dataset](https://huggingface.co/datasets/hasanimer/aym-bireysel-basvuru-embeddings). Built with Bilge — https://bilge.gov.tr/license

The decisions are public official texts published by AYM. This archive is not an official publication; for legal use, check the original on [kararlarbilgibankasi.anayasa.gov.tr](https://kararlarbilgibankasi.anayasa.gov.tr). Prepared by [Legaluga](https://legaluga.com).


## Gizli anahtar taraması (gitleaks)

Anahtar, token ya da parola yanlışlıkla commit'lenmesin diye depoda [gitleaks](https://github.com/gitleaks/gitleaks) için bir `pre-commit` kancası vardır. Her geliştirici bir kez etkinleştirir:

```bash
pip install pre-commit        # veya: brew install pre-commit
pre-commit install            # kancayı bu depoya kurar
pre-commit run gitleaks --all-files   # (isteğe bağlı) mevcut dosyaları tara
```

Kanca, commit'lenecek değişiklikte gizli değer bulursa commit'i durdurur. Bulduğunuz değeri koda ya da `.env` benzeri izlenen dosyalara yazmayın; gizli değerler ortam değişkeni ya da ilgili platformun secrets yöneticisinde tutulur.
