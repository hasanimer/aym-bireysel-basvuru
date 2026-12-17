# AGENTS.md

Bu dosya, bu depoyu kullanan veya düzenleyen yapay zekâ ajanları (Claude Code, Codex, Cursor vb.) için kısa bir rehberdir. Genel tanıtım için [README.md](README.md), kategori ayrıntıları için [kategoriler/README.md](kategoriler/README.md) dosyasına bakın.

## 1. Depo nedir?

Anayasa Mahkemesi (AYM) **bireysel başvuru** kararlarının Markdown arşivi: **18.177 karar**, karar yılları **2012–2026** (son güncelleme 11.12.2026). Her karar ayrı bir dosyadır; dosya YAML künyesiyle başlar, ardından kararın tam metni gelir.

```text
.
├── README.md
├── AGENTS.md                        # bu dosya
├── dizin.jsonl                      # karar başına bir satır: path, basvuru_no, year, birim, sonuc, haklar
├── kararlar/
│   └── <karar yılı>/<başvuru-no>.md # ör. kararlar/2025/2020-10703.md
├── kategoriler/
│   ├── README.md                    # kategori dizini
│   ├── kategoriler.jsonl            # karar başına bir satır, bütün kategori alanları
│   ├── hak/  mudahale/  sonuc/      # AYM'nin kendi etiketleri
│   ├── giderim/  birim/
│   ├── mevzuat/                     # metinden çıkarılan mevzuat atıfları (anayasa, aihs, kanunlar)
│   ├── atiflar.md                   # en çok atıf yapılan AYM ve AİHM kararları
│   ├── alan/                        # yapay zekâ: hukuk alanı (11 alan)
│   ├── konu/                        # yapay zekâ: konu etiketi (149 etiket)
│   └── ai/haiku_siniflandirma.jsonl # yapay zekâ sınıflandırmasının ham çıktısı
└── embedding-pilot/                 # Bilge-embedding-1B ile bge-m3 karşılaştırması
```

Dosya yolu kuralları:

- Klasör adı **karar tarihinin** yılıdır, başvuru yılının değil (18.177 dosyanın tamamında doğrulandı). Örnek: `2013/2126` başvurusu 2015'te karara bağlandığı için `kararlar/2015/2013-2126.md` dosyasındadır.
- Başvuru numarasındaki `/` işareti dosya adında `-` olur: `2020/10703` → `2020-10703.md`.
- Bu yüzden bir B. No'nun dosyasını bulmak için yıl klasörlerini taramak veya `dizin.jsonl` kullanmak gerekir.

## 2. Veri kaynakları ve güvenilirlik

| Kaynak | Nereden gelir | Güven |
|---|---|---|
| Karar metni ve künye (`kararlar/**`, `dizin.jsonl`) | AYM'nin kendi verisi ve yayımladığı metin | Esas kaynak. Metin HTML'den çevrilmiştir, kelimeler değiştirilmemiştir. |
| `hak/`, `mudahale/`, `sonuc/`, `giderim/`, `birim/` | AYM'nin kendi etiketleri (künyeden) | AYM sınıflandırması |
| `mevzuat/`, `atiflar.md`, `kategoriler.jsonl` içindeki `mevzuat`, `aym_atif`, `aihm_atif` | Karar metninden **düzenli ifadelerle** çıkarılmıştır | Otomatik çıkarım; kısaltılmış atıflarda ("aynı Kanun'un 12. maddesi" gibi) hata olabilir, eksik atıflar olabilir |
| `alan/`, `konu/`, `ai/haiku_siniflandirma.jsonl` ve `kategoriler.jsonl` içindeki `hukuk_alani`, `konu_etiketleri`, `diger_etiket`, `ilgili_kurum`, `ozet`, `kilit_ilke` | **claude-haiku-5-5** (effort: high), 11.12.2026 | **Yapay zekâ üretimi, hata içerebilir** |

Kurallar:

- Künyedeki `atiflar` alanı ile `kategoriler.jsonl` içindeki `aym_atif` aynı şey değildir: `atiflar` AYM verisinden gelir, `aym_atif` metinden düzenli ifadeyle çıkarılmıştır. Rastgele 300 kararda 166'sında iki liste farklıydı.
- **Yapay zekâ alanları yanlış olabilir.** Bir kararı sınıflandırmak veya bir etikete dayanmak için önce karar metnini ve AYM etiketlerini (`haklar`, `sikayetler`, `sonuc`) kontrol edin. Çelişki halinde AYM etiketleri ve karar metni geçerlidir.
- **Alıntı yaparken** her zaman karar metninden alıntı yapın ve **B. No ile karar tarihini** verin (ör. "AYM, Mehmet Aydoğan, B. No: 2020/10703, 8/1/2025, § …"). Yalnızca `ozet` veya `kilit_ilke` alanına dayanarak alıntı veya hukuki tespit yapmayın.
- Hukuki kullanımda kararın künyesindeki `kaynak` bağlantısındaki özgün metni esas alın.

## 3. Karar dosyası künyesi (frontmatter)

