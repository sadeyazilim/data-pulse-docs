# Bildirim kuralları oluşturma

Bildirim kuralı bir işe aittir. O işin bir çalıştırmasının **ne zaman** birini bilgilendireceğini, **kimin** bilgilendirileceğini ve **hangi kanalla** bilgilendirileceğini belirler.

## Ön koşullar

- **Admin** veya **DomainManager** rolü.
- **Aktif** bir iş. Ayrıntılar için [İş oluşturma ve süit atama](../jobs/create-job.md) sayfasına bakın.

## Bildirim kuralı oluşturma

1. İşi açın (**Yönetim → İşler**, ardından iş kartına tıklayın).
2. **Bildirim Kuralları** bölümünde <span class="ui">Yeni Kural</span> düğmesine tıklayın.
3. **Kural adı**: zorunludur, en fazla 100 karakter. Örnek: `Başarısızlıkları CRM ekibine bildir`.
4. **Açıklama**: isteğe bağlıdır.
5. **Tetikleme koşulu**: ne zaman bildirim gönderileceği (aşağıya bakın). Varsayılan: **Başarısızlıkta**.
6. **Eşik aşımında** seçtiyseniz **Eşik tipi** ve **Eşik (≥)** alanlarını doldurun.
7. **Alıcılar** bölümünde en az bir alıcı satırı doldurun:
    1. **Kanal**: örneğin *In-App*, *Email SMTP* veya *Default Webhook*. Her seçenek kendi tipini gösterir.
    2. **Alıcı**: **Kullanıcı**, **Grup** veya **Özel e-posta**. Webhook kanalında alıcı yoktur: çağrı şablonda tanımlıdır.
    3. Kullanıcıyı seçin (aramak için en az 2 karakter yazın), grubu seçin veya e-posta adresini yazın.
    4. **Şablon (opsiyonel)**: kanal tipinin **Varsayılan şablon** değerini kullanmak için boş bırakın. Yalnızca kanalın tipine ait şablonlar listelenir. Webhook kanalında bu alanın adı **API çağrısı şablonu** olur ve zorunludur; ayrıntılar için [Webhook şablonları](notification-templates.md#webhook-templates) bölümüne bakın.
8. Daha fazla kişiye bildirim göndermek için **+ Alıcı ekle** düğmesine, bir alıcıyı kaldırmak için × (**Alıcıyı kaldır**) işaretine tıklayın.
9. <span class="ui">Kaydet</span> düğmesine tıklayın.

## Tetikleme koşulları

Bir kural, işin her çalıştırması için çalıştırma bittiğinde bir kez değerlendirilir; çalıştırmanın bir zamanlamayla, **Çalıştır** düğmesiyle veya uygulamanın dışından başlatılmış olması fark etmez.

| Tetikleme koşulu | Çalıştırma durumu şu olduğunda bildirim gönderir |
|---|---|
| **Başarısızlıkta** | Başarısız, Kısmi Başarısız, Hata, Kısmi Hata veya Zaman Aşımı |
| **Yalnız hata** | Hata, Kısmi Hata veya Zaman Aşımı (yalnızca teknik sorunlar; veri kontrolü başarısızlıkları değil) |
| **Başarıda** | Başarılı |
| **Her zaman** | herhangi bir son durum |
| **Eşik aşımında** | seçilen sayı en az eşik değeri kadar olduğunda (aşağıya bakın) |

### Eşik tipleri

| Eşik tipi | Saydığı |
|---|---|
| **Başarısız kurallar** | veri kontrolü başarısız olan kurallar |
| **Hatalı kurallar** | teknik bir sorun nedeniyle tamamlanamayan kurallar |
| **Toplam problem** | başarısız kurallar ile hatalı kuralların toplamı |

Örnek: **Eşik tipi** *Başarısız kurallar*, **Eşik (≥)** `5` ayarı, yalnızca bir çalıştırmada beş veya daha fazla kural başarısız olduğunda bildirim gönderir.

## Alıcılar

| Alıcı | Kim alır | Kanallar |
|---|---|---|
| **Kullanıcı** | o kullanıcı | Uygulama içi ve E-posta |
| **Grup** | grubun her üyesi, ayrı ayrı | Uygulama içi ve E-posta |
| **Özel e-posta** | yazdığınız e-posta adresi | Yalnızca E-posta |
| — (alıcı yok) | **API çağrısı şablonu** ile çağrılan diğer sistem | Yalnızca Webhook |

Profilinde e-posta adresi olmayan kullanıcılar e-posta bildirimi almaz.

## Bildirim kuralı kartı

Her kural; adını, renkli bir tetikleme etiketini (**Başarısızlıkta**, **Başarıda**, **Yalnız hata**, **Eşik aşımında**, **Her zaman**), açıklamasını ve alıcı sayısını (`2 alıcı`) gösterir.

- **Anahtar**: kuralı hemen açar veya kapatır. Pasif kurallar hiçbir şey göndermez.
- **Düzenle**: kuralı açar. Kaydetmek, alıcı listesinin tamamını formdakiyle değiştirir.
- **Sil**: onay aldıktan sonra kuralı kaldırır.

## Doğrulama mesajları

| Mesaj | Ne yapmalı |
|---|---|
| **Kural adı zorunludur.** | Bir ad girin. |
| **Eşik koşulu için bir eşik değeri zorunludur.** | En az 1 olan bir tam sayı girin. |
| **En az bir alıcı zorunludur.** | Bir alıcı ekleyin. |
| **Her alıcının bir kanalı olmalı.** / **Her alıcı için kullanıcı, grup veya e-posta seçilmeli.** | Her alıcı satırını eksiksiz doldurun. |
| **Geçerli bir e-posta adresi girin.** | Özel e-posta adresini düzeltin. |
| **Özel e-posta alıcıları Uygulama içi kanalda desteklenmez.** | Bir E-posta kanalı ya da Kullanıcı veya Grup alıcısı seçin. |
| **Webhook hedefleri için API çağrısı şablonu seçilmelidir.** | **API çağrısı şablonu** alanında bir Webhook şablonu seçin. |

## İlgili sayfalar

- [Bildirim şablonlarını yönetme](notification-templates.md)
- [Bildirim akışınız](notification-feed.md)
- [Çalıştırma ve sonuç durumları](../../reference/statuses.md)
