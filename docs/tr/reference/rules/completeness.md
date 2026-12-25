# Bütünlük kuralları (Completeness)

Bütünlük kuralları *"Veri yerinde mi?"* sorusunu yanıtlar — kolonların var olup olmadığını, değerlerin dolu olup olmadığını ve tabloların beklenen boyutta olup olmadığını kontrol eder.

## Column Existence (kolon varlığı)

### Column Exists

Bir kolonun tabloda var olduğunu ve isteğe bağlı olarak belirli bir konumda bulunduğunu kontrol eder. *Kapsam: COLUMN*

| Ayar | Anlamı |
|---|---|
| **Column Name** \* | Var olması gereken kolon. |
| **Column Index** | 0'dan başlayarak beklenen konum (0 = ilk kolon). Konum kontrolünü atlamak için boş bırakın. |

**Örnek:** bir sürüm geçişinden sonra `interest_rate` kolonunun `accounts` tablosunda 8. kolon olarak bulunduğunu kontrol edin (**Column Index** `7`).

## Null Checks (boş değer kontrolleri)

### Column Values Not Null

Bir kolonda boş (NULL) değer olmadığını kontrol eder. *Kapsam: COLUMN*

| Ayar | Anlamı |
|---|---|
| **Column Name** \* | Kontrol edilecek kolon. |
| **Success Threshold** | Dolu olması gereken satırların oranı. Varsayılan 1 (tümü). |

**Örnek:** `email` her zaman dolu olmalıdır. **Success Threshold** `0.99` ile en fazla %1'i boş olabilir.

### Column Values Null

Bir kolonun boş (NULL) **olduğunu** kontrol eder. *Kapsam: COLUMN*

| Ayar | Anlamı |
|---|---|
| **Column Name** \* | Kontrol edilecek kolon. |
| **Success Threshold** | Boş olması gereken satırların oranı. Varsayılan 1. |

**Örnek:** kullanımdan kaldırılmış `legacy_code` kolonu artık doldurulmamalıdır.

### Column Values Not Null (Conditional)

**Column Values Not Null** gibidir, ancak yalnızca bir [satır koşulu](../rule-settings.md#row-condition) ile eşleşen satırlar için geçerlidir. *Kapsam: COLUMN*

| Ayar | Anlamı |
|---|---|
| **Column Name** \* | Kontrol edilecek kolon. |
| **Row Condition** \* | Hangi satırların kontrol edileceği. |
| **Success Threshold** | Eşleşen satırlardan dolu olması gerekenlerin oranı. |

**Örnek:** `status` `=` `ACTIVE` olan satırlarda `email` dolu olmalıdır.

### Column Values Null (Conditional)

**Column Values Null** gibidir, ancak yalnızca bir satır koşuluyla eşleşen satırlar için geçerlidir. *Kapsam: COLUMN*

| Ayar | Anlamı |
|---|---|
| **Column Name** \* | Kontrol edilecek kolon. |
| **Row Condition** \* | Hangi satırların kontrol edileceği. |
| **Success Threshold** | Eşleşen satırlardan boş olması gerekenlerin oranı. |

**Örnek:** `account_status` `=` `OPEN` olan satırlarda `closing_date` boş olmalıdır.

## Table & Row Metrics (tablo ve satır ölçümleri)

Bu kurallar tabloya bir bütün olarak bakar ve satır koşulu içermez.

### Table Row Count Between

Satır sayısının bir aralık içinde olduğunu kontrol eder. *Kapsam: TABLE*

| Ayar | Anlamı |
|---|---|
| **Minimum Rows** \* | Kabul edilebilir en düşük satır sayısı. |
| **Maximum Rows** \* | Kabul edilebilir en yüksek satır sayısı. |

**Örnek:** günlük yükleme tablosunda 10.000 ile 500.000 arasında satır olmalıdır.

### Table Row Count Equal

Tablonun tam olarak belirtilen sayıda satıra sahip olduğunu kontrol eder. *Kapsam: TABLE*

| Ayar | Anlamı |
|---|---|
| **Expected Row Count** \* | Tam satır sayısı. |

**Örnek:** `currencies` referans tablosunda tam olarak 168 satır olmalıdır.

### Table Column Count Between

Kolon sayısının bir aralık içinde olduğunu kontrol eder. *Kapsam: TABLE*

| Ayar | Anlamı |
|---|---|
| **Minimum Columns** \* | Kabul edilebilir en düşük kolon sayısı. |
| **Maximum Columns** \* | Kabul edilebilir en yüksek kolon sayısı. |

### Table Column Count Equal

Tablonun tam olarak belirtilen sayıda kolona sahip olduğunu kontrol eder. *Kapsam: TABLE*

| Ayar | Anlamı |
|---|---|
| **Expected Column Count** \* | Tam kolon sayısı. |

**Örnek:** bir rapora veri sağlayan tabloya kolon eklendiğini veya tablodan kolon çıkarıldığını tespit edin.

## İlgili sayfalar

- [Ortak kural ayarları](../rule-settings.md)
- [Süite kural ekleme](../../guides/add-rules.md)
