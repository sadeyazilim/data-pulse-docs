# Giriş yapma ve ekranı tanıma

Bu sayfa Data Pulse'a nasıl giriş yapacağınızı, ekranın nasıl düzenlendiğini ve çalışacağınız alanı nasıl seçeceğinizi gösterir.

## Giriş yapın

Data Pulse, kurumsal tek oturum açma (SSO) hesabınızı kullanır. Data Pulse için ayrı bir parola yoktur.

1. Kurumunuzun size verdiği Data Pulse adresini açın.
2. **Tekrar Hoş Geldiniz** ekranında <span class="ui">SSO ile Devam Et</span> düğmesine tıklayın.
3. İstenirse şirketinizin giriş sayfasında oturum açın.
4. Otomatik olarak Data Pulse'a dönersiniz ve **Dashboard** sayfası açılır.

Data Pulse hesabınız ilk girişinizde oluşturulur. Giriş yapmadan önce belirli bir sayfanın bağlantısını açtıysanız (örneğin birinin paylaştığı bir rapor), Dashboard yerine o sayfaya yönlendirilirsiniz.

!!! info "Erişiminiz yok mu?"
    Giriş yapamıyorsanız ya da giriş yapıp hiç veri göremiyorsanız, yöneticinizden size erişim vermesini ve sizi bir alana atamasını isteyin. Ayrıntılar için [Alanlar ve kullanıcılar](../administration/domains-and-users.md) sayfasına bakın.

## Oturumu açık tutma ve çıkış yapma

Data Pulse'ı kullandığınız sürece oturumunuz otomatik olarak yenilenir. Uygulamayı uzun süre kullanmadan bırakırsanız, bir sonraki işleminizde yeniden giriş yapmanız istenir.

Çıkış yapmak için sol menünün altındaki kırmızı <span class="ui">Çıkış Yap</span> düğmesine tıklayın. **Çıkış yaptınız** sayfası oturumunuzun kapatıldığını onaylar; yeniden giriş yapmak için <span class="ui">Giriş Yap</span> düğmesine tıklayın.

## Ekrana genel bakış

![Data Pulse dashboard ekranı: sol menü, sayfa başlığı ve sayfa içeriği](../assets/screenshots/screen-overview.png)

Sol menü ekranın solundadır. Üstte sayfa başlığı, bildirimler ve adınız ile rolünüz, bunların altında da son çalıştırmaları gösteren bir şerit yer alır. Ekranın geri kalanı sayfa içeriğidir.

### Sol menü

Sol menü sayfaları gruplar. Aynı anda yalnızca bir grup açık olur; bulunduğunuz sayfanın grubu otomatik olarak açılır.

| Menü | Sayfalar |
|---|---|
| **Dashboard** | [Dashboard](../guides/monitoring/dashboard.md) |
| **Veri İzleme** | [İş Geçmişi](../guides/jobs/review-results.md) |
| **Raporlar** | Kalite Kapsamı · Başarılı/Başarısız Dağılımı · Varlık ve Tablo Sağlığı · Geçmiş Kalite Trendleri · Veri Kaynağına Göre Sağlık Skorları · Performans ve Gecikme Tanılaması — ayrıntılar için [Raporları kullanma](../guides/monitoring/reports.md) sayfasına bakın |
| **Yönetim** | [İşler](../guides/jobs/create-job.md) · [Süitler](../guides/create-suite.md) · [Kural Kütüphanesi](../reference/rules/index.md) |
| **Sistem** | [Veri Kaynakları](../guides/connect-data-source.md) · [Ayarlar](../administration/settings.md) · [Alanlar](../administration/domains-and-users.md) · [Denetim Günlükleri](../guides/monitoring/audit-logs.md) · [Bildirim Şablonları](../guides/notifications/notification-templates.md) · [Sistem Zamanlanmış Görevleri](../administration/system-scheduled-tasks.md) |

Yapabilecekleriniz rolünüze bağlıdır. Ayrıntılar için [Roller ve yetkiler](../reference/roles.md) sayfasına bakın.

### Üst bilgi alanı

- Solda **sayfa başlığı ve açıklaması**.
- Okunmamış bildirim sayısıyla birlikte **bildirim zili**. Ayrıntılar için [Bildirim akışınız](../guides/notifications/notification-feed.md) sayfasına bakın.
- Sağda **adınız, rolünüz ve baş harfleriniz**.

Dar ekranlarda sol menü gizlenir; üst bilgi alanındaki menü düğmesiyle (☰) açabilirsiniz.

## Bağlam alanınızı seçin {#choose-your-context-domain}

Gördüğünüz her şey (işler, süitler, veri kaynakları, çalıştırma geçmişi, dashboard ve raporlar), sol menünün altındaki **Bağlam Alanı** bölümünde seçili olan alana aittir.

1. Sol menünün altındaki **Bağlam Alanı** listesini açın.
2. Çalışmak istediğiniz alanı seçin.
3. Bulunduğunuz sayfa o alanın verileriyle yeniden yüklenir.

Data Pulse seçiminizi bu tarayıcıda hatırlar.

!!! warning "Sayfalar boş mu?"
    Bir sayfada **Veri bulunamadı** veya **Önce bir domain seçin** yazıyorsa doğru alanın seçili olduğunu kontrol edin.

## Dili ve temayı değiştirme

Alan seçicinin altında:

- İngilizce ile Türkçe arasında geçiş yapmak için dil düğmesine (🌐 **English** / **Türkçe**) tıklayın. Sayfa yeni dilde yeniden yüklenir.
- Açık ve koyu tema arasında geçiş yapmak için güneş/ay anahtarına tıklayın.

Her iki seçim de bu tarayıcıda hatırlanır.

## Sistem sağlık nabzı {#the-system-health-pulse}

Üst bilgi alanının altındaki ince şerit, bağlam alanınızdaki en son etkinliği gösterir; varsayılan olarak son 30 dakika.

- Her çubuk bir zaman dilimidir (varsayılan olarak bir dakika).
- **Renk**, o dilimde tamamlanan süit çalıştırmalarının en sık sonucunu gösterir: başarı için yeşil, başarısızlık için turuncu, hata için kırmızı. Gri ve soluk bir çubuk, hiçbir şeyin çalışmadığı anlamına gelir.
- **Yükseklik**, çalıştırmaların ne kadar sürdüğünü penceredeki en yavaş dilime göre gösterir.
- Bir çubuğun saatini, çalıştırma sayısını, başarılı, başarısız ve hatalı sonuçları ve ortalama süresini görmek için fareyle üzerine gelin.
- Sağdaki toplamlar tüm pencereyi özetler: **run**, **başarılı**, **başarısız**, **hata** ve **ortalama** süre.

Şerit her 30 saniyede bir yenilenir. Yöneticiler pencereyi ve çubuk genişliğini [Genel ayarlar](../administration/settings.md) sayfasından değiştirebilir.

## İlgili sayfalar

- [Temel kavramlar](key-concepts.md)
- [İlk kalite kontrolünüz](first-quality-check.md)
- [Roller ve yetkiler](../reference/roles.md)
