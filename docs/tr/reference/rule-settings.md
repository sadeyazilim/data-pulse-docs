# Ortak kural ayarları

Bu ayarlar birçok kuralda bulunur. [Kural kataloğu](rules/index.md) içindeki her kural sayfası, hangilerini kullandığını listeler.

## Kural adı, açıklama ve öncelik

Her kuralda şunlar bulunur:

| Ayar | Anlamı |
|---|---|
| **Kural adı** \* | Sonuçlarda ve bildirimlerde gösterilir. Kural tanımının adıyla doldurulur; kuralın neyi koruduğunu anlatacak şekilde değiştirin. |
| **Açıklama** | İsteğe bağlı açıklama. |
| **Öncelik** | 1 (düşük) ile 10 (yüksek) arası. Varsayılan 5. Raporlarda kullanılır. |
| **Aktif / Pasif** | Düzenleme sırasında gösterilir. Pasif kurallar çalıştırılmaz. |

## Başarı eşiği {#success-threshold}

**Success Threshold** (başarı eşiği), kuralın başarılı sayılması için kurala uyması gereken satırların oranıdır. 0 ile 1 arasında, 0,01'lik adımlarla bir kaydırıcıyla ayarlanır.

| Değer | Anlamı |
|---|---|
| `1` (varsayılan) | Her satır kurala uymalıdır. |
| `0.99` | Satırların en fazla %1'i kuralı ihlal edebilir. |
| `0.95` | Satırların en fazla %5'i kuralı ihlal edebilir. |
| `0` | Kural her zaman başarılı olur; yalnızca ölçüm için kullanın. |

**Column Values Not Null** kuralında eşik, dolu olması gereken oranı; **Column Values Null** kuralında ise boş olması gereken oranı ifade eder. Koşullu kurallarda yalnızca koşulla eşleşen satırlar sayılır.

Bir kural eşik sayesinde başarılı olsa bile, sonuçta kuralı ihlal eden satır sayısı **Beklenmeyen** altında yine gösterilir.

## Satır koşulu {#row-condition}

Koşullu kurallarda, kontrolü eşleşen satırlarla sınırlayan bir **Row Condition** (satır koşulu) bulunur. Her satırda bir **Kolon**, bir **Operatör** ve bir **Değer** vardır; birden fazla satır **Birleştirme** ile **AND** veya **OR** kullanılarak bağlanır.

| Operatör | Değer |
|---|---|
| `=` `!=` `>` `<` `>=` `<=` | tek değer |
| `IN` `NOT IN` | birden fazla değer |
| `IS NULL` `IS NOT NULL` | değer yok |

Koşul kolonu boş olan satırlar hiçbir karşılaştırmayla eşleşmez; bu satırları da dahil etmek istiyorsanız açıkça `IS NULL` ekleyin. Hiçbir satır eşleşmezse kural başarılı olur. Ayrıntılı kılavuz: [Yalnızca bazı satırları kontrol etme](../guides/conditional-rules.md).

## Değer listeleri

**Allowed Values**, **Forbidden Values**, **Regex Patterns**, **LIKE Patterns** ve **Allowed Types** gibi alanlar bir liste alır. Bir değer yazıp ++enter++ tuşuna basın; değer bir etikete dönüşür. Kaldırmak için etiketteki × işaretine tıklayın. Değerler, yazıldıkları şekliyle metin olarak karşılaştırılır — büyük ve küçük harflere dikkat edin.

## Değer çiftleri {#value-pairs}

**Allowed Value Pairs** (*Column Pair Values In Set* kuralında), geçerli kombinasyonların tablosudur. Her satırda Kolon A için bir hücre ve Kolon B için bir hücre bulunur; hücreler seçilen kolon adlarıyla etiketlenir.

- **Çift Ekle** bir satır ekler; × (**Çifti Kaldır**) bir satırı kaldırır.
- Her hücreye bir değer girilmelidir. Değerlerin başındaki ve sonundaki boşluklar kaldırılır.
- Aynı çift iki kez listelenemez (**Bu çift başka bir satırda zaten var**).

## Kantil aralıkları {#quantile-ranges}

**Quantile Ranges** (*Column Quantile Values Between* kuralında), her yüzdelik dilim için bir satır içeren bir tablodur:

| Hücre | Anlamı |
|---|---|
| **Kantil (0-1)** | Yüzdelik dilim; örneğin medyan için `0.5`, 95. yüzdelik dilim için `0.95`. |
| **Minimum** | O yüzdelik dilimde izin verilen en düşük değer. Alt sınır olmaması için boş bırakın. |
| **Maksimum** | İzin verilen en yüksek değer. Üst sınır olmaması için boş bırakın. Minimumdan küçük olamaz. |

Her satırda minimum, maksimum veya ikisi birden girilmelidir; aksi halde **Minimum veya maksimum girin** mesajını görürsünüz. Her kantil yalnızca bir kez kullanılabilir.

## Eşleştirme stratejisi

Birden fazla desen içeren kurallarda bir **Match Strategy** (eşleştirme stratejisi) bulunur:

- `any` (varsayılan) — değer en az bir desenle eşleşmelidir,
- `all` — değer her desenle eşleşmelidir.

## İlgili sayfalar

- [Kural kataloğu](rules/index.md)
- [Süite kural ekleme](../guides/add-rules.md)
