# Kural kataloğu

Bu katalog, bir süite ekleyebileceğiniz tüm kuralları **Kural Kütüphanesi** (**Yönetim → Kural Kütüphanesi**) ile aynı gruplamayla listeler. Kural eklemeyi öğrenmek için [Süite kural ekleme](../../guides/add-rules.md) sayfasına bakın.

| Kategori tipi | Kategoriler | Sayfa |
|---|---|---|
| **Completeness** (bütünlük) | Column Existence · Null Checks · Table & Row Metrics | [Bütünlük](completeness.md) |
| **Accuracy** (doğruluk) | Range Checks · Pattern Matching · String Validation · Statistical Profiling | [Doğruluk](accuracy.md) |
| **Consistency** (tutarlılık) | Column Pair Comparison · Table Schema Checks · Multicolumn Checks · Native Query | [Tutarlılık](consistency.md) |
| **Validity** (geçerlilik) | Type & Parse Checks · Set Membership | [Geçerlilik](validity.md) |
| **Uniqueness** (benzersizlik) | Unique Values · Cardinality | [Benzersizlik](uniqueness.md) |

## Kataloğu okuma

Her kural için şunlar gösterilir:

- **Scope** (kapsam) — kuralın neye baktığı:

    | Kapsam | Anlamı |
    |---|---|
    | COLUMN | tek bir kolon; satır satır veya bir bütün olarak |
    | COLUMN_PAIR | her satırda karşılaştırılan iki kolon |
    | COLUMN_LIST | birlikte ele alınan birden fazla kolon |
    | TABLE | tablonun bütünü (satır sayısı, kolonlar); satır koşulu yoktur |
    | QUERY | oluşturduğunuz koşullara uyan satırlar, tablonun tamamında sayılır |

- **Ayarlar** — kural formundaki alanlar. **\*** zorunlu alanları gösterir.
- **Örnek** — tipik bir kullanım.

Birçok kuralın ortak kullandığı ayarlar — **Success Threshold**, **Row Condition**, değer listeleri — [Ortak kural ayarları](../rule-settings.md) sayfasında bir kez açıklanır.

## Kural Kütüphanesi'nde arama

**Yönetim → Kural Kütüphanesi** sayfasında:

- **Kural ara...** adla ve açıklamayla eşleşir.
- **Tüm Tipler** kategori tipine göre, **Tüm Kategoriler** kategoriye göre filtreler.
- Her kartta kural adı, kategori, kapsam, kısa bir açıklama ve bir kullanım örneği içeren daha uzun bir açıklama gösterilir.
