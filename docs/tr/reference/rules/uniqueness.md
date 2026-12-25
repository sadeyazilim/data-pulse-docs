# Benzersizlik kuralları (Uniqueness)

Benzersizlik kuralları *"Değerler olması gereken yerde benzersiz mi ve değer çeşitliliği beklendiği gibi mi?"* sorusunu yanıtlar.

## Unique Values (benzersiz değerler)

### Column Values Unique

Kolonda hiçbir değerin birden fazla kez geçmediğini kontrol eder. *Kapsam: COLUMN*

| Ayar | Anlamı |
|---|---|
| **Column Name** \* | Kontrol edilecek kolon. |
| **Success Threshold** | Benzersiz bir değer taşıması gereken satırların oranı. |

**Örnek:** `customer_no` benzersiz olmalıdır.

### Column Values Unique (Conditional)

**Column Values Unique** gibidir, ancak benzersizlik yalnızca bir [satır koşulu](../rule-settings.md#row-condition) ile eşleşen satırlar arasında kontrol edilir. *Kapsam: COLUMN*

| Ayar | Anlamı |
|---|---|
| **Column Name** \* | Kontrol edilecek kolon. |
| **Row Condition** \* | Benzersizlik için yalnızca koşulla eşleşen satırlar kontrol edilir. |
| **Success Threshold** | Eşleşen satırlardan benzersiz bir değer taşıması gerekenlerin oranı. |

**Örnek:** `status` `=` `ACTIVE` olan satırlar arasında `email` benzersiz olmalıdır (kapatılmış hesaplar bir adresi yeniden kullanabilir).

Bir kolon **kombinasyonunun** benzersiz olduğunu kontrol etmek için [Compound Columns Unique](consistency.md#compound-columns-unique) kuralını kullanın.

## Cardinality (kardinalite)

### Column Unique Value Count Between

Kolondaki farklı değerlerin sayısının bir aralık içinde olduğunu kontrol eder. *Kapsam: COLUMN*

| Ayar | Anlamı |
|---|---|
| **Column Name** \* | Kontrol edilecek kolon. |
| **Min Unique Values** \* | Kabul edilebilir en düşük farklı değer sayısı. |
| **Max Unique Values** \* | Kabul edilebilir en yüksek farklı değer sayısı. |

**Örnek:** `branch_code` 50 ile 80 arasında farklı değere sahiptir.

### Column Proportion Unique Values Between

Farklı değerlerin oranının — farklı değer sayısının satır sayısına bölümünün — bir aralık içinde olduğunu kontrol eder. *Kapsam: COLUMN*

| Ayar | Anlamı |
|---|---|
| **Column Name** \* | Kontrol edilecek kolon. |
| **Minimum Proportion** \* | 0 ile 1 arasında. |
| **Maximum Proportion** \* | 0 ile 1 arasında. |

**Örnek:** `session_id` neredeyse her zaman farklı olmalıdır: `0.98` ile `1` arasında.

## İlgili sayfalar

- [Ortak kural ayarları](../rule-settings.md)
- [Süite kural ekleme](../../guides/add-rules.md)
