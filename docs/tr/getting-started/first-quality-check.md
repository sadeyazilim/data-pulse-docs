# İlk kalite kontrolünüz

Bu sayfa sizi eksiksiz bir kalite kontrolünde adım adım yönlendirir: bir veritabanını bağlama, doğru verinin nasıl görünmesi gerektiğini tanımlama, kontrolü çalıştırma ve sonucu okuma. Örnek, bir `customers` tablosunu kontrol eder ve her müşterinin bir e-posta adresi ile geçerli bir doğum yılı olduğundan emin olur.

## Ön koşullar

- Data Pulse'a giriş yapabiliyorsunuz ve **Admin** rolüne sahipsiniz. (Diğer roller adımları takip edip sonuçları okuyabilir, ancak öğe oluşturamaz.)
- Çalışmak istediğiniz alana atandınız ve bu alan **Bağlam Alanı** bölümünde seçili.
- Veritabanının bağlantı bilgilerini biliyorsunuz: sunucu adresi (host), port, veritabanı adı ve **salt okunur** erişimi olan bir kullanıcı adı ile parola.

## Adımlar

### 1. Veritabanını bağlayın

1. Sol menüde **Sistem → Veri Kaynakları** sayfasını açın.
2. <span class="ui">Yeni Bağlantı</span> düğmesine tıklayın.
3. **Kaynak Kategorileri** (örneğin `RDBMS`) ve **Kaynak Connector Tanımları** (örneğin `PostgreSQL`) alanlarını seçin.
4. `CRM canlı` gibi bir **Ad** girin ve bağlantı alanlarını (**Host**, **Port**, **Database**, **Username**, **Password**) doldurun.
5. <span class="ui">Bağlantıyı Test Et</span> düğmesine tıklayın. **Bağlantı başarılı!** mesajını bekleyin.
6. <span class="ui">Oluştur</span> düğmesine tıklayın.

Data Pulse şimdi tablo ve kolon listesini okur. İşlem bittiğinde **Metadata senkronizasyonu tamamlandı** mesajını ve satırda yeşil bir onay işaretini görürsünüz. Ayrıntılar: [Veri kaynağı bağlama](../guides/connect-data-source.md).

### 2. Tablo için bir süit oluşturun

1. **Yönetim → Süitler** sayfasını açın ve <span class="ui">Yeni Süit</span> düğmesine tıklayın.
2. **Kaynak bağlantısı**: `CRM canlı` bağlantısını seçin.
3. **Hedef Tablo**: `public.customers` tablosunu seçin. **Süit Adı** sizin için doldurulur.
4. **Öncelik** değerini `8` yapın; bu tablo önemlidir.
5. <span class="ui">Kaydet</span> düğmesine tıklayın.

Ayrıntılar: [Süit oluşturma](../guides/create-suite.md).

### 3. İki kural ekleyin

1. **Süit Detayı** sayfasını açmak için yeni süit kartına tıklayın.
2. <span class="ui">Kural Ekle</span> düğmesine tıklayın.
3. **Kural tanımı**: **Column Values Not Null (Dahili)** seçeneğini seçin.
4. **Kural adı**: `E-posta dolu`. **Column Name**: `email`. **Success Threshold** değerini `1` olarak bırakın.
5. <span class="ui">Kaydet</span> düğmesine tıklayın.
6. Yeniden <span class="ui">Kural Ekle</span> düğmesine tıklayın ve **Column Values Between (Dahili)** seçeneğini seçin.
7. **Kural adı**: `Doğum yılı makul`. **Column Name**: `birth_year`. **Minimum Value**: `1900`. **Maximum Value**: `2026`.
8. <span class="ui">Kaydet</span> düğmesine tıklayın.

Ayrıntılar: [Süite kural ekleme](../guides/add-rules.md).

### 4. Bir iş oluşturun ve süiti atayın

1. **Yönetim → İşler** sayfasını açın ve <span class="ui">Yeni İş</span> düğmesine tıklayın.
2. **İş Adı**: `CRM günlük kontroller`. <span class="ui">Kaydet</span> düğmesine tıklayın.
3. **İş Detayı** sayfasını açmak için iş kartına tıklayın.
4. **İlişkili Süitler** bölümünde <span class="ui">Mevcut Süit Ekle</span> düğmesine tıklayın, `customers` süitini işaretleyin ve <span class="ui">Seçilenleri Ata (1)</span> düğmesine tıklayın.

