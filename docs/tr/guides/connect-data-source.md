# Veri kaynağı bağlama

Veri kaynağı, veritabanlarınızdan birine ait kaydedilmiş bir bağlantıdır. Bu sayfa bir veri kaynağını nasıl ekleyeceğinizi, test edeceğinizi ve üzerinde süit oluşturabilmeniz için tablolarını ve kolonlarını nasıl yükleyeceğinizi gösterir.

## Ön koşullar

- Bağlantı oluşturmak, düzenlemek veya silmek için **Admin** rolü. Bir bağlantıyı her kullanıcı test edebilir.
- **Bağlam Alanı** bölümünde doğru alanın seçili olması. Bağlantı bu alanda oluşturulur.
- Veritabanı ekibinizden alınmış bağlantı bilgileri. **Salt okunur** yetkilere sahip bir veritabanı kullanıcısı kullanın.

## Desteklenen veritabanları

| Kategori | Connector |
|---|---|
| RDBMS | PostgreSQL, MySQL, Oracle, SQL Server |
| Data_Warehouse | ClickHouse |

Her connector'ın istediği alanlar [Bağlayıcı türleri ve alanları](../reference/connectors.md) sayfasında listelenir.

## Veri Kaynakları sayfası

**Sistem → Veri Kaynakları** sayfasını açın. Sayfa, geçerli alanın bağlantılarını listeler.

- **Connector tipine göre filtrele**: yalnızca bir connector'ı (örneğin PostgreSQL) gösterir.
- **Bağlantı adında ara...**: bir bağlantıyı adıyla bulur.
- <span class="ui">Yenile</span>: listeyi yeniden yükler.
- <span class="ui">Yeni Bağlantı</span>: bir bağlantı ekler.

Her satırda **Ad**, **Connector Tanımı** ve **Tip** (kategori) ile birlikte şu işlemler bulunur:

| İşlem | Ne yapar |
|---|---|
| **Denetim Geçmişi** (saat simgesi) | Bağlantının son 90 gündeki değişiklik geçmişini gösterir. |
| **Metadata Yenile** (veritabanı simgesi) | Tablo ve kolon listesini yeniden yükler. |
| **Düzenle** (kalem) | Bağlantıyı değiştirir. |
| **Sil** (çöp kutusu) | Bağlantıyı kaldırır. |

## Bağlantı ekleme

1. <span class="ui">Yeni Bağlantı</span> düğmesine tıklayın. **Kaynak Bağlantıları** penceresi açılır.
2. **Kaynak Kategorileri** alanında `RDBMS` veya `Data_Warehouse` seçin.
3. **Kaynak Connector Tanımları** alanında örneğin `PostgreSQL` seçin. Alttaki form connector'a göre değişir.
4. Herkesin tanıyacağı bir **Ad** girin; örneğin `CRM canlı`.
5. Bağlantı alanlarını doldurun. **\*** ile işaretli alanlar zorunludur; alanın altındaki metin o alanı açıklar.
6. **SSL/TLS** bölümünde veritabanı ekibinizin önerdiği şifreleme ayarını seçin.
7. **KİMLİK BİLGİSİ** bölümünde kullanıcı adını ve parolayı girin.
8. <span class="ui">Bağlantıyı Test Et</span> düğmesine tıklayın ve sonucu bekleyin (aşağıya bakın).
9. <span class="ui">Oluştur</span> düğmesine tıklayın.

Kaydettikten sonra **Başarıyla kaydedildi.** mesajını görürsünüz ve Data Pulse tablo listesini hemen okumaya başlar.

!!! tip "Connector'ı değiştirmek formu temizler"
    Alanları doldurduktan sonra connector'ı değiştirirseniz bağlantı ve kimlik bilgisi alanları temizlenir. Önce connector'ı seçin.

## Bağlantıyı test etme

<span class="ui">Bağlantıyı Test Et</span>, tam olarak formdaki bilgilerle bağlanmayı dener. Hiçbir şey kaydetmez.

