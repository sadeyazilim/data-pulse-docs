# Doğruluk kuralları (Accuracy)

Doğruluk kuralları *"Değerler makul mü?"* sorusunu yanıtlar — değerlerin aralık içinde, doğru biçimde, makul uzunlukta ve istatistiksel olarak normal olup olmadığını kontrol eder.

## Range Checks (aralık kontrolleri)

### Column Values Between

Sayısal değerlerin bir aralık içinde olduğunu kontrol eder. Yalnızca minimum, yalnızca maksimum veya her ikisini birden ayarlayabilirsiniz. *Kapsam: COLUMN*

| Ayar | Anlamı |
|---|---|
| **Column Name** \* | Kontrol edilecek kolon. |
| **Minimum Value** | İzin verilen en düşük değer. |
| **Maximum Value** | İzin verilen en yüksek değer. |
| **Strict Minimum** | Açık: değerler minimumdan **büyük** olmalıdır (eşit olamaz). |
| **Strict Maximum** | Açık: değerler maksimumdan **küçük** olmalıdır (eşit olamaz). |
| **Success Threshold** | Aralık içinde olması gereken satırların oranı. |

**Örnek:** `discount_rate`, `0` ile `0.5` arasında olmalıdır.

### Column Values Between (Conditional)

**Column Values Between** gibidir, ancak yalnızca bir [satır koşulu](../rule-settings.md#row-condition) ile eşleşen satırlar için geçerlidir. Ayarlar: aynıları, ek olarak **Row Condition** \*.

**Örnek:** `segment` `IN` `PREMIUM`, `GOLD` olan satırlarda `credit_limit` 1.000 ile 50.000 arasında olmalıdır.

## Pattern Matching (desen eşleştirme)

### Column Values Match Regex

Her değerin bir düzenli ifadeyle (regex) eşleştiğini kontrol eder. *Kapsam: COLUMN*

| Ayar | Anlamı |
|---|---|
| **Column Name** \* | Kontrol edilecek kolon. |
| **Regex Pattern** \* | Değerlerin eşleşmesi gereken düzenli ifade. |
| **Success Threshold** | Eşleşmesi gereken satırların oranı. |

**Örnek:** `iban`, `^TR[0-9]{24}$` ile eşleşmelidir.

### Column Values Not Match Regex

Hiçbir değerin yasaklı bir düzenli ifadeyle eşleşmediğini kontrol eder. Ayarlar: **Column Name** \*, **Regex Pattern** \*, **Success Threshold**.

**Örnek:** `phone` harf içermemelidir: `[A-Za-z]`.

### Column Values Match Regex List

Değerleri birden fazla düzenli ifadeyle karşılaştırır. *Kapsam: COLUMN*

| Ayar | Anlamı |
|---|---|
| **Column Name** \* | Kontrol edilecek kolon. |
| **Regex Patterns** \* | Bir veya daha fazla desen (her birinden sonra ++enter++ tuşuna basın). |
| **Match Strategy** | `any`: değer en az bir desenle eşleşmelidir. `all`: her desenle eşleşmelidir. Varsayılan `any`. |
| **Success Threshold** | Eşleşmesi gereken satırların oranı. |

**Örnek:** `phone`, cep telefonu veya sabit hat biçimlerinden biriyle eşleşir.

### Column Values Not Match Regex List

Değerlerin birden fazla düzenli ifadeden **hiçbiriyle** eşleşmediğini kontrol eder. Ayarlar: **Column Name** \*, **Regex Patterns** \*, **Success Threshold**.

### Column Values Match Like Pattern

Değerleri bir SQL LIKE deseniyle karşılaştırır; burada `%` *herhangi bir karakter dizisi*, `_` ise *tam olarak bir karakter* anlamına gelir. *Kapsam: COLUMN*

| Ayar | Anlamı |
|---|---|
| **Column Name** \* | Kontrol edilecek kolon. |
| **LIKE Pattern** \* | Örneğin `INV-%`. |
| **Success Threshold** | Eşleşmesi gereken satırların oranı. |

**Örnek:** fatura numaraları `INV-` ile başlar.

### Column Values Not Match Like Pattern

Değerlerin bir LIKE deseniyle **eşleşmediğini** kontrol eder. Ayarlar: **Column Name** \*, **LIKE Pattern** \*, **Success Threshold**.

**Örnek:** `email`, `%@example.com` ile bitmemelidir.

### Column Values Match Like Pattern List

Değerleri birden fazla LIKE deseniyle karşılaştırır. Ayarlar: **Column Name** \*, **LIKE Patterns** \*, **Match Strategy** (`any` / `all`). Bu kuralda Success Threshold yoktur.

## String Validation (metin doğrulama)

### Column Value Lengths Between

Metin değerlerinin uzunluğunun bir aralık içinde olduğunu kontrol eder. *Kapsam: COLUMN*

| Ayar | Anlamı |
|---|---|
| **Column Name** \* | Kontrol edilecek kolon. |
| **Min Length** \* | İzin verilen en kısa uzunluk. |
| **Max Length** \* | İzin verilen en uzun uzunluk. |
| **Success Threshold** | Kurala uyması gereken satırların oranı. |

**Örnek:** `customer_name` 2 ile 100 karakter arasında olmalıdır.

### Column Value Lengths Equal

Metin değerlerinin tam olarak belirtilen uzunlukta olduğunu kontrol eder. Ayarlar: **Column Name** \*, **Expected Length** \*, **Success Threshold**.

**Örnek:** tam olarak 11 karakterden oluşan bir ulusal kimlik numarası.

### Column Value Lengths Between (Conditional) · Column Value Lengths Equal (Conditional)

Yukarıdakilerle aynıdır, ancak yalnızca bir [satır koşulu](../rule-settings.md#row-condition) ile eşleşen satırlar için geçerlidir. Ayarlar: aynıları, ek olarak **Row Condition** \*.

## Statistical Profiling (istatistiksel profilleme)

Bu kurallar kolonun tamamına ait bir istatistiği kontrol eder.

| Kural | Kontrol ettiği… | Ayarlar |
|---|---|---|
| **Column Mean Between** | ortalamanın bir aralık içinde olduğu | **Column Name** \*, **Minimum Mean** \*, **Maximum Mean** \* |
| **Column Median Between** | medyanın bir aralık içinde olduğu | **Column Name** \*, **Minimum Median** \*, **Maximum Median** \* |
| **Column Sum Between** | toplamın bir aralık içinde olduğu | **Column Name** \*, **Minimum Sum** \*, **Maximum Sum** \* |
| **Column Stdev Between** | standart sapmanın bir aralık içinde olduğu | **Column Name** \*, **Minimum Stdev** \*, **Maximum Stdev** \* |
| **Column Min Between** | en küçük değerin bir aralık içinde olduğu | **Column Name** \*, **Min Bound** \*, **Max Bound** \* |
| **Column Max Between** | en büyük değerin bir aralık içinde olduğu | **Column Name** \*, **Min Bound** \*, **Max Bound** \* |

**Örnek:** günlük ortalama `order_amount` 150 ile 400 arasında kalmalıdır; ani bir sıçrama bir yükleme hatasına işaret eder.

### Column Z-Score Below

Aykırı değerleri işaretler: ortalamadan belirli bir standart sapma sayısından daha fazla uzaklaşan değerler. *Kapsam: COLUMN*

| Ayar | Anlamı |
|---|---|
| **Column Name** \* | Kontrol edilecek kolon. |
| **Z-Score Threshold** \* | Kaç standart sapmanın aykırı değer sayılacağı. Varsayılan 3. |
| **Double Sided** | Açık (varsayılan): ortalamanın çok üstündeki **veya** çok altındaki değerleri işaretler. Kapalı: yalnızca çok üstündeki değerleri işaretler. |
| **Success Threshold** | Aykırı değer olmaması gereken satırların oranı. |

### Column Quantile Values Between

Bir kolonun seçilen yüzdelik dilimlerinin belirtilen aralıklar içinde olduğunu kontrol eder. *Kapsam: COLUMN*

| Ayar | Anlamı |
|---|---|
| **Column Name** \* | Kontrol edilecek kolon. |
| **Quantile Ranges** \* | Her yüzdelik dilim için izin verilen aralığı içeren bir satır. Ayrıntılar için [Kantil aralıkları](../rule-settings.md#quantile-ranges) sayfasına bakın. |

**Örnek:** `delivery_days` kolonunun medyanı (0.5) 1 ile 3 arasında, 95. yüzdelik dilimi (0.95) ise en fazla 10 olmalıdır.

## İlgili sayfalar

- [Ortak kural ayarları](../rule-settings.md)
- [Süite kural ekleme](../../guides/add-rules.md)
