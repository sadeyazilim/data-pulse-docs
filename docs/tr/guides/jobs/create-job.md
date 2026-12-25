# İş oluşturma ve süit atama

İş, birlikte çalışan süitlerden oluşan bir gruptur. Bu sayfa bir işin nasıl oluşturulacağını, işe nasıl süit atanacağını ve işin ya da tek tek süitlerin nasıl açılıp kapatılacağını gösterir.

## Ön koşullar

- İş ve atama oluşturmak, değiştirmek veya silmek için **Admin** rolü. İşleri her kullanıcı görüntüleyebilir.
- **Bağlam Alanı** bölümünde doğru alanın seçili olması. İş bu alanda oluşturulur.
- Kuralları olan en az bir süit ya da bir süit oluşturmak için gereken bilgiler. Ayrıntılar için [Süit oluşturma](../create-suite.md) sayfasına bakın.

## İş oluşturma

1. **Yönetim → İşler** sayfasını açın ve <span class="ui">Yeni İş</span> düğmesine tıklayın.
2. **İş Adı**: zorunludur ve tüm platformda benzersiz olmalıdır. Örnek: `CRM günlük kontroller`.
3. **Açıklama**: isteğe bağlıdır.
4. <span class="ui">Kaydet</span> düğmesine tıklayın.

Yeni iş, **İşler** sayfasında bir kart olarak görünür. **İş Detayı** sayfasını açmak için karta tıklayın.

!!! note "İş adları benzersiz olmalıdır"
    Ad zaten kullanılıyorsa kaydetme işlemi **DQ Job already exists** (iş zaten mevcut) mesajıyla başarısız olur. Başka bir ad seçin.

## İşler sayfası

| Öğe | Ne yapar |
|---|---|
| **İş ara...** | Ad veya açıklamayla eşleşir. |
| **Tüm Durumlar / Aktif** | Varsayılan olarak yalnızca **Aktif** işler gösterilir. Pasif olanları da görmek için **Tüm Durumlar** seçeneğini seçin. |
| <span class="ui">Yeni İş</span> | Bir iş oluşturur. |
| İş kartı | **İş Detayı** sayfasını açmak için tıklayın. **Düzenle** ve **Sil** kartın üzerindedir. Pasif işler soluk gösterilir. |

Arama ve filtreleriniz sayfa adresinde saklanır; tarayıcının Geri düğmesi ve paylaşılan bağlantılar bunları korur.

## İş Detayı sayfası

Üst bölümde işin adı, **Aktif** veya **Pasif** etiketi ve şu düğmeler bulunur:

| Düğme | Ne yapar |
|---|---|
| Anahtar (**Aktifleştir** / **Pasifleştir**) | İşi hemen açar veya kapatır. |
| **Çalıştır** (▶) | İşi hemen başlatır. Ayrıntılar için [İşi hemen çalıştırma](run-job.md) sayfasına bakın. |
| **Çalışma Geçmişini Görüntüle** | Bu işin çalıştırma geçmişini açar. Ayrıntılar için [Çalıştırma sonuçlarını inceleme](review-results.md) sayfasına bakın. |
| **Denetim Geçmişi** | İşin son 90 gündeki değişiklik geçmişini gösterir. |
| **Düzenle** | Adı, açıklamayı ve durumu değiştirir. |
| **Sil** | Onay aldıktan sonra işi siler. **Bu işlem geri alınamaz.** |

Üst bölümün altında üç bölüm vardır: **İlişkili Süitler**, **Zamanlamalar** ve **Bildirim Kuralları**.

!!! info "Pasif işler"
    Bir iş pasif olduğunda sayfası soluk görünür, tüm bölümler salt okunur olur, **Çalıştır** düğmesi devre dışı kalır ve zamanlamaları tetiklenmez. İşi değiştirmek veya çalıştırmak için aktifleştirin.

## Mevcut süitleri atama

1. **İlişkili Süitler** bölümünde <span class="ui">Mevcut Süit Ekle</span> düğmesine tıklayın.
2. **Süit ara...** ile arama yapın (ad, tablo veya kaynak). Daha fazla süit görmek için **Daha fazla yükle** düğmesine tıklayın.
3. İstediğiniz süitleri işaretleyin. Yalnızca bu işte henüz bulunmayan aktif süitler listelenir.
4. <span class="ui">Seçilenleri Ata (n)</span> düğmesine tıklayın.

## İşin içinde yeni süit oluşturma

1. **İlişkili Süitler** bölümünde <span class="ui">Yeni Süit</span> düğmesine tıklayın.
2. Süit formunu doldurun (ayrıntılar için [Süit oluşturma](../create-suite.md) sayfasına bakın).
3. **Oluşturduktan sonra bu işe ata** seçeneğini işaretli bırakın.
4. <span class="ui">Kaydet</span> düğmesine tıklayın.

## İşteki süit kartı

Atanmış her süit; adını, **Öncelik** değerini, açıklamasını, veri kaynağını ve hedef tablosunu gösterir. Ayrıca şu kontroller bulunur:

| Kontrol | Ne yapar |
|---|---|
| Anahtar (**Bu suite'i bu iş için etkinleştir / devre dışı bırak**) | Süiti kaldırmadan **yalnızca bu işte** atlar. **Bu iş için devre dışı** etiketi görünür. Süiti kullanan diğer işler etkilenmez. |
| **Çıkar** | Süiti işten kaldırır. Süitin kendisi korunur ve yeniden atanabilir. |
| **Kurallar** | Süitin kurallarını sürümleri ve öncelikleriyle listeler. Buradan kural ekleyebilir veya düzenleyebilirsiniz. |

İş çalıştığında yalnızca ataması **etkin** olan **aktif** süitler ve bunların yalnızca **aktif** kuralları kontrol edilir.

## İşi düzenleme, pasifleştirme veya silme

- **Düzenle**: adı veya açıklamayı değiştirin; düzenleme modunda **Aktif / Pasif** durumunu da ayarlayabilirsiniz.
- **Pasifleştir**: İş Detayı üst bölümündeki anahtarı kullanın. İş; süitlerini, zamanlamalarını ve bildirim kurallarını korur.
- **Sil**: işi kaldırır. İşin süitleri silinmez.

## İlgili sayfalar

- [İşi zamanlama](schedule-job.md)
- [Bildirim kuralları oluşturma](../notifications/notification-rules.md)
- [İşi hemen çalıştırma](run-job.md)