- Test sürerken düğmede **Test Ediliyor...** yazar. Bir test 30 saniye sonra sonlandırılır.
- Başarılı olursa: **Bağlantı başarılı! — Sunucu Sürümü: …**
- Başarısız olursa: **Bağlantı başarısız. — *mesaj* [*KOD*]**

| Kod | Anlamı | Kontrol edilecekler |
|---|---|---|
| `TIMEOUT` | Veritabanı zamanında yanıt vermedi. | Host, port, güvenlik duvarı, VPN. |
| `UNREACHABLE_HOST` | Sunucuya ulaşılamadı veya sunucu bağlantıyı reddetti. | Sunucu adı ve port. |
| `AUTH_FAILED` | Kullanıcı adı veya parola reddedildi. | Kimlik bilgileri. |
| `DATABASE_NOT_FOUND` | Veritabanı mevcut değil. | Veritabanı adı. |
| `SSL_ERROR` | Şifreleme ayarları sunucuyla uyuşmuyor. | SSL/TLS seçenekleri. |
| `CONNECTION_ERROR`, `DATABASE_ERROR`, `UNKNOWN_ERROR` | Başka bir sorun; mesaj ayrıntıları verir. | Mesaj metni. |

## Bağlantıyı düzenleme veya silme

- **Düzenle**: kaleme tıklayın, alanları değiştirin ve <span class="ui">Güncelle</span> düğmesine tıklayın. Kaydedilmiş kimlik bilgilerini korumak için kimlik bilgisi alanlarını boş bırakın; değiştirmek için doldurun.
- **Sil**: çöp kutusuna tıklayın ve onaylayın. Bu işlem geri alınamaz.

## Metadata'yı yenileme {#refresh-metadata}

Data Pulse her bağlantının tablo ve kolon listesini saklar. Süitlerdeki ve kurallardaki **Hedef Tablo** ve kolon seçicileri bu listeyi kullanır. Veritabanınızda tablo veya kolon eklendiğinde, yeniden adlandırıldığında ya da kaldırıldığında listeyi yenileyin.

1. **Veri Kaynakları** sayfasında, bağlantının satırındaki **Metadata Yenile** düğmesine tıklayın.
2. Yenileme sürerken bir yükleniyor simgesi görünür.
3. İşlem bittiğinde simge yeşil bir onay işaretine dönüşür ve bir mesaj değişiklikleri özetler; örneğin: **Metadata senkronizasyonu tamamlandı — tablo eklendi: 3, kolon eklendi: 25**. Hiçbir şey değişmediyse: **Metadata senkronizasyonu tamamlandı — değişiklik tespit edilmedi**.

Yenileme için **Admin** veya **DomainManager** rolü gerekir. Tablo listeleri ayrıca her gece otomatik olarak yenilenir.

| Mesaj | Anlamı |
|---|---|
| **Metadata senkronizasyonu atlandı — başka bir senkronizasyon zaten çalışıyor.** | Bu bağlantı için başka biri bir yenileme başlattı. Bekleyin ve yeniden kontrol edin. |
| **Metadata senkronizasyonu başarısız.** (kırmızı ✗) | Yenileme tamamlanmadı. Bağlantıyı test edin; kimlik bilgileri değiştiyse bağlantıyı düzenleyip yeniden girin. Ardından **Metadata Yenile** düğmesine yeniden tıklayın. |

## Sorun giderme

| Belirti | Ne yapmalı |
|---|---|
| Kaydederken **Missing required roles: ['Admin']** | Bağlantıları yalnızca yöneticiler oluşturabilir veya değiştirebilir. |
| Bağlantı süit formunda yok | Doğru **Bağlam Alanı**'nın seçili olduğunu kontrol edin. |
| Yeni bir tablo **Hedef Tablo** listesinde görünmüyor | Bağlantı için **Metadata Yenile** düğmesine tıklayın. |

## İlgili sayfalar

- [Bağlayıcı türleri ve alanları](../reference/connectors.md)
- [Süit oluşturma](create-suite.md)
- [Sorun giderme](../help/troubleshooting.md)
