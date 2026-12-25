# Temel kavramlar

Bu sayfa, Data Pulse'ın her yerinde karşılaşacağınız terimleri açıklar. [Sözlük](../help/glossary.md) sayfasında daha kısa, alfabetik bir liste bulunur.

## Alan

Alan, bir iş birimi için ayrılmış çalışma alanıdır; örneğin *Finans* veya *Müşteri Verisi*. Veri kaynakları, süitler, işler, çalıştırma sonuçları ve raporların tümü bir alana aittir.

Yalnızca atandığınız alanları görürsünüz. Sol menünün altındaki **Bağlam Alanı** seçicisi hangi alanda çalıştığınızı belirler; tüm listeler ve raporlar bu seçime göre gösterilir. Ayrıntılar için [Giriş yapma ve ekranı tanıma](signing-in.md#choose-your-context-domain) sayfasına bakın.

## Veri kaynağı (kaynak bağlantısı)

Veri kaynağı, veritabanlarınızdan birine (örneğin bir PostgreSQL veya SQL Server veritabanına) ait kaydedilmiş bir bağlantıdır. Data Pulse'ın verinizi okumak için kullandığı adresi, veritabanı adını ve kimlik bilgilerini içerir.

Bir veri kaynağı kaydedildikten sonra Data Pulse bu kaynağın **tablo ve kolon** listesini (*metadata*) okur. Süitlerdeki ve kurallardaki tablo ve kolon seçicileri bu listeden doldurulur. Ayrıntılar için [Veri kaynağı bağlama](../guides/connect-data-source.md) sayfasına bakın.

## Süit

Süit, **tek bir tablo** için yapılan kontrollerin kümesidir. Bir süit şunları içerir:

- veri kaynağı ve **hedef tablo**,
- 1 (düşük) ile 10 (yüksek) arasında bir **öncelik**,
- bu tabloya karşı çalıştırılacak **kurallar**.

Süit tek başına çalışmaz; bir işin parçası olarak çalışır. Ayrıntılar için [Süit oluşturma](../guides/create-suite.md) sayfasına bakın.

## Kural ve kural tanımı

**Kural tanımı**, [Kural Kütüphanesi](../reference/rules/index.md)'ndeki hazır bir kontrol türüdür; örneğin *Column Values Not Null* veya *Column Values Between*.

**Kural**, bir süite eklenmiş ve sizin ayarlarınızla (kolon, sınırlar, izin verilen değerler vb.) doldurulmuş bir kural tanımıdır. Her kuralın ayrıca bir adı, bir açıklaması, bir önceliği ve Aktif/Pasif durumu vardır.

Kural tanımları beş **kategori tipinde** gruplanır. Kategori tipleri uygulamada İngilizce adlarıyla görünür:

| Kategori tipi | Yanıtladığı soru |
|---|---|
| **Completeness** (bütünlük) | Veri yerinde mi? (kolonlar mevcut mu, değerler boş değil mi, satır sayıları) |
| **Accuracy** (doğruluk) | Değerler makul mü? (aralıklar, desenler, uzunluklar, istatistikler) |
| **Consistency** (tutarlılık) | Değerler birbiriyle uyumlu mu? (kolon çiftleri, şema, kombinasyonlar, koşullu satır sayıları) |
| **Validity** (geçerlilik) | Değerler doğru tipte ve izin verilen küme içinde mi? |
| **Uniqueness** (benzersizlik) | Benzersiz olması gereken değerler benzersiz mi? |

Bir kuraldaki değişikliği her kaydettiğinizde kuralın **sürümü** bir artar (v1, v2, …). Çalıştırma sonuçları hangi sürümün kullanıldığını saklar.

## İş

İş, birlikte çalışan süitlerden oluşan bir gruptur. Bir işin şunları vardır:

- bir veya daha fazla **atanmış süit** (bir süit birden fazla işe atanabilir),
- işi otomatik olarak başlatan sıfır veya daha fazla **zamanlama**,
- çalıştırmalar hakkında kişileri bilgilendiren isteğe bağlı **bildirim kuralları**.

Bir iş ya **Aktif** ya da **Pasif** durumdadır. Pasif işler ne zamanlamayla ne de elle çalışır. Ayrıntılar için [İş oluşturma ve süit atama](../guides/jobs/create-job.md) sayfasına bakın.

## Zamanlama

Zamanlama, bir işin ne zaman çalışacağını belirler: bir başlangıç tarihi ile isteğe bağlı bir bitiş tarihi arasında her N dakikada, her N saatte, günlük, haftalık, aylık veya yıllık. Bir işin birden fazla zamanlaması olabilir. Ayrıntılar için [İşi zamanlama](../guides/jobs/schedule-job.md) sayfasına bakın.

## Çalıştırma

Çalıştırma, bir işin tek bir yürütülmesidir. Şunları kaydeder:

- nasıl başlatıldığı: **Zamanlanmış**, **Manuel** veya **API**,
- başlangıç zamanı, bitiş zamanı ve süresi,
- bir **durum** (örneğin <span class="chip chip--ok">Başarılı</span> veya <span class="chip chip--fail">Başarısız</span>),
- her süitin ve her kuralın sonucu.

Ayrıntılar için [Çalıştırma sonuçlarını inceleme](../guides/jobs/review-results.md) ve [Çalıştırma ve sonuç durumları](../reference/statuses.md) sayfalarına bakın.

## Başarılı, başarısız ve hata

Bir çalıştırmadaki her kural üç şekilde sonuçlanabilir:

| Sonuç | Anlamı |
|---|---|
| **Başarılı** | Veri kurala uydu. |
| **Başarısız** | Kontrol çalıştı ve veri kurala **uymadı**. Bu bir veri sorunudur. |
| **Hata** | Kontrol tamamlanamadı; örneğin veritabanına ulaşılamadı veya bir sorgu geçersizdi. Bu teknik bir sorundur, veri hakkında bir değerlendirme değildir. |

## Başarı eşiği

Birçok kuralın 0 ile 1 arasında bir **Success Threshold** (başarı eşiği) alanı vardır. Kuralın başarılı sayılması için kurala uyması gereken satırların oranıdır. Varsayılan değer olan 1, her satırın uyması gerektiği anlamına gelir; 0.95 ise satırların en fazla %5'inin kuralı ihlal edebileceği anlamına gelir. Ayrıntılar için [Ortak kural ayarları](../reference/rule-settings.md#success-threshold) sayfasına bakın.

## Kalite skoru {#quality-score}

Kalite skoru, bir dönemde başarılı veya başarısız sonuç üreten tüm kontroller içinde başarılı olanların yüzdesidir. Hatayla sonuçlanan kontroller hesaba katılmaz. Bir günden uzun dönemlerde günlük skorların ortalamasıdır. Dashboard'da ve raporlarda görünür.

## Öncelik {#priority}

Süitlerin ve kuralların 1 ile 10 arasında bir önceliği vardır. Raporlar bunları şöyle gruplar:

| Öncelik | Raporlardaki etiket | Süit filtrelerindeki etiket |
|---|---|---|
| 8–10 | ÇOK ÖNEMLİ | Yüksek (8-10) |
| 4–7 | ÖNEMLİ | Orta (4-7) |
| 1–3 | GENEL | Düşük (1-3) |

## İlgili sayfalar

- [Giriş yapma ve ekranı tanıma](signing-in.md)
- [İlk kalite kontrolünüz](first-quality-check.md)
- [Sözlük](../help/glossary.md)
