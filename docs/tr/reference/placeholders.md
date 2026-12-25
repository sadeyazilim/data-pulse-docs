# Şablon yer tutucuları

Bu yer tutucuları bir [bildirim şablonunun](../guides/notifications/notification-templates.md) **Konu şablonu** ve **Gövde şablonu** alanlarında veya bir [Webhook şablonunun](../guides/notifications/notification-templates.md#webhook-templates) parametre değerlerinde kullanın. Her biri, bildirimi tetikleyen çalıştırmanın bilgileriyle değiştirilir.

Webhook şablonunda yer tutucular **İstek URL'i** alanında veya parametre adlarında kullanılamaz.

| Yer tutucu | Yerine gelen değer | Örnek |
|---|---|---|
| `{job_name}` | İşin adı | `CRM daily checks` |
| `{job_id}` | İşin numarası | `12` |
| `{status}` | Çalıştırmanın son durumu, kod olarak (aşağıya bakın) | `PARTIAL_FAILED` |
| `{run_id}` | Çalıştırmanın numarası | `4821` |
| `{job_run_id}` | `{run_id}` ile aynı | `4821` |
| `{trigger_type}` | Çalıştırmanın nasıl başlatıldığı: `SCHEDULED`, `MANUAL` veya `API` | `SCHEDULED` |
| `{started_date}` | Çalıştırmanın başladığı zaman, UTC olarak | `2026-11-19 06:00:00.123456+00:00` |
| `{finished_date}` | Çalıştırmanın bittiği zaman, UTC olarak | `2026-11-19 06:00:12.654321+00:00` |
| `{duration_ms}` | Milisaniye cinsinden çalışma süresi | `12531` |
| `{suite_count}` | Çalışan süit sayısı | `3` |
| `{total_rules}` | Kontrol edilen kural sayısı | `42` |
| `{passed_rules}` | Başarılı olan kurallar | `40` |
| `{failed_rules}` | Veri kontrolü başarısız olan kurallar | `2` |
| `{error_rules}` | Tamamlanamayan kurallar | `0` |
| `{error}` | Varsa çalıştırmanın hata mesajları; yoksa boş | `Connection timeout` |
| `{is_incomplete}` | Çalıştırma yarıda kesildiyse ve sayılar eksik olabilirse `True`, aksi halde `False` | `False` |

## Durum kodları

| `{status}` | Uygulamada görünen |
|---|---|
| `SUCCESS` | Başarılı |
| `FAILED` | Başarısız |
| `PARTIAL_FAILED` | Kısmi Başarısız |
| `ERROR` | Hata |
| `PARTIAL_ERROR` | Kısmi Hata |
| `TIMEOUT` | Zaman Aşımı |

## Yazım kuralları

- Tek süslü parantez kullanın: `{job_name}`.
- Bilinmeyen yer tutucular boş metinle değiştirilir — yazımı **Önizle** ile kontrol edin.
- Süslü parantezin kendisini göstermek için iki kez yazın: `{{` ve `}}`.
- Saatler UTC'dir. Okuyucularınız yerel saat bekliyorsa bunu metinde belirtin.

## Örnek

```text
Konu:     Data Pulse — {job_name}: {status}

Gövde:    "{job_name}" işinin {run_id} numaralı çalıştırması {status} durumuyla tamamlandı.

          Başlangıç: {started_date} (UTC)
          Süre:      {duration_ms} ms
          Kurallar:  {total_rules} kontrol edildi · {passed_rules} başarılı · {failed_rules} başarısız · {error_rules} hata

          {error}
```

## İlgili sayfalar

- [Bildirim şablonlarını yönetme](../guides/notifications/notification-templates.md)
- [Çalıştırma ve sonuç durumları](statuses.md)
