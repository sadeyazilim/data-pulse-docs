# Dashboard'u okuma

Dashboard, giriş yaptıktan sonra gördüğünüz ilk sayfadır. Seçili alanın kalitesini seçtiğiniz bir dönem için özetler.

## Ön koşullar

- Herhangi bir rol.
- **Bağlam Alanı** bölümünde seçili bir alan.

## Dönemi seçin

Sayfanın üst kısmında:

- **Başlangıç tarihi** ve **Bitiş tarihi**: dönem. Varsayılan olarak bugün dahil son 7 gün. Başlangıç tarihi bitiş tarihinden sonra olamaz.
- <span class="ui">PDF indir</span>: dashboard'u, alan ve dönem bilgisi basılı olarak A4 PDF şeklinde kaydeder.

Seçtiğiniz dönem raporlarda da kullanılır.

## Dashboard neler gösterir

### Genel Veri Sağlığı

*Seçili dönemdeki geçen ve başarısız kontroller.*

- Büyük sayı, dönemin **kalite skorudur**: başarılı olan kontrollerin yüzdesi.
- Çubuk, **Geçen** ve **Başarısız** kontrolleri ve toplamı (`toplam 1.240 kontrol`) gösterir. Burada *Başarısız*, hatayla sonuçlanan kontrolleri de içerir.

### Temel rakamlar

| Kutucuk | Anlamı |
|---|---|
| **Aktif Kurallar** | Alanda şu anda aktif olan kurallar. Bu değer seçilen döneme bağlı değildir. |
| **Dönem Kontrolleri** | Dönem içinde çalışan tüm kontroller. |
| **İşaretlenen Sorunlar** | Başarısız olan veya hatayla sonuçlanan kontroller. |

### Kategoriye Göre Kalite

Her kural kategorisi için bir satır (örneğin *Null Checks*, *Range Checks*); satırlar en kötüsü en üstte olacak şekilde skora göre sıralanır (**Skora göre sıralı**). Her satır bir başarılı/başarısız çubuğu, skoru ve kontrol sayısını gösterir. En sık hangi tür sorunun yaşandığını görmek için kullanın.

### Kalite Trendi

Üç çizgili günlük bir çizgi grafik:

- **Genel Skor**: günlük kalite skoru,
- **Başarısız Oranı**: başarısız olan kontrollerin oranı,
- **Hata Oranı**: hatayla sonuçlanan kontrollerin oranı.

Hiç çalıştırma olmayan günler boşluk olarak gösterilir.

## Skor renklerini okuma

Skor düştükçe skor rozetlerinin rengi sıcaklaşır. Renk, skor 100'ün altına düştüğünde ve ardından 80, 50 ve 20 veya altı değerlerinde yeniden değişir. Soğuk renkli bir rozet sağlıklı durumu gösterir; en sıcak renkli rozet öncelikle ilgilenilmesi gereken durumu gösterir.

## Sorun giderme

| Belirti | Ne yapmalı |
|---|---|
| **Veri bulunamadı** | **Bağlam Alanı**'nı ve dönemi kontrol edin. Bugünkü kontroller genellikle yarın görünür. |
| **Rapor verisi yüklenemedi** | Sayfayı yenileyin. Sorun devam ederse destek ekibinize başvurun. |
| **PDF indir** devre dışı | Dışa aktarılacak veri yok veya sayfa hâlâ yükleniyor. |

## İlgili sayfalar

- [Raporları kullanma](reports.md)
- [Temel kavramlar: kalite skoru](../../getting-started/key-concepts.md#quality-score)
