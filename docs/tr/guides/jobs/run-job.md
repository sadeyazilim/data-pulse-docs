# İşi hemen çalıştırma

Bir işi zamanlamasını beklemeden istediğiniz an başlatabilirsiniz; örneğin veriyi düzelttikten sonra veya yeni kuralları denemek için.

## Ön koşullar

- **Admin** rolü.
- En az bir etkin süiti olan **aktif** bir iş.

## Adımlar

1. İşi açın (**Yönetim → İşler**, ardından iş kartına tıklayın).
2. Üst bölümdeki **Çalıştır** düğmesine (▶) tıklayın.
3. **Bu işi şimdi çalıştırmak istediğinize emin misiniz?** penceresinde <span class="ui">Çalıştır</span> ile onaylayın.
4. **İş çalıştırması başlatıldı** mesajını görürsünüz. Çalıştırmayı takip etmek için sayfada kalın.
5. Çalıştırma bittiğinde şu mesajlardan birini görürsünüz:
    - **İş çalıştırması başarıyla tamamlandı**: çalıştırma **Başarılı** durumuyla sona erdi.
    - **İş çalıştırması başarısız oldu**: çalıştırma başka bir durumla sona erdi (örneğin **Başarısız**, **Kısmi Başarısız**, **Hata** veya **Zaman Aşımı**). Nedenini görmek için çalıştırmayı açın.

Çalıştırma **Manuel** tetikleme türüyle kaydedilir.

## Bilmeniz gerekenler

- **Aynı anda tek çalıştırma.** İş zaten çalışıyorsa (zamanlamayla veya başka biri tarafından başlatılmışsa) **Bu iş için zaten bir çalıştırma devam ediyor** mesajını görürsünüz. O çalıştırmanın bitmesini bekleyin.
- **Sayfadan ayrılabilirsiniz.** Çalıştırma devam eder. Sonucu [İş Geçmişi](review-results.md) sayfasında bulabilirsiniz.
- **En uzun çalıştırma süresi.** Platformun izin verdiği en uzun çalıştırma süresini aşan bir çalıştırma durdurulur ve **Zaman Aşımı** durumunu alır.
- **Bildirimler**, elle başlatılan çalıştırmalar için de zamanlanmış çalıştırmalarda olduğu gibi gönderilir.

## Sorun giderme

| Belirti | Ne yapmalı |
|---|---|
| **Çalıştır** düğmesi devre dışı | İş pasif ya da bir çalıştırma devam ediyor. |
| **Missing required roles: ['Admin']** | Çalıştırmaları yalnızca yöneticiler başlatabilir. |
| Çalıştırma **Başarılı** ile bitiyor ama hiçbir şey kontrol etmiyor | Atanmış aktif süit veya kural yok. Süit anahtarlarını ve kural durumlarını kontrol edin. |

## İlgili sayfalar

- [Çalıştırma sonuçlarını inceleme](review-results.md)
- [Çalıştırma ve sonuç durumları](../../reference/statuses.md)
