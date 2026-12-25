# Süit oluşturma

Süit, tek bir tablo için tanımlanmış kuralların kümesidir. Bu sayfa süitlerin nasıl oluşturulacağını, bulunacağını, düzenleneceğini ve silineceğini gösterir.

## Ön koşullar

- Süit oluşturmak, düzenlemek veya silmek için **Admin** rolü. Süitleri her kullanıcı görüntüleyebilir.
- Geçerli alanda, tabloları yüklenmiş bir veri kaynağı. Ayrıntılar için [Veri kaynağı bağlama](connect-data-source.md) sayfasına bakın.

## Süit oluşturma

1. **Yönetim → Süitler** sayfasını açın ve <span class="ui">Yeni Süit</span> düğmesine tıklayın.
2. **Kaynak bağlantısı**: bağlantıyı seçin. Liste, geçerli **Bağlam Alanı**'nın bağlantılarını gösterir.
3. **Hedef Tablo**: `şema.tablo` biçiminde gösterilen tabloyu seçin. Liste, bir bağlantı seçildikten sonra kullanılabilir.
4. **Süit Adı**: tablo adıyla doldurulur; isterseniz değiştirin (en fazla 100 karakter).
5. **Açıklama**: isteğe bağlıdır; süitin neyi koruduğunu açıklayın.
6. **Öncelik**: 1 (düşük) ile 10 (yüksek) arası; varsayılan 5. 1–10 dışındaki değerler otomatik olarak düzeltilir.
7. <span class="ui">Kaydet</span> düğmesine tıklayın.

Süit geçerli alanda oluşturulur. Ardından süiti açın ve [kural ekleyin](add-rules.md).

!!! tip "Bir işten süit oluşturma"
    Bir işin **İş Detayı** sayfasında **İlişkili Süitler → Yeni Süit**, aynı formu ek bir seçenekle açar: **Oluşturduktan sonra bu işe ata**. Ayrıntılar için [İş oluşturma ve süit atama](jobs/create-job.md) sayfasına bakın.

## Süit bulma

**Süitler** sayfası süitleri kartlar halinde, en yüksek öncelikli olan önce gelecek şekilde gösterir. Üstteki filtreleri kullanın:

| Filtre | Ne yapar |
|---|---|
| **Süit ara...** | Ad veya açıklamayla eşleşir. |
| **Tüm Kaynaklar** | Bir veri kaynağının süitlerini gösterir. Aramak için en az 2 karakter yazın. |
| **Tüm Tablolar** | Bir tablonun süitlerini gösterir. Bir kaynak seçtikten sonra kullanılabilir. |
| **Tüm Öncelikler** | **Yüksek (8-10)**, **Orta (4-7)** veya **Düşük (1-3)**. |

**Filtreleri sıfırla** filtreleri temizler. Pasif süitler soluk gösterilir.

Filtreleriniz sayfa adresinde saklanır. Bir süiti açıp tarayıcının Geri düğmesiyle döndüğünüzde liste aynı filtreler ve sayfayla gösterilir; kopyaladığınız bağlantı da listeyi aynı filtrelerle açar.

## Süit Detayı sayfası

**Süit Detayı** sayfasını açmak için bir süit kartına tıklayın.

- **Üst bölüm**: süit adı, **Öncelik** etiketi ve **Denetim Geçmişi**, **Düzenle** ve **Sil** düğmeleri.
- **Veri Kaynağı**, **Hedef Tablo**, **Oluşturulma**: özet kartları.
- **Kurallar**: bu süitin kuralları. Ayrıntılar için [Süite kural ekleme](add-rules.md) sayfasına bakın.
- **İlişkili İşler**: bu süitin ait olduğu işler. Bir işi açmak için adına (**İşe git**) tıklayın. **Bu iş için devre dışı** etiketi, süitin o işte kapatıldığı anlamına gelir; **Pasif** etiketi ise işin kendisinin pasif olduğu anlamına gelir.

Süit hiçbir işe atanmamışsa **Bu süit hiçbir işe atanmamış** mesajını görürsünüz. Süitler yalnızca bir işin parçası olarak çalışır; süiti işin sayfasından atayın.

## Süiti düzenleme veya silme

- **Düzenle** (kart üzerindeki veya Süit Detayı'ndaki kalem), **Yeni Süit** ile aynı formu açar. **Kaynak bağlantısı** alanını değiştirirseniz **Hedef Tablo** alanını yeniden seçin. Yeni veritabanı, pasif olanlar dahil süitteki tüm kuralları çalıştırabilmelidir.
- **Sil** (çöp kutusu) onay ister. **Bu işlem geri alınamaz.**

## Sorun giderme

| Belirti | Ne yapmalı |
|---|---|
| **Kaynak bağlantısı** alanında **Önce bir domain seçin** yazıyor | **Bağlam Alanı** bölümünden bir alan seçin. |
| **Hedef Tablo** boş | **Veri Kaynakları** sayfasında bağlantının metadata'sını yenileyin. |
| Kaydederken **Request validation failed.** | Hem bir **Kaynak bağlantısı** hem de bir **Hedef Tablo** seçin. |
| **Source connection cannot run the suite's rules; remove them before changing the source: ...** (yeni kaynak, süitin kurallarını çalıştıramıyor) | Yeni veritabanı, mesajda adı geçen kuralları çalıştıramaz. Bu kuralları süitten silin, ardından kaynak bağlantısını değiştirin. |

## İlgili sayfalar

- [Süite kural ekleme](add-rules.md)
- [İş oluşturma ve süit atama](jobs/create-job.md)
