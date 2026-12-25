# Sistem zamanlanmış görevleri

Data Pulse, sizin işlerinizin yanı sıra kendi bakım görevlerini de bir zamanlamaya göre çalıştırır; örneğin tablo listelerinin gece yenilenmesi ve rapor rakamlarının gece güncellenmesi. Yöneticiler bu sayfada bu görevleri görebilir ve ne zaman çalışacaklarını değiştirebilir.

!!! warning "Dikkatli değiştirin"
    Bu görevler platformun çalışmasını sağlar. Zamanlamalarını yalnızca nedenini biliyorsanız veya Data Pulse destek ekibiniz istediğinde değiştirin. Platformla birlikte gelen görevleri silmeyin.

## Ön koşullar

- **Admin** rolü.

## Görev listesi

**Sistem → Sistem Zamanlanmış Görevleri** sayfasını açın.

| Sütun | Gösterdiği |
|---|---|
| **Görev adı** | Görev. Açıklamasını görmek için imleci üzerine getirin. **Pasif (arayüz dışında ayarlandı)**, görevin bu sayfanın dışında kapatıldığı anlamına gelir. |
| **Kuyruk** | Görevin ait olduğu işleme grubu. |
| **Tetikleme periyodu**, **Tetikleme saati**, **Tetikleme günü** | Ne zaman çalıştığı, örneğin *Günlük · 02:00 · Her gün*. |
| **Son çalışma** | En son ne zaman çalıştığı. |
| **Etkin** | Görevi duraklatmak veya sürdürmek için anahtar. |
| **İşlemler** | **Düzenle** ve **Sil**. |

## Görevi duraklatma veya sürdürme

**Etkin** anahtarına tıklayın. **Görev duraklatıldı.** veya **Görev etkinleştirildi.** mesajını görürsünüz. Duraklatılan görev ayarlarını korur ve etkinleştirdiğiniz anda yeniden çalışmaya başlar.

## Görevin çalışma zamanını değiştirme

1. Görevde **Düzenle** düğmesine tıklayın.
2. **Cron ifadesi** altında **Tetikleme periyodu** seçin ve alanları doldurun. Alanlar [iş zamanlamaları](../reference/schedule-options.md) gibi çalışır, tek bir ek farkla: günlük, haftalık, aylık ve yıllık görevlerde **Saat ekle** ile birden fazla saat ekleyebilirsiniz (en fazla 24).
3. İsterseniz **Açıklama** alanını düzenleyin (en fazla 1000 karakter).
4. <span class="ui">Kaydet</span> düğmesine tıklayın. **Görev güncellendi.** mesajını görürsünüz.

### Rapor rakamlarını tek bir gün için yeniden oluşturma

Rapor güncelleme görevinde bir **Hedef gün** alanı bulunur. Bir önceki günü güncellemek için (normal davranış) bu alanı boş bırakın. Belirli bir günün rakamlarını yeniden oluşturmak için, örneğin verileri düzelttikten sonra, **Hedef gün** alanını ayarlayın ve kaydedin.

## Görev oluşturma veya silme

Bir görevi silmek onu zamanlamadan kaldırır ve geri alınamaz.

## İlgili sayfalar

- [Zamanlama seçenekleri](../reference/schedule-options.md)
- [İzleme ve raporlama](../guides/monitoring/index.md)
