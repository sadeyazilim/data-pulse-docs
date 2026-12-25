# Sorun giderme

Gördüğünüz mesajı veya belirtiyi bulun, ardından öneriyi uygulayın.

## Erişim ve gezinme

| Belirti | Neden | Ne yapmalı |
|---|---|---|
| Giriş yapmak sizi giriş sayfasına geri getiriyor | SSO girişi tamamlanmadı. | Yeniden deneyin; sorun devam ederse yöneticinize başvurun. |
| Sayfalarda **Veri bulunamadı** veya **Önce bir domain seçin** görünüyor | Hiç alan seçilmemiş ya da yanlış alan seçilmiş. | Sol menünün altındaki **Bağlam Alanı** bölümünden alanı seçin. |
| Bir alan **Bağlam Alanı** listesinde yok | O alana atanmamışsınız. | Bir yöneticiden sizi atamasını isteyin. |
| **Missing required roles: […]** (gerekli roller eksik) | Rolünüz bu işleme izin vermiyor. | [Roller ve yetkiler](../reference/roles.md) sayfasına bakın; bir yöneticiye başvurun. |
| **404 Sayfa Bulunamadı!** | Adres yanlış veya öğe artık mevcut değil. | Data Pulse'ı başlangıç adresinden açın. |
| Bir süit, iş veya veri kaynağı bağlantısı erişim hatası gösteriyor | Öğe, atanmadığınız bir alana ait. | Bir yöneticiden sizi o alana atamasını isteyin. |

## Veri kaynakları

| Belirti | Ne yapmalı |
|---|---|
| **Bağlantı başarısız. — … [AUTH_FAILED]** | Kullanıcı adını ve parolayı kontrol edin. |
| **Bağlantı başarısız. — … [TIMEOUT]** veya **[UNREACHABLE_HOST]** | Sunucu adını ve portu kontrol edin; ağ ekibinize Data Pulse'ın veritabanına erişip erişemediğini sorun. |
| **Bağlantı başarısız. — … [SSL_ERROR]** | SSL/TLS ayarlarını sunucuya uyacak şekilde değiştirin. |
| **Metadata senkronizasyonu başarısız.** | Bağlantıyı test edin. Parola değiştiyse bağlantıyı düzenleyin ve kimlik bilgilerini yeniden girin. |
| Yeni bir tablo veya kolon seçicilerde görünmüyor | Bağlantıda **Metadata Yenile** düğmesine tıklayın. |

## Süitler ve kurallar

| Belirti | Ne yapmalı |
|---|---|
| **Hedef Tablo** veya kolon listesi boş | Önce bir kaynak bağlantısı seçin; bağlantının metadata bilgisini yenileyin. |
| Süit kaydederken **Request validation failed.** (istek doğrulanamadı) | Hem **Kaynak bağlantısı** hem de **Hedef Tablo** seçin. |
| `/: must have required property '…'` | Zorunlu bir kural ayarı boş. Doldurun. |
| **Version conflict. Expected: X, Actual: Y** (sürüm çakışması) | Kuralı başka biri değiştirdi. Kapatıp yeniden açın, ardından değişikliğinizi tekrarlayın. |

## İşler, zamanlamalar ve çalıştırmalar

| Belirti | Ne yapmalı |
|---|---|
| **DQ Job already exists** (iş zaten mevcut) | İş adları benzersiz olmalıdır; başka bir ad seçin. |
| **Çalıştır** düğmesi devre dışı | İşi etkinleştirin. |
| **Bu iş için zaten bir çalıştırma devam ediyor** | Mevcut çalıştırmanın bitmesini bekleyin. |
| Zamanlanmış bir çalıştırma gerçekleşmedi | İşin ve zamanlamanın aktif olduğunu, başlangıç tarihinin geçtiğini ve bitiş tarihinin geçmediğini kontrol edin. Tetikleme saatlerinin platform saat dilimini kullandığını unutmayın. |
| Çalıştırma **Zaman Aşımı** durumunda | Çalıştırma çok uzun sürdü. Süitleri işlere bölün veya yavaş kuralları gözden geçirin. |
| Çalıştırma **Hata** / **Kısmi Hata** durumunda | Çalıştırmayı açın, **Hata Logu** olan kuralları bulun ve nedeni giderin. |
| Bir kural başarılı oluyor ama başarısızlık bekliyordunuz | **Success Threshold** değerini ve koşullu kurallarda koşulla eşleşen satır olup olmadığını kontrol edin. |

## Bildirimler

| Belirti | Ne yapmalı |
|---|---|
| Hiç bildirim gelmedi | Bildirim kuralının aktif olduğunu ve tetikleme koşulunun çalıştırmanın durumuna uyduğunu kontrol edin. |
| E-posta gelmedi | Profilinizde bir e-posta adresi olduğunu ve alıcının bir **E-posta** kanalı kullandığını kontrol edin. |
| **Özel e-posta alıcıları Uygulama içi kanalda desteklenmez.** | Özel adresler için bir E-posta kanalı kullanın. |
| Webhook çağrısı diğer sisteme ulaşmıyor | Webhook şablonunun **Canlı önizleme** bölümünde **İstek URL'i** ve kimlik doğrulamayı kontrol edin. Diğer sistem `2xx` durum koduyla yanıt vermeli ve yönlendirme yapmamalıdır. Ayrıntılar için [Webhook şablonları](../guides/notifications/notification-templates.md#webhook-templates) bölümüne bakın. |
| Bir yer tutucu hiçbir şey göstermiyor | Yazımını [Şablon yer tutucuları](../reference/placeholders.md) sayfasından kontrol edin. |

## Dashboard ve raporlar

| Belirti | Ne yapmalı |
|---|---|
| Bugünkü kontroller rakamlarda yok | Rakamlar gece güncellenir; yarın kontrol edin veya şimdilik **İş Geçmişi** sayfasını kullanın. |
| **Date range cannot exceed 366 days** (tarih aralığı 366 günü aşamaz) | Daha kısa bir dönem seçin. |
| **PDF dosyası oluşturulamadı** | Yeniden deneyin. |

## Hâlâ çözemediniz mi?

Data Pulse destek ekibinize başvurun. Sayfayı, mesajın tam metnini, sorunun gerçekleştiği zamanı ve — çalıştırmalar için — iş adını ve çalıştırma zamanını belirtin.
