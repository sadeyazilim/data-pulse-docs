# Data Pulse'a giriş

Data Pulse bir veri kalitesi izleme platformudur. Hangi tabloların önemli olduğunu ve doğru verinin nasıl görünmesi gerektiğini siz belirlersiniz; Data Pulse bu tabloları düzenli olarak kontrol eder ve bulduklarını raporlar.

## Data Pulse ile neler yapabilirsiniz

- **Doğru veriyi kurallarla tanımlayın.** Örneğin: *"customer_id hiçbir zaman boş değildir"*, *"amount 0 ile 1.000.000 arasındadır"*, *"her siparişin tarihi teslim tarihinden öncedir"*. 50'den fazla hazır kural vardır; SQL yazmadan kendi koşullarınıza uyan satırları da sayabilirsiniz.
- **Kontrolleri otomatik çalıştırın.** Kuralları süitlerde, süitleri işlerde toplayın; işleri bir zamanlamayla (birkaç dakikada bir, günlük, haftalık, aylık veya yıllık) ya da istediğiniz anda çalıştırın.
- **Neyin başarısız olduğunu tam olarak görün.** Her çalıştırma, her kuralın sonucunu saklar: ölçülen değer, kuralı ihlal eden satır sayısı ve bu satırlardan bir örnek.
- **Doğru kişileri bilgilendirin.** Bir çalıştırma başarısız olduğunda, başarılı olduğunda veya belirlediğiniz bir eşiği aştığında uygulama içi bildirim ya da e-posta gönderin.
- **Kaliteyi zaman içinde izleyin.** Dashboard ve altı rapor; kalite skorlarını, trendleri, yavaş süitleri ve sorunlu tabloları gösterir ve PDF olarak dışa aktarılabilir.
- **Denetim kaydı tutun.** İşlerde, süitlerde, kurallarda ve bağlantılarda yapılan her değişiklik kaydedilir ve incelenebilir.

## Data Pulse'ı kimler kullanır

| Rol | Tipik çalışma |
|---|---|
| Veri sahipleri ve analistler | Sonuçları inceler, dashboard'u ve raporları takip eder, bildirim alır. |
| Veri sorumluları / alan yöneticileri | Tablo bilgilerini yeniler, bildirim kurallarını ve şablonlarını oluşturur. |
| Yöneticiler | Veri kaynaklarını bağlar; süitleri, kuralları ve işleri oluşturur; zamanlamaları, ayarları ve alanları yönetir. |

Neleri değiştirebileceğiniz rolünüze bağlıdır. Ayrıntılar için [Roller ve yetkiler](../reference/roles.md) sayfasına bakın.

## Parçalar nasıl birleşir

```mermaid
flowchart LR
  DS[Veri kaynağı] --> S["Süit<br>(bir tablo)"] --> R["Kurallar<br>(neyin kontrol edileceği)"]
  S --> J["İş<br>(süit grubu)"] --> T[Zamanlama / Hemen çalıştır]
  J --> RR[Çalıştırma sonuçları] --> O[Bildirimler · Dashboard · Raporlar]
```

1. **Veri kaynağı**, veritabanlarınızdan birine yapılan bir bağlantıdır.
2. **Süit**, bu veri kaynağındaki bir tabloyu gösterir ve o tablonun **kurallarını** içerir.
3. **İş**, bir veya daha fazla süiti bir araya getirir ve bunların **ne zaman** çalışacağını belirler.
4. Bir iş her çalıştığında Data Pulse, her kuralın sonucunu içeren bir **çalıştırma** kaydeder.
5. Çalıştırma sonuçları **bildirimleri**, **dashboard'u** ve **raporları** besler.

[Temel kavramlar](key-concepts.md) sayfası bunların her birini daha ayrıntılı açıklar.

## İlgili sayfalar

- [Temel kavramlar](key-concepts.md)
- [İlk kalite kontrolünüz](first-quality-check.md)
