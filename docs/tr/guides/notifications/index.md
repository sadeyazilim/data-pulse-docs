# Bildirimler

Data Pulse, iş çalıştırmaları hakkında kişileri uygulama içinde ve e-postayla bilgilendirebilir; ayrıca başka bir sistemin web adresini çağırabilir (webhook).

| Sayfa | Ne zaman kullanılır |
|---|---|
| [Bildirim kuralları oluşturma](notification-rules.md) | Bir işin ne zaman bildirim göndereceğine ve bildirimi kimin alacağına karar vermek için. |
| [Bildirim şablonlarını yönetme](notification-templates.md) | Bildirimlerin konusunu ve metnini değiştirmek veya bir webhook'un yapacağı çağrıyı tanımlamak için. |
| [Bildirim akışınız](notification-feed.md) | Aldığınız bildirimleri okumak, işaretlemek ve kaldırmak için. |

## Kanallar

Bildirim bir **kanal** üzerinden gönderilir:

| Kanal tipi | Bildirimin gittiği yer |
|---|---|
| **Uygulama içi** | Zilin altında ve Bildirimler sayfasında görünür. |
| **E-posta** | Alıcının e-posta adresine gönderilir. |
| **Webhook** | Bir Webhook şablonunda tanımlandığı şekilde başka bir sistemin web adresini çağırır. Ayrıntılar için [Webhook şablonları](notification-templates.md#webhook-templates) bölümüne bakın. |
