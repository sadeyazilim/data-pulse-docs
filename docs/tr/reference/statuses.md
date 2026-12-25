# Çalıştırma ve sonuç durumları

Çalıştırmalar, süitler ve kurallar bir durumla sonlanır. Bu sayfada her durumun ne anlama geldiği ve ne yapmanız gerektiği açıklanır.

## Çalıştırma ve süit durumları

| Durum | Anlamı | Ne yapmalı |
|---|---|---|
| <span class="chip chip--muted">Yeni</span> | Çalıştırma kaydedildi ancak henüz başlamadı. | Bekleyin. |
| <span class="chip chip--warn">Bekliyor</span> | Çalıştırma başlamayı bekliyor. | Bekleyin. |
| <span class="chip chip--info">İşleniyor</span> | Çalıştırma devam ediyor. | Bekleyin. |
| <span class="chip chip--ok">Başarılı</span> | Tüm kontroller başarılı oldu. Kontrol edilecek bir şey olmayan çalıştırma da başarılı sayılır. | Bir şey yapmanız gerekmez. |
| <span class="chip chip--warn">Kısmi Başarısız</span> | Bazı kontroller başarılı, bazıları başarısız oldu. Teknik hata yok. | Başarısız kuralları ve örnek satırlarını inceleyin. |
| <span class="chip chip--fail">Başarısız</span> | Kontroller başarısız oldu ve hiçbiri başarılı olmadı. Teknik hata yok. | Başarısız kuralları inceleyin — çoğunlukla bir yükleme veya kaynak sorunudur. |
| <span class="chip chip--warn">Kısmi Hata</span> | Bazı kontroller başarılı oldu, bazıları tamamlanamadı. | Hatalı kuralların **Hata Logu** kaydını okuyun. |
| <span class="chip chip--fail">Hata</span> | Kontroller tamamlanamadı ve hiçbiri başarılı olmadı. | **Hata Logu** kaydını okuyun; bağlantıyı ve kuralları kontrol edin. |
| <span class="chip chip--fail">Zaman Aşımı</span> | Çalıştırma azami çalışma süresini aştı ve durduruldu. Sayılar eksik olabilir. | Büyük süitleri birden fazla işe bölün veya *Performans ve Gecikme Tanılaması* raporunda yavaş kuralları kontrol edin. |

Bir çalıştırmada hem başarısız kontroller hem de hatalı kontroller varsa, çalıştırma bir hata durumu alır (**Kısmi Hata** veya **Hata**). Önce hataları giderin, ardından başarısız kontrolleri inceleyin.

## Kural sonuçları

| Sonuç | Anlamı |
|---|---|
| ✔ **Başarılı** | Veri kurala uydu (başarı eşiği dahilinde). |
| ✖ **Başarısız** | Kontrol çalıştı; veri kurala uymadı. **Beklenmeyen** ve **Detayı Göster** hangi satırlar olduğunu gösterir. |
| ✖ **Hata** | Kontrol tamamlanamadı. **Hata Logu** nedenini gösterir. |

## Tetikleme türleri

| Tetikleme türü | Başlatan |
|---|---|
| **Zamanlanmış** | İşin zamanlamalarından biri. |
| **Manuel** | **Çalıştır** düğmesine tıklayan biri. |
| **API** | Data Pulse ekranlarının dışındaki başka bir sistem. |

## Özet sayaçları

Bir çalıştırmanın **Özet** alanında şunlar gösterilir: **Süitler**, **Kurallar**, **başarılı**, **başarısız** ve **hata**. Yalnızca sıfırdan farklı sayaçlar gösterilir.

| Metin | Anlamı |
|---|---|
| **Eksik özet** | Çalıştırma yarıda kesildi (örneğin zaman aşımı nedeniyle); sayılar yalnızca tamamlanan kısmı kapsar. |
| **Eksik özet — sayaç yok** | Çalıştırma, herhangi bir şey sayılmadan önce kesildi. |
| **Özet yok** | Bu çalıştırma için sayı bilgisi yok. |

## Bildirim şablonlarındaki durumlar

Bildirim şablonlarında `{status}`, İngilizce büyük harflerle yazılmış durum koduyla değiştirilir:

| Kod | Durum |
|---|---|
| `SUCCESS` | Başarılı |
| `FAILED` | Başarısız |
| `PARTIAL_FAILED` | Kısmi Başarısız |
| `ERROR` | Hata |
| `PARTIAL_ERROR` | Kısmi Hata |
| `TIMEOUT` | Zaman Aşımı |

## İlgili sayfalar

- [Çalıştırma sonuçlarını inceleme](../guides/jobs/review-results.md)
- [Bildirim kuralları oluşturma](../guides/notifications/notification-rules.md)
