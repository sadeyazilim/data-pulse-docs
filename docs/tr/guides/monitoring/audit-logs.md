# Denetim günlüklerini inceleme

Denetim günlüğü, platformda neler olduğunu ve bunları kimin yaptığını kaydeder: işlerde, süitlerde, kurallarda, bağlantılarda, alanlarda ve ayarlarda yapılan değişiklikler, girişler, elle başlatılan çalıştırmalar ve daha fazlası.

## Ön koşullar

- **Admin** rolü.
- **Aktivite Günlüğü** sekmesi için ayrıca seçili alana atanmış olmanız gerekir.

## Denetim günlüğünü açma

**Sistem → Denetim Günlükleri** sayfasını açın. İki sekme vardır:

| Sekme | Gösterdiği |
|---|---|
| **Aktivite Günlüğü** | **Bağlam Alanı** bölümünde seçili alandaki olaylar; örneğin bir işin oluşturulması veya bir kuralın değiştirilmesi. |
| **Sistem Olayları** | Tek bir alana ait olmayan olaylar; örneğin girişler, kullanıcı ve rol değişiklikleri ve ayar değişiklikleri. |

## Olayları filtreleme

Tüm filtreler hemen uygulanır.

| Filtre | Ne yapar |
|---|---|
| **Tüm kullanıcılar** | Tek bir kullanıcının olayları. Aramak için en az 2 karakter yazın. |
| **Tüm olay türleri** | Tek bir olay türü; örneğin *Domain Created* veya *Job Triggered Manual*. |
| **Tüm önem seviyeleri** | **Debug**, **Info**, **Warning**, **Critical** veya **Security**. |
| **Tüm kaynaklar** | Olayın nereden geldiği: **API**, **Worker**, **Scheduler** veya **System**. |
| **Başlangıç**, **Bitiş** | Dönem. Varsayılan olarak, sayfayı açtığınız ana kadar olan son 7 gün. |

**Filtreleri sıfırla** varsayılanlara döner.

## Bir kaydı okuma

Her kaydın önem seviyesini gösteren renkli bir kenarı vardır ve şunları gösterir:

- önem seviyesi, olay adı ve kaynak,
- işlemi yapan kullanıcı, ilgili öğe ve IP adresi,
- tarih ve saat (tam zaman için fareyle üzerine gelin).

Daha fazla ayrıntısı olan kayıtlarda bir ok bulunur. Ayrıntıları alan ve değer listesi olarak genişletmek için kayda tıklayın (veya ++enter++ tuşuna basın).

Aşağı kaydırdıkça daha fazla kayıt yüklenir. En üste dönmek için **Başa dön** düğmesini kullanın.

## Tek bir öğenin denetim geçmişi

Her zaman tüm günlüğe ihtiyacınız yoktur. İşlerde, süitlerde, kurallarda ve veri kaynağı bağlantılarında, yalnızca o öğenin geçmişini gösteren bir **Denetim Geçmişi** düğmesi bulunur.

## Sorun giderme

| Belirti | Ne yapmalı |
|---|---|
| **Aktivite günlüğünü görmek için bir domain seçin** | **Bağlam Alanı** bölümünden bir alan seçin. |
| **Denetim günlüğü bulunamadı** | Dönemi genişletin veya filtreleri temizleyin. Bir hata mesajı göründüyse **Admin** rolüne sahip olduğunuzu ve alana atandığınızı kontrol edin. |

## İlgili sayfalar

- [Roller ve yetkiler](../../reference/roles.md)
- [Alanlar ve kullanıcılar](../../administration/domains-and-users.md)
