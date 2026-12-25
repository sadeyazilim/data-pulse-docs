# Geçerlilik kuralları (Validity)

Geçerlilik kuralları *"Değerler doğru tipte ve izin verilen küme içinde mi?"* sorusunu yanıtlar.

## Type & Parse Checks (tip ve ayrıştırma kontrolleri)

### Column Values Of Type

Kolonun veritabanında belirtilen veri tipine sahip olduğunu kontrol eder. *Kapsam: COLUMN*

| Ayar | Anlamı |
|---|---|
| **Column Name** \* | Kontrol edilecek kolon. |
| **Expected Type** \* | Veritabanının bildirdiği şekliyle tip adı, örneğin `TIMESTAMP`. |

### Column Values In Type List

Kolonun veri tipinin birkaç tipten biri olduğunu kontrol eder. *Kapsam: COLUMN*

| Ayar | Anlamı |
|---|---|
| **Column Name** \* | Kontrol edilecek kolon. |
| **Allowed Types** \* | Bir veya daha fazla tip adı (her birinden sonra ++enter++ tuşuna basın), örneğin `INTEGER`, `BIGINT`. |

## Set Membership (küme üyeliği)

### Column Values In Set

Her değerin izin verilen değerlerden biri olduğunu kontrol eder. *Kapsam: COLUMN*

| Ayar | Anlamı |
|---|---|
| **Column Name** \* | Kontrol edilecek kolon. |
| **Allowed Values** \* | İzin verilen değerler (her birinden sonra ++enter++ tuşuna basın). |
| **Success Threshold** | Kurala uyması gereken satırların oranı. |

**Örnek:** `status`, `ACTIVE`, `PASSIVE`, `CLOSED` değerlerinden biridir.

### Column Values Not In Set

Hiçbir değerin yasaklı değerlerden biri olmadığını kontrol eder. Ayarlar: **Column Name** \*, **Forbidden Values** \*, **Success Threshold**.

**Örnek:** `email` hiçbir zaman `test@test.com` veya `noreply@company.com` değildir.

### Column Values In Set (Conditional) · Column Values Not In Set (Conditional)

Yukarıdakilerle aynıdır, ancak yalnızca bir [satır koşulu](../rule-settings.md#row-condition) ile eşleşen satırlar için geçerlidir. Ayarlar: aynıları, ek olarak **Row Condition** \*.

**Örnek:** `country` `=` `TR` olan satırlarda `currency` yalnızca `TRY` olmalıdır.

### Column Distinct Values Equal Set

Kolondaki farklı değerler kümesinin belirtilen kümeyle **tam olarak** aynı olduğunu kontrol eder — eksik de fazla da olmamalıdır. Ayarlar: **Column Name** \*, **Expected Values** \*.

**Örnek:** `region` tam olarak `NORTH`, `SOUTH`, `EAST`, `WEST` değerlerini içerir.

### Column Distinct Values In Set

Kolondaki her farklı değerin belirtilen kümeden geldiğini kontrol eder. Kümedeki değerlerin hepsinin görünmesi gerekmez. Ayarlar: **Column Name** \*, **Valid Values** \*.

### Column Distinct Values Contain Set

Belirtilen değerlerin tümünün kolonda en az bir kez göründüğünü kontrol eder. Başka değerler de bulunabilir. Ayarlar: **Column Name** \*, **Required Values** \*.

**Örnek:** her ürün kategorisinin bugünkü yüklemede en az bir satırı olmalıdır.

## İlgili sayfalar

- [Ortak kural ayarları](../rule-settings.md)
- [Süite kural ekleme](../../guides/add-rules.md)
