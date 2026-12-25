# İşi zamanlama

Zamanlama bir işi otomatik olarak çalıştırır. Bir işin birden fazla zamanlaması olabilir; örneğin biri gün içinde her saat, diğeri gece.

## Ön koşullar

- **Admin** rolü.
- En az bir süiti olan **aktif** bir iş. Ayrıntılar için [İş oluşturma ve süit atama](create-job.md) sayfasına bakın.

## Zamanlama ekleme

1. İşi açın (**Yönetim → İşler**, ardından iş kartına tıklayın).
2. **Zamanlamalar** bölümüne gidin.
3. **Tetikleme periyodu** seçin ve görünen alanları doldurun (aşağıya bakın).
4. **Başlangıç tarihi** belirleyin. Zorunludur ve varsayılan değeri şu andır.
5. İsterseniz **Bitiş tarihi (opsiyonel)** belirleyin. Başlangıç tarihinden sonra olmalıdır. Bitiş olmaması için boş bırakın.
6. <span class="ui">Ekle</span> düğmesine tıklayın.

Yeni zamanlama **Önceki zamanlamalar** tablosunda görünür ve yaklaşık bir dakika içinde geçerli olur.

### Tetikleme periyodu seçenekleri

| Tetikleme periyodu | Alanlar | Örnek |
|---|---|---|
| **Günlük** | **Tetikleme zamanı** | her gün 07:00'de |
| **Haftalık** | **Haftanın günleri**, **Tetikleme zamanı** | Pzt–Cum 07:00'de |
| **Aylık** | **Ayın günü** (bir veya daha fazla), **Tetikleme zamanı** | ayın 1'inde ve 15'inde 06:00'da |
| **Yıllık** | **Ay (1-12)**, **Ayın günü**, **Tetikleme zamanı** | 31 Aralık'ta 23:00'te |
| **Her dakika** | — | her dakika |
| **Her N dakika** | **Aralık (dakika, 1–59)** | her 15 dakikada bir |
| **Her N saat** | **Aralık (saat, 1–23)** | her 6 saatte bir |

"Her N" seçeneklerinin tam olarak ne zaman tetiklendiği dahil tüm ayrıntılar [Zamanlama seçenekleri](../../reference/schedule-options.md) sayfasındadır.

!!! info "Saat dilimi"
    **Tetikleme zamanı**, bilgisayarınız hangi saat dilimini kullanırsa kullansın platformun zamanlama saat dilimini kullanır (yöneticiniz aksini belirtmedikçe Türkiye saati, UTC+03:00). **Başlangıç tarihi** ve **Bitiş tarihi** bilgisayarınızın yerel saatine göre gösterilir.

!!! tip "Günde birkaç kez"
    Bir işin birden fazla zamanlaması olabilir. Bir işi örneğin 08:00'de ve 18:00'de çalıştırmak için iki **Günlük** zamanlama ekleyin.

## Zamanlama ne zaman tetiklenir

Bir zamanlama işi yalnızca şu koşulların **tümü** sağlandığında başlatır:

- zamanlama aktiftir (**Durum** anahtarı açıktır),
- iş aktiftir,
- şu anki zaman **Başlangıç tarihi** ile (varsa) **Bitiş tarihi** arasındadır.

## Önceki zamanlamalar tablosu

| Kolon | Gösterdiği |
|---|---|
| **Tetikleme periyodu** | Günlük, Haftalık, … veya *Her 5 dakikada bir*, *Her 6 saatte bir* |
| **Tetikleme saati** | örneğin `07:00` |
| **Tetikleme günü** | *Her gün*, *Pzt–Cum*, *Ayın günü: 1, 15*, *12. ay, 31. gün* |
| **Başlangıç tarihi**, **Bitiş tarihi (opsiyonel)** | geçerlilik dönemi |
| **Durum** | zamanlamayı duraklatmak veya sürdürmek için anahtar |
| **İşlemler** | **Düzenle** ve **Sil** |

## Zamanlamayı değiştirme, duraklatma veya silme

- **Duraklatma / sürdürme**: satırdaki **Durum** anahtarına tıklayın. Değişiklik hemen kaydedilir.
- **Düzenle**: **Düzenle** düğmesine tıklayın. Zamanlama forma yüklenir ve vurgulanır. Değiştirin ve <span class="ui">Güncelle</span> ya da <span class="ui">İptal</span> düğmesine tıklayın.
- **Sil**: **Sil** düğmesine tıklayın ve onaylayın. **Bu işlem geri alınamaz.**

## Sorun giderme

| Belirti | Ne yapmalı |
|---|---|
| **Dakika aralığı için 1 ile 59 arasında bir sayı girin.** | **Her N dakika** için 1–59 arası bir değer kullanın. Daha uzun aralıklar için **Her N saat** seçeneğini kullanın. |
| **Lütfen zorunlu alanları doldurun.** | **Başlangıç tarihi** belirleyin. |
| İş beklenen zamanda çalışmadı | İşin ve zamanlamanın aktif olduğunu, başlangıç tarihinin geçtiğini, bitiş tarihinin geçmediğini ve saatin platform saat dilimine göre girildiğini kontrol edin. |

## İlgili sayfalar

- [Zamanlama seçenekleri](../../reference/schedule-options.md)
- [İşi hemen çalıştırma](run-job.md)
- [Çalıştırma sonuçlarını inceleme](review-results.md)
