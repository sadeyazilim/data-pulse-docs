# Roller ve yetkiler

Data Pulse'ta neler yapabileceğiniz rolünüze bağlıdır. Roller kurumsal hesabınızdan gelir; farklı bir role ihtiyacınız varsa yöneticinize başvurun.

| Rol | Özet |
|---|---|
| **User** (giriş yapmış herkes) | Kendi alanlarındaki her şeyi görüntüler ve bildirim alır. |
| **DomainManager** | User ile aynı haklara sahiptir; ayrıca tablo listelerini yenileyebilir, bildirim kurallarını ve şablonlarını yönetebilir. |
| **Admin** | Her şeyi oluşturabilir ve değiştirebilir. |

Rolünüz bir işleme izin vermiyorsa, işlemi denediğinizde **Missing required roles: ['Admin']** (gerekli roller eksik) gibi bir mesaj görürsünüz.

## Her rolün yapabildikleri

| İşlem | User | DomainManager | Admin |
|---|:---:|:---:|:---:|
| Dashboard'u, raporları ve sağlık nabzını görüntüleme | ✔ | ✔ | ✔ |
| İşleri, süitleri, kuralları, zamanlamaları ve Kural Kütüphanesi'ni görüntüleme | ✔ | ✔ | ✔ |
| Çalıştırma geçmişini ve çalıştırma ayrıntılarını görüntüleme | ✔ | ✔ | ✔ |
| Veri kaynaklarını görüntüleme; **Bağlantıyı Test Et** | ✔ | ✔ | ✔ |
| Kendi bildirimlerini okuma ve kaldırma | ✔ | ✔ | ✔ |
| Alan oluşturma, düzenleme ve silme | ✔ | ✔ | ✔ |
| Bir veri kaynağında **Metadata Yenile** | | ✔ | ✔ |
| Bildirim kuralı oluşturma, düzenleme ve silme | | ✔ | ✔ |
| Bildirim şablonlarını yönetme | | ✔ | ✔ |
| Veri kaynağı bağlantısı oluşturma, düzenleme ve silme | | | ✔ |
| Süit ve kural oluşturma, düzenleme ve silme | | | ✔ |
| İş oluşturma, düzenleme, etkinleştirme ve silme; süit atama | | | ✔ |
| Zamanlama oluşturma ve değiştirme | | | ✔ |
| Bir işi **Çalıştır** | | | ✔ |
| Kullanıcıları alanlara atama | | | ✔ |
| **Denetim Günlükleri** ve **Denetim Geçmişi** görüntüleme | | | ✔ |
| **Ayarlar** ve **Sistem Zamanlanmış Görevleri** değiştirme | | | ✔ |

## Alanlar

Rolünüzden bağımsız olarak, yalnızca atandığınız alanların verilerini görürsünüz. Üst bilgide adınızın altında görünen rol, seçili alandaki rolünüzdür. Denetim günlüğündeki **Aktivite Günlüğü** sekmesi de alana atanmış olmanızı gerektirir.

## İlgili sayfalar

- [Alanlar ve kullanıcılar](../administration/domains-and-users.md)
- [Giriş yapma ve ekranı tanıma](../getting-started/signing-in.md)
