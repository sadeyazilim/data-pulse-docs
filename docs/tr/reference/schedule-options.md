# Zamanlama seçenekleri

Bu sayfada, iş zamanlama formundaki her **Tetikleme periyodu** ve tam olarak ne zaman tetiklendiği açıklanır. Adımlar için [İşi zamanlama](../guides/jobs/schedule-job.md) sayfasına bakın.

## Saat dilimi

Tetikleme saatleri platformun zamanlama saat dilimini kullanır — yöneticiniz aksini belirtmedikçe Türkiye saati (UTC+03:00). **Başlangıç tarihi** ve **Bitiş tarihi** bilgisayarınızın yerel saatine göre girilir ve gösterilir.

## Tetikleme periyotları

| Tetikleme periyodu | Alanlar | Tetiklenme |
|---|---|---|
| **Günlük** | **Tetikleme zamanı** | her gün o saatte |
| **Haftalık** | **Haftanın günleri**, **Tetikleme zamanı** | seçilen hafta günlerinde o saatte; en az bir gün seçilmelidir |
| **Aylık** | **Ayın günü** (1–31 arasından bir veya daha fazlası), **Tetikleme zamanı** | seçilen günlerde o saatte |
| **Yıllık** | **Ay (1-12)**, **Ayın günü**, **Tetikleme zamanı** | her yıl o ayın seçilen günlerinde |
| **Her dakika** | — | her dakika |
| **Her N dakika** | **Aralık (dakika, 1–59)** | her saatin N'nin katı olan dakikalarında |
| **Her N saat** | **Aralık (saat, 1–23)** | günün N'nin katı olan saatlerinde, saat başında |

Yeni bir zamanlamanın varsayılanı 09:00'da **Günlük** tetiklemedir.

### "Her N" nasıl sayılır

**Her N dakika** her saat başında yeniden başlar:

| N | Tetiklenme |
|---|---|
| 5 | :00, :05, :10, … :55 |
| 15 | :00, :15, :30, :45 |
| 7 | :00, :07, :14, … :56, ardından yine :00 |

**Her N saat** gece yarısında yeniden başlar:

| N | Tetiklenme |
|---|---|
| 6 | 00:00, 06:00, 12:00, 18:00 |
| 5 | 00:00, 05:00, 10:00, 15:00, 20:00 |

Eşit aralıklar için 60'ı (dakika) veya 24'ü (saat) tam bölen bir N seçin.

### Var olmayan günler

29, 30 veya 31. gün için ayarlanmış aylık veya yıllık bir zamanlama, o günün bulunmadığı aylarda tetiklenmez.

## Başlangıç ve bitiş tarihleri

| Alan | Kurallar |
|---|---|
| **Başlangıç tarihi** | Zorunludur. Zamanlama yalnızca bu andan sonra tetiklenir. Varsayılanı şu andır. |
| **Bitiş tarihi (opsiyonel)** | Başlangıç tarihinden sonra olmalıdır. Bu andan sonra zamanlama tetiklenmez. Boş bırakılırsa bitiş yoktur. |

## Zamanlamaların tabloda görünümü

| Tablodaki örnek | Anlamı |
|---|---|
| Günlük · 07:00 · Her gün | her gün 07:00'de |
| Haftalık · 07:00 · Pzt–Cum | hafta içi her gün 07:00'de |
| Haftalık · 09:00 · Pzt, Çar | pazartesi ve çarşamba günleri 09:00'da |
| Aylık · 06:00 · Ayın günü: 1, 15 | ayın 1'inde ve 15'inde 06:00'da |
| Yıllık · 23:00 · 12. ay, 31. gün | 31 Aralık'ta 23:00'te |
| Her 5 dakikada bir | her 5 dakikada bir |
| Her 6 saatte bir | 00:00, 06:00, 12:00, 18:00 |

## İlgili sayfalar

- [İşi zamanlama](../guides/jobs/schedule-job.md)
- [Sistem zamanlanmış görevleri](../administration/system-scheduled-tasks.md)
