# Çalıştırma sonuçlarını inceleme

Bir işin her çalıştırması, her süitin ve her kuralın sonucuyla birlikte saklanır. Bu sayfa bir çalıştırmayı nasıl bulacağınızı ve ayrıntılarını, bir kontrolde başarısız olan örnek satırlara kadar nasıl okuyacağınızı gösterir.

## Ön koşullar

- Herhangi bir rol. Sonuçlar seçili **Bağlam Alanı** için gösterilir.

## İşi bulma

1. **Veri İzleme → İş Geçmişi** sayfasını açın.
2. Her kart bir işi ve onun **Son çalıştırma** bilgisini gösterir: başlangıç zamanı, süre, durum ve `3 Süitler · 42 Kurallar · 40 başarılı · 2 başarısız` gibi sayaçlar. Hiç çalışmamış bir işte **Henüz çalıştırılmadı** yazar.
3. İş kartına tıklayın.

Bir işin **İş Detayı** sayfasındaki **Çalışma Geçmişini Görüntüle** bağlantısına da tıklayabilirsiniz.

## Çalıştırma geçmişi sayfası

### Filtreler

| Filtre | Ne yapar |
|---|---|
| **İş seçin** | Gösterilecek iş. Pasif işler soluk olarak listelenir. |
| **Durum** | Yalnızca bu durumdaki çalıştırmalar. |
| **Başlangıç tarihi**, **Bitiş tarihi** | Dönem. Varsayılan olarak son 7 gündür; en fazla 90 gün seçilebilir; bitiş tarihi gelecekte olamaz. |

**Filtreleri sıfırla** son 7 güne döner. Filtreleriniz sayfa adresinde saklanır; böylece tarayıcının Geri düğmesi ve paylaşılan bağlantılar filtreleri korur.

### Grafikler

- **Çalıştırma Durumu Dağılımı**: listelenen çalıştırmaların durumlarını gösteren halka grafik. O duruma göre filtrelemek için bir dilime tıklayın; temizlemek için yeniden tıklayın.
- **Çalıştırma Süreleri**: son çalıştırmaların saniye cinsinden süreleri. Yavaşlamaya başlayan çalıştırmaları fark etmek için kullanın.

### Çalıştırma Geçmişi

Tablo, çalıştırmaları en yeniden başlayarak listeler.

| Kolon | Gösterdiği |
|---|---|
| **Tetikleme türü** | **Zamanlanmış**, **Manuel** veya **API** |
| **Durum** | çalıştırmanın durumu; ayrıntılar için [Çalıştırma ve sonuç durumları](../../reference/statuses.md) sayfasına bakın |
| **Başladı**, **Bitti**, **Süre** | zamanlama bilgileri |
| **Özet** | süit ve kural sayısı ile kaç kuralın **başarılı**, **başarısız** veya **hata** ile sonuçlandığı |

**Eksik özet**, çalıştırmanın kesintiye uğradığı (örneğin zaman aşımı nedeniyle) ve sayıların eksik olabileceği anlamına gelir. **Özet yok**, hiçbir sayının mevcut olmadığı anlamına gelir.

**Çalıştırma Detayı** panelini açmak için bir satıra tıklayın.

## Çalıştırma Detayı

**Çalıştırma Detayı**; işi, tetikleme türünü, durumu, başlangıç zamanını ve özeti gösterir. Çalıştırmada iş düzeyinde bir hata olduysa kırmızı renkte gösterilir.

Bunun altında **Süitler** bölümü, çalışan her süiti durumu, veri kaynağı ve tablosu, kontrol edilen satır sayısı ve süresiyle listeler. **Süit Detayı**nı açmak için bir süite tıklayın.

## Süit Detayı ve kural sonuçları

**Süit Detayı**; süitin durumunu, kontrol edilen satırları ve süresini, varsa süit düzeyindeki hatayı ve **Kural Sonuçları**nı gösterir. Geri dönmek için **Çalıştırma Detayına Dön** düğmesine tıklayın.

Her kural sonucu şunları gösterir:

| Öğe | Anlamı |
|---|---|
| ✔ / ✖ ve durum etiketi | Başarılı, başarısız veya hata. |
| Kural adı, kural tanımı | Neyin kontrol edildiği. |
| **Gözlemlenen** | Data Pulse'ın ölçtüğü değer; örneğin bir satır sayısı, bir ortalama veya bir kolon tipi. |
| **Beklenmeyen** | Kuralı kaç satırın ihlal ettiği ve bunların oranı; örneğin `37 (1.85%)`. |
| **Hata Logu** | Kuralın neden tamamlanamadığı. Uzun mesajlar **Daha Fazla Göster** ile genişletilebilir. |
| **Detayı Göster** | Başarısız kontroller için: başlangıç ve bitiş zamanı, **Sonuç Detayı** ve **Başarısız Satır Örneği** (kuralı ihlal eden örnek satırlar). |
| **Konfigürasyonu görüntüle** | Çalıştırma anındaki kural ayarları. |

### Kullanılan konfigürasyonu görüntüleme

Bir kural sonucunda **Konfigürasyonu görüntüle** düğmesine tıklayın. **Kural Konfigürasyonu** penceresi şunları gösterir:

- kural adı; kural o zamandan beri yeniden adlandırıldıysa yanında **(eski adı: *eski ad*)**,
- **Sürüm: v*N***: çalışan kural sürümü,
- her ayar ve o anki değeri. Gizli değerler `••••••` olarak maskelenir.

Böylece biri kuralı değiştirdikten sonra bir sonucu kuralın güncel ayarlarıyla karşılaştırabilirsiniz.

## Denetim geçmişi

Çalıştırma geçmişi sayfasında **Denetim Geçmişi**, işin değişiklik geçmişini gösterir; böylece sonuçlardaki bir değişikliğin işte yapılan bir değişiklikten kaynaklanıp kaynaklanmadığını görebilirsiniz.

## Sorun giderme

| Belirti | Ne yapmalı |
|---|---|
| **Önce bir domain seçin** | **Bağlam Alanı** bölümünden bir alan seçin. |
| Bir çalıştırma görünmüyor | Tarih aralığını genişletin; varsayılan son 7 gündür. **Durum** filtresini temizleyin. |
| **Detayı Göster** görünmüyor | Örnekler yalnızca veri kontrolünde başarısız olan kurallar için vardır; hata veya başarılı sonuçlar için yoktur. |
| Çalıştırma **Hata** durumunda | Her süiti açın, **Hata Logu** olan kuralları bulun ve nedeni giderin. Ayrıntılar için [Sorun giderme](../../help/troubleshooting.md) sayfasına bakın. |

## İlgili sayfalar

- [Çalıştırma ve sonuç durumları](../../reference/statuses.md)
- [Dashboard'u okuma](../monitoring/dashboard.md)
- [Bildirim kuralları oluşturma](../notifications/notification-rules.md)
