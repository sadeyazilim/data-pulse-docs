# Süite kural ekleme

Kural, süitin tablosu hakkında doğru olması gereken tek bir şeyi tanımlar; örneğin *"e-posta hiçbir zaman boş değildir"*. Bu sayfa kuralların nasıl ekleneceğini, düzenleneceğini, kapatılacağını ve silineceğini gösterir.

## Ön koşullar {#prerequisites}

- Kural eklemek, düzenlemek veya silmek için **Admin** rolü. Kuralları her kullanıcı görüntüleyebilir.
- Veri kaynağı ve hedef tablosu belirlenmiş bir süit. Ayrıntılar için [Süit oluşturma](create-suite.md) sayfasına bakın.

## Kural ekleme

1. Süiti açın (**Yönetim → Süitler**, ardından süit kartına tıklayın).
2. **Kurallar** bölümünde <span class="ui">Kural Ekle</span> düğmesine tıklayın.
3. **Kural tanımı**: kontrol türünü seçin. Her seçenek kendi türünü gösterir: hazır kontroller için **(Dahili)**, koşullardan oluşturduğunuz kontroller (örneğin **Query Row Count**) için **(Rehberli)**. Yalnızca bu süitin veritabanıyla çalışan kurallar listelenir.
4. **Kural adı**: kural tanımının adıyla doldurulur. Kurala neyi koruduğunu anlatan bir ad verin; örneğin `E-posta dolu`.
5. **Açıklama**: isteğe bağlıdır.
6. **Öncelik**: 1 ile 10 arası, varsayılan 5.
7. Kuralın ayarlarını doldurun. Ayarlar kural tanımına göre değişir; ayrıntılar için [Kural kataloğu](../reference/rules/index.md) sayfasına bakın.
8. <span class="ui">Kaydet</span> düğmesine tıklayın. **Başarıyla kaydedildi.** mesajını görürsünüz.

Bir ayar eksik veya geçersizse bir mesaj sorunu listeler; örneğin `must have required property 'column'` (zorunlu `column` alanı eksik). Alanı doldurun ve yeniden kaydedin.

!!! tip "Hangi kuralı kullanacağınızdan emin değil misiniz?"
    **Yönetim → Kural Kütüphanesi** sayfasına göz atın. Burada arama yapabilir, kategori tipine ve kategoriye göre filtreleyebilirsiniz; her kart kuralı bir kullanım örneğiyle açıklar. Kütüphanenin kendisinden kural ekleyemezsiniz; süitteki **Kural Ekle** düğmesini kullanın.

## Ayarlar formu

Kural adının altındaki alanlar kural tanımına göre değişir. Kural ayarlarının alan adları uygulamada İngilizce görünür. Şu alan türleri sık kullanılır:

| Alan | Nasıl doldurulur |
|---|---|
| **Column Name**, **Column A**, **Column B** | Hedef tablonun bir kolonunu seçin. Kolonun veri tipi adının altında gösterilir. |
| **Columns**, **Expected Columns** | Birden fazla kolon seçin. |
| **Success Threshold** | Kaydırıcıyı 0 ile 1 arasında hareket ettirin. 1, her satırın uyması gerektiği anlamına gelir; 0.95 satırların %5'inin kuralı ihlal etmesine izin verir. Ayrıntılar için [Başarı eşiği](../reference/rule-settings.md#success-threshold) bölümüne bakın. |
| **Allowed Values**, **Regex Patterns**, **LIKE Patterns** ve diğer listeler | Bir değer yazın ve ++enter++ tuşuna basın. Her değer bir etikete dönüşür. Kaldırmak için etiketteki × işaretine tıklayın. |
| **Minimum Value**, **Maximum Value** ve diğer sayılar | Bir sayı yazın. |
| **Strict Minimum** gibi anahtarlar | Açın veya kapatın. Anahtarın altındaki metin etkisini açıklar. |
| **Row Condition** | Koşul oluşturucuyla bir koşul oluşturun. Ayrıntılar için [Koşullu kurallar](conditional-rules.md) sayfasına bakın. |
| **Allowed Value Pairs** | Çift oluşturucuyla değer çiftleri ekleyin. Ayrıntılar için [Değer çiftleri](../reference/rule-settings.md#value-pairs) bölümüne bakın. |
| **Quantile Ranges** | Kantilleri izin verilen aralıklarıyla birlikte ekleyin. Ayrıntılar için [Kantil aralıkları](../reference/rule-settings.md#quantile-ranges) bölümüne bakın. |
| **Conditions** (Query Row Count, Query Value Frequency) | Satır koşulunda olduğu gibi koşul oluşturucuyla koşulları girin. Ayrıntılar için [Native Query](../reference/rules/consistency.md#native-query) bölümüne bakın. |

Varsayılan değerler sizin için doldurulur. Zorunlu alanlar **\*** ile işaretlidir.

## Kural kartı

**Kurallar** bölümündeki her kural şunları gösterir:

- **kural adı**; kural kapatılmışsa yanında **Pasif** etiketi,
- **kural tanımının** adı ve neyi kontrol ettiği,
- **Öncelik** etiketi ve **sürüm** (`v1`, `v2`, …),
- **Denetim Geçmişi**, **Düzenle** ve **Kuralı sil** düğmeleri.

## Kuralı düzenleme

1. Kural kartındaki **Düzenle** (kalem) düğmesine tıklayın.
2. Adı, açıklamayı, önceliği veya ayarları değiştirin. **Kural tanımı** değiştirilemez; farklı bir kontrol kullanmak için yeni bir kural ekleyin.
3. <span class="ui">Kaydet</span> düğmesine tıklayın.

Kaydedilen her değişiklik kuralın sürümünü bir artırır. Geçmiş çalıştırma sonuçları, o sırada kullanılan sürümü ve ayarları göstermeye devam eder.

!!! warning "Sürüm çakışması"
    Siz kuralı açtıktan sonra başka biri aynı kuralı kaydettiyse, kaydetme işlemi **Version conflict. Expected: X, Actual: Y** mesajıyla başarısız olur. Pencereyi kapatın, kuralı yeniden açın ve değişikliğinizi tekrarlayın.

## Kuralı kapatma ve açma

Bir kuralı silmeden çalışmasını durdurmak için:

1. Kuraldaki **Düzenle** düğmesine tıklayın.
2. Alttaki anahtarı **Pasif** konumuna getirin.
3. <span class="ui">Kaydet</span> düğmesine tıklayın.

Kural kartı griye döner ve **Pasif** etiketini gösterir. İş çalıştığında pasif kurallar atlanır. Kuralı yeniden açmak için anahtarı **Aktif** konumuna getirin.

## Kuralı silme

**Kuralı sil** (çöp kutusu) düğmesine tıklayın ve onaylayın. Kural süitten kaldırılır. Geçmiş çalıştırma sonuçları korunur.

## Sorun giderme

| Belirti | Ne yapmalı |
|---|---|
| Kolon listesi boş veya devre dışı | Süitin veri kaynağı veya hedef tablosu yok ya da tablo listesi yüklenmemiş. Ayrıntılar için [Veri kaynağı bağlama](connect-data-source.md#refresh-metadata) sayfasına bakın. |
| **Connector does not support this rule** | Kural bu veritabanında çalışamaz. Başka bir kural seçin. |

## İlgili sayfalar

- [Kural kataloğu](../reference/rules/index.md)
- [Ortak kural ayarları](../reference/rule-settings.md)
- [Yalnızca bazı satırları kontrol etme (koşullu kurallar)](conditional-rules.md)