Künye alanları 18.177 dosyanın tamamında ayrıştırılarak kontrol edilmiştir.

| Alan | Tür | Açıklama |
|---|---|---|
| `basvuru_no` | metin | Başvuru numarası (`yıl/sıra`) |
| `basvuru_adi` | metin | Başvurucu adı, AYM'nin yayımladığı haliyle |
| `basvuru_tarihi`, `karar_tarihi` | metin | `'YYYY-AA-GG'` |
| `yayin_tarihi` | metin | `'YYYY-AA-GGThh:mm:ss'` |
| `birim` | metin | `Birinci Bölüm`, `İkinci Bölüm` veya `Genel Kurul` |
| `sonuc` | metin | Kararın genel sonucu (`Esas (İhlal)`, `Kabul Edilemezlik vd.`, `Esas (İhlal Olmadığı)`) |
| `haklar` | liste | Kararda incelenen haklar (AYM hak listesi) |
| `sikayetler` | liste | Şikâyet başına: `hak`, `mudahale`, `sonuc` (metin); `giderim`, `tazminat_tl` (liste); `karsi_oy`, `farkli_gerekce` (doğru/yanlış) |
| `atiflar` | liste | AYM verisindeki atıf yapılan başvuru numaraları (2.926 kararda boş) |
| `kaynak` | metin | Kararın AYM Kararlar Bilgi Bankası'ndaki bağlantısı |
| `aym_id` | metin | AYM iç kimliği |
| `gizlilik` | doğru/yanlış | Yalnızca 1.252 kararda bulunur, değeri `true` |

Künyede yapay zekâ alanı yoktur; sınıflandırma yalnızca `kategoriler/` altındadır. Müdahale etiketlerindeki "süphesi" gibi yazımlar AYM'nin kendi etiketidir, düzeltilmez.

## 4. `kategoriler.jsonl` alanları

18.177 satır, `dizin.jsonl` ve `ai/haiku_siniflandirma.jsonl` ile aynı sırada; her `path` var olan bir dosyayı gösterir.

| Alan | İçerik |
|---|---|
| `basvuru_no`, `path`, `karar_tarihi` | Kimlik ve dosya yolu |
| `yil` | Karar yılı (klasör yılı) |
| `hak`, `mudahale`, `giderim`, `sikayet_sonuc` | AYM etiketleri (liste) |
| `sonuc`, `birim` | AYM (metin) |
| `mevzuat` | Düzenli ifadeyle: `<mevzuat>/<madde>`, ör. `anayasa/36`, `aihs/6`, `5237-tck/125`, `2004-iik/134`, `khk-667/3`; geçici/ek maddeler `gecici-1`, `ek-14`; AİHS ek protokol maddeleri `p1-3` gibi. Sayfası olmayan nadir kanunlar yalnızca numarayla: `442/16` |
| `aym_atif`, `aihm_atif` | Düzenli ifadeyle: atıf yapılan AYM B. No'ları ve AİHM başvuru numaraları |
| `hukuk_alani` | Yapay zekâ: `ceza`, `idare`, `is ve sosyal guvenlik`, `ceza infaz`, `esya/mulkiyet`, `borclar/ticaret`, `diger`, `aile`, `basin/medya`, `vergi`, `secim` |
| `konu_etiketleri` | Yapay zekâ: 149 terimlik listeden 1–6 etiket |
| `diger_etiket`, `ilgili_kurum` | Yapay zekâ; yoksa `null` |
| `ozet`, `kilit_ilke` | Yapay zekâ özeti ve ilke cümlesi |

`ai/haiku_siniflandirma.jsonl` yalnızca `path`, `basvuru_no` ve altı yapay zekâ alanını içerir.

## 5. Karar bulma

Aşağıdaki komutlar depo kökünde çalıştırılır ve denenmiştir.

**B. No ile**
```bash
ls kararlar/*/2020-10703.md
jq -r 'select(.basvuru_no=="2020/10703") | .path' dizin.jsonl
rg -l '^basvuru_no: 2020/10703$' kararlar/
```

**Karar yılı ile**
```bash
ls kararlar/2020/ | wc -l
jq -r 'select(.yil==2020) | .path' kategoriler/kategoriler.jsonl
```

**Hak ile** (AYM etiketi)
```bash
jq -r 'select(.hak | index("İfade özgürlüğü")) | .path' kategoriler/kategoriler.jsonl
# veya dizin sayfası: kategoriler/hak/ifade-ozgurlugu.md
```

**Müdahale, şikâyet sonucu, birim ile**
```bash
jq -r 'select(.mudahale | index("Tutukluluk (süre)")) | .path' kategoriler/kategoriler.jsonl
jq -r 'select(.sikayet_sonuc | index("Süre Aşımı")) | .path' kategoriler/kategoriler.jsonl
jq -r 'select(.birim=="Genel Kurul") | .path' kategoriler/kategoriler.jsonl
```

