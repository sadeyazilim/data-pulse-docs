# Yalnızca bazı satırları kontrol etme (koşullu kurallar)

Bazen bir kural tablonun yalnızca bir bölümü için anlamlıdır. Örneğin *"closing_date boş olmalıdır"* kuralı yalnızca **açık** hesaplar için geçerlidir. Koşullu kurallar bir **Row Condition** (satır koşulu) eklemenizi sağlar; böylece kural yalnızca bu koşula uyan satırları kontrol eder.

## Ön koşullar

- [Süite kural ekleme](add-rules.md#prerequisites) sayfasındaki tüm ön koşullar.

## Hangi kurallarda koşul vardır

Adı **(Conditional)** ile biten kural tanımlarında bir **Row Condition** alanı bulunur; örneğin:

- Column Values Not Null (Conditional), Column Values Null (Conditional)
- Column Values Between (Conditional)
- Column Value Lengths Between (Conditional), Column Value Lengths Equal (Conditional)
- Column Values In Set (Conditional), Column Values Not In Set (Conditional)
- Column Values Unique (Conditional)
- Compound Columns Unique (Conditional)

Tamamı [Kural kataloğu](../reference/rules/index.md) sayfasında listelenir.

## Koşul oluşturma {#build-a-condition}

1. Bir kural ekleyin ve **(Conditional)** ile biten bir kural tanımı seçin.
2. **Row Condition** bölümünde ilk satırı doldurun:
    - **Kolon**: test edilecek kolon.
    - **Operatör**: nasıl karşılaştırılacağı (aşağıdaki tabloya bakın).
    - **Değer**: neyle karşılaştırılacağı.
3. Başka bir satır eklemek için <span class="ui">Koşul Ekle</span> düğmesine tıklayın. Bir satırı kaldırmak için × (**Koşulu Kaldır**) işaretine tıklayın.
4. İki veya daha fazla satır olduğunda **Birleştirme** seçeneğini belirleyin:
    - **AND**: bir satır **her** koşul satırına uymalıdır.
    - **OR**: bir satır **en az bir** koşul satırına uymalıdır.
5. Kuralın geri kalanını doldurun ve <span class="ui">Kaydet</span> düğmesine tıklayın.

### Operatörler

| Operatör | Anlamı | Değer |
|---|---|---|
| `=` | eşittir | tek değer |
| `!=` | eşit değildir | tek değer |
| `>` `<` `>=` `<=` | büyüktür / küçüktür (veya eşittir) | tek değer |
| `IN` | değerlerden birine eşittir | birden fazla değer; her birinden sonra ++enter++ tuşuna basın |
| `NOT IN` | değerlerden hiçbirine eşit değildir | birden fazla değer; her birinden sonra ++enter++ tuşuna basın |
| `IS NULL` | kolon boştur | yok (**Değer gerekmez**) |
| `IS NOT NULL` | kolon boş değildir | yok (**Değer gerekmez**) |

## Örnek

*Her **aktif** müşterinin bir e-posta adresi olmalıdır.*

| Alan | Değer |
|---|---|
| Kural tanımı | Column Values Not Null (Conditional) |
| Column Name | `email` |
| Row Condition | `status` `=` `ACTIVE` |
| Success Threshold | `1` |

*2024'ten sonra kaydolan premium veya gold müşterilerin kredi limiti 1.000 ile 50.000 arasında olmalıdır.*

| Alan | Değer |
|---|---|
| Kural tanımı | Column Values Between (Conditional) |
| Column Name | `credit_limit` |
| Row Condition | `segment` `IN` `PREMIUM`, `GOLD` **AND** `signup_date` `>=` `2024-01-01` |
| Minimum Value / Maximum Value | `1000` / `50000` |

## Bilmeniz gerekenler

- **Boş değerler hiçbir karşılaştırmayla eşleşmez.** Koşul kolonu boş olan bir satır `=`, `!=`, `IN` veya `NOT IN` ile eşleşmez. Bu tür satırları dahil etmek istiyorsanız `IS NULL` içeren bir satır ekleyin ve **OR** ile birleştirin.
- **Eşleşen satır yoksa kural başarılı olur.** Hiçbir satır koşula uymuyorsa kontrol edilecek bir şey yoktur.
- **Success Threshold yalnızca eşleşen satırları sayar.** 0.95, *eşleşen* satırların %95'inin kurala uyması gerektiği anlamına gelir.

## Sorun giderme

| Mesaj | Ne yapmalı |
|---|---|
| **Kolon zorunludur** | Her koşul satırında bir kolon seçin. |
| **Değer zorunludur** | Bir değer girin veya `IS NULL` / `IS NOT NULL` operatörüne geçin. |
| Kural başarılı oluyor ama başarısızlık bekliyordunuz | Koşula uyan satır olup olmadığını kontrol edin; koşul kolonu boş olan satırlar eşleşmez. |

## İlgili sayfalar

- [Süite kural ekleme](add-rules.md)
- [Ortak kural ayarları](../reference/rule-settings.md#row-condition)
