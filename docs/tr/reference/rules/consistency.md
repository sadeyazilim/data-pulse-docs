# Tutarlılık kuralları (Consistency)

Tutarlılık kuralları *"Değerler birbiriyle uyumlu mu?"* sorusunu yanıtlar — iki kolon arasında, birden fazla kolon arasında, beklenen tablo yapısıyla veya diğer tablolarla uyumu kontrol eder.

## Column Pair Comparison (kolon çifti karşılaştırması)

### Column Pair Values A Greater Than B

Her satırda A kolonunun B kolonundan büyük olduğunu kontrol eder. *Kapsam: COLUMN_PAIR*

| Ayar | Anlamı |
|---|---|
| **Column A (Greater)** \* | Büyük olması gereken kolon. |
| **Column B (Lesser)** \* | Küçük olması gereken kolon. |
| **Allow Equal** | Açık: eşit değerler kabul edilir (A ≥ B). |
| **Success Threshold** | Kurala uyması gereken satırların oranı. |

**Örnek:** `delivery_date`, `order_date` tarihinden sonra olmalıdır.

### Column Pair Values Equal

Her satırda iki kolonun aynı değeri taşıdığını kontrol eder. Ayarlar: **Column A** \*, **Column B** \*, **Success Threshold**.

**Örnek:** `invoice_total`, `payment_total` değerine eşittir.

### Column Pair Values In Set

İki kolonun her kombinasyonunun izin verilen çiftlerden biri olduğunu kontrol eder. *Kapsam: COLUMN_PAIR*

| Ayar | Anlamı |
|---|---|
| **Column A** \* | Birinci kolon. |
| **Column B** \* | İkinci kolon. |
| **Allowed Value Pairs** \* | Geçerli kombinasyonlar. Ayrıntılar için [Değer çiftleri](../rule-settings.md#value-pairs) sayfasına bakın. |
| **Success Threshold** | Kurala uyması gereken satırların oranı. |

**Örnek:** `country` / `currency`, `TR`/`TRY`, `DE`/`EUR`, `US`/`USD` çiftlerinden biri olmalıdır.

## Table Schema Checks (tablo şeması kontrolleri)

### Table Columns Match Set

Tablonun beklenen kolonlara, sıradan bağımsız olarak sahip olduğunu kontrol eder. *Kapsam: TABLE*

| Ayar | Anlamı |
|---|---|
| **Expected Columns** \* | Tabloda bulunması gereken kolonlar. |
| **Exact Match** | Açık (varsayılan): tabloda tam olarak bu kolonlar bulunmalıdır. Kapalı: tabloda en az bu kolonlar bulunmalıdır. |

### Table Columns Match Ordered List

Tablonun kolonlarının tam olarak bunlar olduğunu ve bu sırada bulunduğunu kontrol eder. *Kapsam: TABLE*

| Ayar | Anlamı |
|---|---|
| **Ordered Column List** \* | Beklenen sıralarıyla kolonlar. |

**Örnek:** bir dosya dışa aktarımı sabit bir kolon sırasına bağlıdır.

## Multicolumn Checks (çoklu kolon kontrolleri)

### Compound Columns Unique {#compound-columns-unique}

Birden fazla kolonun kombinasyonunun benzersiz olduğunu kontrol eder — hiçbir iki satır aynı kombinasyonu paylaşmaz. *Kapsam: COLUMN_LIST*

| Ayar | Anlamı |
|---|---|
| **Columns** \* | İki veya daha fazla kolon. |

**Örnek:** `customer_id` + `account_no` benzersiz olmalıdır.

### Compound Columns Unique (Conditional)

**Compound Columns Unique** gibidir, ancak yalnızca bir [satır koşulu](../rule-settings.md#row-condition) ile eşleşen satırlar arasında geçerlidir. Ayarlar: **Columns** \*, **Row Condition** \*.

### Select Column Values Unique Within Record

Her satırda, seçilen kolonların hepsinin farklı değerler taşıdığını kontrol eder. *Kapsam: COLUMN_LIST*

| Ayar | Anlamı |
|---|---|
| **Columns** \* | İki veya daha fazla kolon. |

**Örnek:** `primary_phone`, `secondary_phone` ve `work_phone` aynı numarayı tekrarlamamalıdır.

### Multicolumn Sum Equal

Her satırda seçilen kolonların toplamının belirtilen bir değere eşit olduğunu kontrol eder. *Kapsam: COLUMN_LIST*

| Ayar | Anlamı |
|---|---|
| **Columns** \* | İki veya daha fazla sayısal kolon. |
| **Expected Sum** \* | Kolonların toplamının eşit olması gereken değer. |

**Örnek:** `share_a` + `share_b` + `share_c` = 100.

## Native Query (yerel sorgu) {#native-query}

### Table Row Count Equal Other Table

Tablonun, aynı veri kaynağındaki başka bir tabloyla aynı sayıda satıra sahip olduğunu kontrol eder. *Kapsam: TABLE*

| Ayar | Anlamı |
|---|---|
| **Other Table Name** \* | Karşılaştırılacak tablo. |

**Örnek:** gece yüklemesinden sonra `dwh.fact_orders` tablosunda `staging.orders` kadar satır olmalıdır.

### Query Row Count

Süitin tablosunda, oluşturduğunuz koşullara uyan satırları sayar ve bu sayıyı beklenen değerle karşılaştırır. SQL yazmanız gerekmez. *Kapsam: QUERY*

| Ayar | Anlamı |
|---|---|
| **Conditions** \* | Her biri **Kolon**, **Operatör** ve **Değer**'den oluşan bir veya daha fazla satır. Satır koşulu gibi çalışır; ayrıntılar için [Koşul oluşturma](../../guides/conditional-rules.md#build-a-condition) bölümüne bakın. |
| **Combine With** \* | **AND**: satır tüm koşullara uymalıdır. **OR**: satır en az bir koşula uymalıdır. Varsayılan **AND**. |
| **Aggregation** \* | **COUNT** (sabit). |
| **Operator** \* | Sayının **Expected Count** ile nasıl karşılaştırılacağı: `=`, `!=`, `>`, `<`, `>=`, `<=`. Varsayılan `=`. |
| **Expected Count** \* | Beklenen eşleşen satır sayısı. |

**Örnek:** askıya alınmış havale olmamalıdır: `status` `=` `SUSPENDED`, **Operator** `=`, **Expected Count** `0`.

### Query Value Frequency

Tablodaki satırların ne kadarının oluşturduğunuz koşullara uyduğunu hesaplar ve bu oranı bir eşikle karşılaştırır. SQL yazmanız gerekmez. *Kapsam: QUERY*

| Ayar | Anlamı |
|---|---|
| **Conditions** \* | **Query Row Count**'taki gibi, her biri **Kolon**, **Operatör** ve **Değer**'den oluşan bir veya daha fazla satır. |
| **Combine With** \* | **AND** veya **OR**. Varsayılan **AND**. |
| **Aggregation** \* | **FREQUENCY** (sabit). |
| **Operator** \* | Oranın **Frequency Threshold** ile nasıl karşılaştırılacağı. Varsayılan `<=`. |
| **Frequency Threshold** \* | `0` ile `1` arasında bir oran; örneğin %5 için `0.05`. |

**Örnek:** başarısız ödemelerin oranı %5'i geçmemelidir: `payment_status` `=` `FAILED`, **Operator** `<=`, **Frequency Threshold** `0.05`.

## İlgili sayfalar

- [Ortak kural ayarları](../rule-settings.md)
- [Yalnızca bazı satırları kontrol etme (koşullu kurallar)](../../guides/conditional-rules.md)
