# Yapay zekâ özetleri ve metin parçaları (Google Vertex AI Search)

> **Uyarı:** Bu klasördeki özetler **Google Vertex AI Search ile üretildi, yapay zekâ çıktısıdır**. Hata, eksik veya yanlış çıkarım içerebilir; hukuki kullanımda daima kararın kendisine (`kararlar/`) ve AYM'deki özgün metne başvurun. Bu özetler AYM'nin resmî özeti değildir.

- **Kapsam:** karar tarihi 23.12.2025 ile 4.11.2026 arasındaki kararlardan **1.624 özet** ve **1.624 kararın 12.255 metin parçası**.
- **Üretim:** Karar metinleri Google Vertex AI Search'e yüklendi; parçalar Vertex'in düzen ayrıştırıcısıyla (başlık hiyerarşisi korunarak) üretildi, her özet yalnız o kararın parçalarına dayanan bir sorguyla oluşturuldu.

## Dosyalar

- `ozetler/<karar yılı>/<başvuru-no>.json`: `basvuru_no`, `karar_dosyasi`, `kaynak_sha256`, `karar_tarihi`, `birim`, `sonuc`, `ozet` (Markdown), `kaynak_parcalar`, `uretim`. Özetteki `[n]` işaretleri `kaynak_parcalar` listesindeki n. parçayı (1'den başlayarak) gösterir.
- `parcalar/<karar yılı>/<başvuru-no>.jsonl`: her satırda bir parça: `basvuru_no`, `karar_dosyasi`, `kaynak_sha256`, `parca_id`, `sira`, `baslik_hiyerarsisi`, `metin`, `uretim`.
- `kaynak_sha256`, özetin üretildiği karar dosyasının (`kararlar/...md`) SHA-256 değeridir; karar dosyası değişirse özet eskimiş sayılmalıdır.
