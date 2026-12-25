# Raporları kullanma

Data Pulse'ta sol menüdeki **Raporlar** altında altı rapor bulunur. Her biri kaliteye farklı bir açıdan bakar.

## Ön koşullar

- Herhangi bir rol.
- **Bağlam Alanı** bölümünde seçili bir alan.

## Ortak kontroller

Her raporun üst kısmında aynı kontroller bulunur:

| Kontrol | Ne yapar |
|---|---|
| **Başlangıç tarihi**, **Bitiş tarihi** | Dönem. En fazla 366 gün. |
| **Veri Kaynağı** | Yalnızca *Varlık ve Tablo Sağlığı* ve *Veri Kaynağına Göre Sağlık Skorları* raporlarında: raporu tek bir veri kaynağıyla sınırlar. |
| <span class="ui">PDF indir</span> | Raporu alan, dönem ve veri kaynağı filtresiyle birlikte A4 PDF olarak kaydeder. |

Bazı kartlarda **Sıklığa göre / Sağlığa göre** veya **Veri kaynağına göre / Skora göre** gibi bir sıralama anahtarı vardır. **Sağlığa göre** ve **Skora göre** en kötü öğeleri en üste koyar.

## Raporlar

### Kalite Kapsamı

*Kategori, kural ve önem derecesine göre çalışan kontrol sayıları.*

- Önceliğe göre üç kutucuk: **ÇOK ÖNEMLİ** (öncelik 8–10), **ÖNEMLİ** (4–7) ve **GENEL** (1–3); her biri kontrol sayısını ve kaçının başarısız olduğunu gösterir.
- **Kategoriye Göre Frekans**: kural kategorisi başına kontrolleri gösteren bir pasta grafik; her kategorinin payı, skoru ve başarısızlıklarıyla.
- **Kural Tanımına Göre Adet**: en sık çalışan kural tipleri. Sayı, kuralın kaç kez çalıştığını gösterir; çubuğun uzunluğu ve rengi skorunu gösterir.

Önemli tablolarınızın kapsanıp kapsanmadığını ve hangi tür kontrollere dayandığınızı görmek için kullanın.

### Başarılı/Başarısız Dağılımı

*Tamamlanan kontrollerin nihai sonucuna göre dağılımı.*

Kontrolleri duruma göre gösteren bir çubuk grafik: **Başarılı**, **Başarısız**, **Hata** ve **Zaman Aşımı**. Sorunların ne kadarının veri sorunu, ne kadarının teknik sorun olduğunu hızlıca görmek için kullanın.

### Varlık ve Tablo Sağlığı

*Seçili dönem için tablo bazında kontrol sonuçları.*

Veri kaynağına göre gruplanmış, her tablo için bir satır içeren bir tablo; kolonlar: **Kaynak Tablo**, **Toplam**, **Başarılı**, **Başarısız**, **Hata**, **Statü** ve **Skor**. **Veri kaynağına göre** veya **Skora göre** sıralayın.

| Tablo statüsü | Anlamı |
|---|---|
| Başarılı | Her kontrol başarılı oldu. |
| Kısmi Başarısız | Bazı kontroller başarılı, bazıları başarısız oldu. |
| Başarısız | Hiçbir kontrol başarılı olmadı; en az biri başarısız oldu. |
| Kısmi Hata | Bazı kontroller başarılı oldu, bazıları hatayla sonuçlandı. |
| Hata | Hiçbir kontrol başarılı olmadı; en az biri hatayla sonuçlandı. |

İlgilenilmesi gereken tabloları bulmak için kullanın.

### Geçmiş Kalite Trendleri

*Günlük kalite skoru, başarısız ve hata oranı.*

**Skor Trendi** grafiği gün başına **Genel Skor**, **Başarısız Oranı** ve **Hata Oranı** değerlerini gösterir. Altında dönem için **İşlenen Satır**, **Ortalama Skor**, ortalama **Başarısız Oranı** ve ortalama **Hata Oranı** yer alır.

Kalitenin iyileşip iyileşmediğini görmek ve bir sorunun başladığı günü bulmak için kullanın.

### Veri Kaynağına Göre Sağlık Skorları

*Veri kaynağı ve tablo bazında kalite skoru.*

- **Veri kaynağı bazında**: her veri kaynağı için başarılı/başarısız çubuğu, skoru ve kural sayısını gösteren bir satır. **Ada göre** veya **Skora göre** sıralayın.
- **Tablo bazında**: veri kaynağına göre gruplanmış tablolar; **Kural**, **Geçen/Kural** ve **Skor** kolonlarıyla.

Sistemleri birbiriyle karşılaştırmak için kullanın.

### Performans ve Gecikme Tanılaması

*En uzun süren suite çalışmaları.*

En yavaş on süiti saniye cinsinden, her süitin skoruyla birlikte gösteren bir çubuk grafik. İşlerinizi yavaşlatan süitleri (örneğin çok büyük tablolardaki kuralları) bulmak için kullanın.

## Bilmeniz gerekenler

- Rapor rakamları günde bir kez, gece güncellenir. Bugünkü kontroller genellikle ertesi gün görünür.
- Seçtiğiniz dönem dashboard ve tüm raporlar tarafından ortak kullanılır.

## Sorun giderme

| Belirti | Ne yapmalı |
|---|---|
| **Veri bulunamadı** | **Bağlam Alanı**'nı, dönemi ve **Veri Kaynağı** filtresini kontrol edin. |
| **Rapor verisi yüklenemedi … Date range cannot exceed 366 days** | Daha kısa bir dönem seçin. |
| **PDF dosyası oluşturulamadı** | Yeniden deneyin; sorun devam ederse destek ekibinize başvurun. |

## İlgili sayfalar

- [Dashboard'u okuma](dashboard.md)
- [Temel kavramlar: öncelik](../../getting-started/key-concepts.md#priority)
