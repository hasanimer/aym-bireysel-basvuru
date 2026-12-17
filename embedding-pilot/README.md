# Embedding pilotu: Bilge-embedding-1B ile BAAI/bge-m3 karşılaştırması

> **Built with Bilge — https://bilge.gov.tr/license**
> Bilge ile geliştirilmiştir. Bu pilot, TÜBİTAK BİLGEM'in `BILGEM-AI/Bilge-embedding-1B` modelini kullanır.

Bu klasör, Legaluga'nın anlamsal araması için yerel (Windows, RTX 4060) bir pilotu belgeler.

## Yöntem

- **Derlem:** Depodaki 18.177 AYM bireysel başvuru kararının tamamı. Karar metni bölüm bölüm parçalara bölündü (gerekçe/değerlendirme dahil). "Başvuru süreci" ve "Hüküm" gibi usulî bölümler atıldı, "İlgili hukuk" bölümünden karar başına en çok 2 parça alındı, karar başına en çok 40 parça sınırı kondu. Parçalar yaklaşık 2.200 karakter (yaklaşık 370–400 token), 250 karakter örtüşmeli. Her parçada karar numarası ve bölüm adı var.
- **Sonuç:** 203.202 parça, 18.175 karar (2 karar kullanılabilir gövde metni vermedi).
- **Modeller:**
  - `BILGEM-AI/Bilge-embedding-1B`: bf16, `trust_remote_code`, sorgu öneki "Yönerge: Bir soru verildiğinde, soruyu yanıtlayan pasajları getirin\nSorgu: ", pasaj öneki modelin kendi ayarındaki tek boşluk.
  - `BAAI/bge-m3`: fp16, önek yok.
  - İkisinde de azami 512 token, normalize vektörler.
- **Sorgular:** 500 sorgu, Claude Haiku ile kararlardan üretildi. Her sorgunun doğru cevabı, üretildiği tek karardır. Dağılım:
  - 200 olay anlatımı;
  - 170 gerekçeden çıkarılmış hukuki mesele;
  - 130 kısa anahtar kelime sorgusu.
- **Değerlendirme:** Karar düzeyinde arama. Bir kararın skoru, o kararın parçaları arasındaki en yüksek benzerliktir (max-sim). Ölçüler: R@1, R@5, R@10, MRR@10.
- **Sınır:** Her sorgunun tek bir doğru kararı var; aynı konuda başka kararlar da uygun olabileceği için mutlak oranlar gerçekte olduğundan düşük çıkabilir. İki model aynı koşullarda karşılaştırılır.

## Sonuçlar

| Model | Sorgu türü | n | R@1 | R@5 | R@10 | MRR@10 |
|---|---|---|---|---|---|---|
| bilge | tumu | 500 | 0.220 | 0.336 | 0.424 | 0.271 |
| bge-m3 | tumu | 500 | 0.206 | 0.348 | 0.428 | 0.270 |
| bilge | olay | 200 | 0.330 | 0.475 | 0.575 | 0.399 |
| bge-m3 | olay | 200 | 0.360 | 0.560 | 0.660 | 0.452 |
| bilge | hukuki | 170 | 0.165 | 0.300 | 0.388 | 0.217 |
| bge-m3 | hukuki | 170 | 0.118 | 0.253 | 0.335 | 0.176 |
| bilge | keyword | 130 | 0.123 | 0.169 | 0.238 | 0.145 |
| bge-m3 | keyword | 130 | 0.085 | 0.146 | 0.192 | 0.112 |

Genel toplamda iki model neredeyse eşit: MRR@10 Bilge 0,271, bge-m3 0,270. Sorgu türüne göre fark var: Bilge hukuki mesele ve anahtar kelime sorgularında daha iyi, bge-m3 olay anlatımı sorgularında daha iyi.

## Süre ve boyut (RTX 4060 8 GB)

| | Bilge-embedding-1B | bge-m3 |
|---|---|---|
| 203.202 parçayı gömme süresi | 6.778 sn (yaklaşık 113 dk) | 2.438 sn (yaklaşık 41 dk) |
| Ortalama hız | yaklaşık 30 parça/sn | yaklaşık 83 parça/sn |
| Vektör boyutu | 2048 | 1024 |
| Vektör dosyası (fp16) | 832 MB | 416 MB |
| 500 sorguyu kodlama | 1,71 sn | 0,84 sn |

bge-m3 yaklaşık 2,8 kat hızlı ve vektörü yarı boyutta.

## Sonuç

Genel olarak berabere. Bilge hukuki ve anahtar kelime sorgularında önde, bge-m3 olay sorgularında önde. Buna karşılık bge-m3 yaklaşık 3 kat hızlı ve vektör boyutu yarı. Yalnızca bu pilot için Legaluga'nın bge-m3 dizinini değiştirmek gerekçelendirilemez. Değişiklik düşünülürse, gerçek kullanıcı sorgularıyla doğrulama gerekir.

## Dosyalar

- `chunk.py`: kararları parçalara böler (`AYM_DIR` ile karar klasörü verilir, `kararlar/` ve `dizin.jsonl` içermeli).
- `embed.py`: parçaları gömer; 4.096 parçalık gruplar halinde diske kaydeder, kesilirse kaldığı yerden devam eder. Kullanım: `python embed.py bge-m3` veya `python embed.py bilge`.
- `gen_queries2.py`: 500 sorgunun üretimi (Claude Haiku). `queries500.jsonl`: üretilmiş sorgular (`qid`, `type`, `query`, `rel`).
- `evaluate.py`: karar düzeyinde değerlendirme, `sonuc_pilot.json` yazar. Sorgu sıraları `logs/ranks_*.npy` dosyalarında.
- `ara.py`: bir sorgu için iki modelin ilk 10 kararını yan yana gösterir.
- `run_pilot.ps1`: Windows'ta tüm akışı sırayla çalıştırır.
- `logs/`: gömme ve değerlendirme kayıtları.

Büyük dosyalar depoya konmadı, Hugging Face veri setinde duruyor: [hasanimer/aym-bireysel-basvuru-embeddings](https://huggingface.co/datasets/hasanimer/aym-bireysel-basvuru-embeddings) (`chunks.jsonl`, `vec_bge-m3.npy`, `vec_bilge.npy`; satır sırası `chunks.jsonl` ile aynı).

## Çalıştırma (Windows)

Python ortamı: `torch` (CUDA), `sentence-transformers>=5.0`, `transformers>=4.57.1`, `numpy`.

```
cd embedding-pilot
mkdir veri; # deponun kararlar/ ve dizin.jsonl dosyalarını veri/ altına koyun
# Hugging Face veri setinden indirin: chunks.jsonl, vec_bge-m3.npy, vec_bilge.npy
python ara.py "tutuklulukta makul süre"
python ara.py            # etkileşimli, boş satır çıkar
```

`ara.py` kendi klasöründeki `chunks.jsonl`, `vec_*.npy` ve `veri/dizin.jsonl` dosyalarını okur. Modeller Hugging Face önbelleğinde olmalı; betikler çevrimdışı çalışır.