Ayrıntılar: [İş oluşturma ve süit atama](../guides/jobs/create-job.md).

### 5. İşi çalıştırın

1. **İş Detayı** sayfasında **Çalıştır** düğmesine (▶) tıklayın.
2. <span class="ui">Çalıştır</span> ile onaylayın.
3. **İş çalıştırması başlatıldı** mesajını, çalıştırma bittiğinde de **İş çalıştırması başarıyla tamamlandı** veya **İş çalıştırması başarısız oldu** mesajını görürsünüz.

İşin her sabah otomatik olarak çalışması için **Zamanlamalar** bölümüne bir zamanlama ekleyin. Ayrıntılar için [İşi zamanlama](../guides/jobs/schedule-job.md) sayfasına bakın.

### 6. Sonucu okuyun

1. **İş Detayı** sayfasında **Çalışma Geçmişini Görüntüle** bağlantısına tıklayın veya **Veri İzleme → İş Geçmişi** sayfasını açıp işe tıklayın.
2. **Çalıştırma Geçmişi** bölümünde en yeni satıra tıklayın. **Çalıştırma Detayı** paneli açılır.
3. **Kural Sonuçları**nı görmek için `customers` süitine tıklayın.

## Örnek sonuç

=== "Kural başarılı"

    ![Başarılı bir kural kartı](../assets/screenshots/rule-passed.png)

    Her satırda bir e-posta adresi vardı.

=== "Kural başarısız"

    ![Başarısız satır örneği açık olan, başarısız bir kural kartı](../assets/screenshots/rule-failed.png)

    Kontrol edilen satırlardan 60'ında (%6,00) e-posta adresi yoktu. **Detayı Göster** bu satırlardan bir örnek listeler; burada örnek değerlerin hepsi `null`.

=== "Kural hatası"

    ![Hata veren bir kural kartı](../assets/screenshots/rule-error.png)

    Kontrol tamamlanamadı: kural, tabloda bulunmayan `customer_no` kolonunu gösteriyor. Bu, veri hakkında bir şey söylemez; nedeni giderin ve yeniden çalıştırın.

## Sonucu okuma

- Çalıştırmanın **Durum** alanı genel sonucu gösterir. <span class="chip chip--ok">Başarılı</span> her kuralın başarılı olduğu anlamına gelir. <span class="chip chip--warn">Kısmi Başarısız</span> bazı kuralların başarısız olduğu anlamına gelir. <span class="chip chip--fail">Hata</span> teknik bir sorun oluştuğu anlamına gelir. Tüm durumlar [Çalıştırma ve sonuç durumları](../reference/statuses.md) sayfasında listelenir.
- **Özet** süitleri ve kuralları sayar: örneğin `1 Süitler · 2 Kurallar · 1 başarılı · 1 başarısız`.
- **Gözlemlenen**, Data Pulse'ın ölçtüğü değerdir; örneğin satır sayısı veya kolon ortalaması.
- **Beklenmeyen**, kuralı ihlal eden satırların sayısı ve oranıdır.
- **Başarısız Satır Örneği** (**Detayı Göster** altında), kuralı ihlal eden örnek satırları gösterir; böylece bu satırları veritabanınızda bulabilirsiniz.

## Sorun giderme

| Belirti | Ne yapmalı |
|---|---|
| **Bağlantı başarısız. — Authentication failed [AUTH_FAILED]** | Kullanıcı adını ve parolayı kontrol edin. |
| **Hedef Tablo** listesi boş | Tablo listesi henüz okunmamış. **Veri Kaynakları** sayfasında bağlantı için **Metadata Yenile** düğmesine tıklayın. |
| **Missing required roles: ['Admin']** | Rolünüz bu işleme izin vermiyor. Bir yöneticiye başvurun. |
| **Çalıştır** düğmesi devre dışı | İş pasif ya da bir çalıştırma devam ediyor. İşi aktifleştirin veya bekleyin. |
| Çalıştırma durumu **Hata** | Çalıştırmayı açın, **Hata Logu** olan kuralı bulun ve nedeni giderin (genellikle bağlantı veya yetki sorunları). |

Daha fazla yardım: [Sorun giderme](../help/troubleshooting.md).

## İlgili sayfalar

- [Veri kaynağı bağlama](../guides/connect-data-source.md)
- [Süite kural ekleme](../guides/add-rules.md)
- [İşi zamanlama](../guides/jobs/schedule-job.md)
- [Bildirim kuralları oluşturma](../guides/notifications/notification-rules.md)