**Mevzuat maddesi ile** (düzenli ifade çıkarımı)
```bash
jq -r 'select(.mevzuat | index("anayasa/36")) | .path' kategoriler/kategoriler.jsonl
jq -r 'select(.mevzuat | index("5237-tck/125")) | [.basvuru_no,.path] | @tsv' kategoriler/kategoriler.jsonl
jq -r 'select(any(.mevzuat[]; startswith("2004-iik/"))) | .path' kategoriler/kategoriler.jsonl
# sayfalar: kategoriler/mevzuat/README.md, kategoriler/mevzuat/anayasa/36.md
```
Her madde için ayrı sayfa yoktur; yalnızca yeterince sık geçen maddelerin listesi vardır. Tam liste için `kategoriler.jsonl` kullanın.

**Konu etiketi veya hukuk alanı ile** (yapay zekâ; sonuçları metinle doğrulayın)
```bash
jq -r 'select(.konu_etiketleri | index("tutukluluk (süre)")) | .path' kategoriler/kategoriler.jsonl
jq -r 'select(.hukuk_alani=="vergi") | .path' kategoriler/kategoriler.jsonl
jq -r 'select(.hukuk_alani=="ceza infaz" and .sonuc=="Esas (İhlal)") | [.basvuru_no,.karar_tarihi,.path] | @tsv' kategoriler/kategoriler.jsonl
jq -r '.konu_etiketleri[]' kategoriler/kategoriler.jsonl | sort | uniq -c | sort -rn   # etiket listesi ve sayıları
```
Geçerli konu etiketleri [kategoriler/konu/README.md](kategoriler/konu/README.md), alanlar [kategoriler/alan/README.md](kategoriler/alan/README.md) sayfasındadır.

**Atıf ile**
```bash
jq -r 'select(.aym_atif | index("2012/969")) | .path' kategoriler/kategoriler.jsonl
jq -r 'select(.aihm_atif | index("4451/70")) | .path' kategoriler/kategoriler.jsonl
```

**Tam metinde arama**
```bash
rg -l "makul sürede yargılanma" kararlar/
rg -n "BİRİNCİ BÖLÜM" kararlar/2020/
```

Python örnekleri için [README.md](README.md#-kullanım) bölümüne bakın.

## 6. Düzenleme kuralları

1. **Karar dosyalarına dokunmayın.** `kararlar/**/*.md` dosyalarının gövdesi ve künyesi değiştirilmez: yazım, noktalama, büyük/küçük harf veya içerik düzeltmesi yapılmaz; dosyalar yeniden adlandırılmaz veya taşınmaz.
2. **Şapkalı harfler:** etiketlerde `â/î/û` yerine `a/i/u` kullanılır. Bu kural **karar metnine uygulanmaz**; karar metni olduğu gibi kalır. AYM'nin kendi etiketlerinin yazımı da değiştirilmez.
3. **Kategori sayfaları üretilmiştir.** `kategoriler/` altındaki sayfalar ve JSONL dosyaları betiklerle oluşturulmuştur; bu betikler depoda bulunmaz. Bu dosyaları elle düzenlemeyin; değişiklik gerekiyorsa depo sahibine bildirin.
4. **Bağlantılar:** Markdown bağlantıları göreli olmalı ve var olan dosyaları göstermelidir. Yeni bir dosya veya bağlantı eklediğinizde bağlantıları kontrol edin.
5. `dizin.jsonl` ve `kategoriler/*.jsonl` dosyalarında satır başına bir JSON nesnesi ve UTF-8 kodlama korunur.
6. GitHub'a gönderme (push) yalnızca depo sahibinin onayıyla yapılır.

## 7. Hukuki not

- Kararlar AYM tarafından yayımlanan herkese açık mahkeme kararlarıdır.
- Bu depo resmî bir yayım değildir ve buradaki bilgiler **hukuki tavsiye değildir**.
- İlgili embedding veri seti (Hugging Face, herkese açık): [hasanimer/aym-bireysel-basvuru-embeddings](https://huggingface.co/datasets/hasanimer/aym-bireysel-basvuru-embeddings). Ayrıntılar: [embedding-pilot/README.md](embedding-pilot/README.md).

## English (short)

This repo is a Markdown archive of all 18,177 individual application decisions of the Constitutional Court of Türkiye (2012–2026). Decisions live at `kararlar/<decision year>/<application-no>.md` (`/` becomes `-`), each with YAML front matter (the Court's own metadata and tags) followed by the full text. `dizin.jsonl` and `kategoriler/kategoriler.jsonl` hold one JSON object per decision; use `jq` to filter by right, interference, outcome, chamber, year, cited legislation (`mevzuat`, e.g. `anayasa/36`) or cited decisions. `mevzuat`, `aym_atif` and `aihm_atif` are regex extractions. `hukuk_alani`, `konu_etiketleri`, `diger_etiket`, `ilgili_kurum`, `ozet` and `kilit_ilke` are AI-generated (claude-haiku-5-5) and may be wrong: verify against the decision text and the Court's own tags. When citing, quote the decision text and give the application number (B. No) and date. Do not modify decision files. Do not hand-edit generated files under `kategoriler/`. Keep links relative and valid. The decisions are public court rulings; this is not legal advice.
