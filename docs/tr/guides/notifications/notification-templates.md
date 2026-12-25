# Bildirim şablonlarını yönetme

Şablon, bir bildirimin ne söyleyeceğini belirler. Webhook için şablon, yapılacak çağrıyı tanımlar: web adresi, parametreler ve oturum açma şekli. Şablonlar, çalıştırmanın ayrıntılarıyla değiştirilen `{job_name}` gibi yer tutucular içerir.

## Ön koşullar

- **Admin** veya **DomainManager** rolü.

## Bildirim Şablonları sayfası

**Sistem → Bildirim Şablonları** sayfasını açın.

- **Şablon ara...**: bir şablonu adıyla bulur.
- **Tüm tipler**: tek bir kanal tipine (**E-posta**, **Uygulama içi** veya **Webhook**) ait şablonları gösterir.
- <span class="ui">Yeni Şablon</span>: bir şablon oluşturur.

Tablo **Ad**, **Kanal tipi**, **Varsayılan** ve **Oluşturulma** kolonlarını, **Düzenle** ve **Sil** işlemleriyle birlikte gösterir.

İki hazır şablon vardır: **Default Email Template** (varsayılan e-posta şablonu) ve **Default In-App Template** (varsayılan uygulama içi şablon). Hazır bir Webhook şablonu yoktur; bir bildirim kuralına webhook alıcısı eklemeden önce bir tane oluşturun.

## Şablon oluşturma veya düzenleme

1. <span class="ui">Yeni Şablon</span> düğmesine veya bir satırdaki **Düzenle** düğmesine tıklayın.
2. **Şablon adı**: zorunludur, en fazla 100 karakter.
3. **Kanal tipi**: **E-posta**, **Uygulama içi** veya **Webhook**. Şablon oluşturulduktan sonra değiştirilemez. **Webhook** için [Webhook şablonları](#webhook-templates) bölümüyle devam edin.
4. **Konu şablonu**: e-postanın konusu. Yalnızca **E-posta** için gösterilir.
5. **Gövde şablonu**: zorunludur; bildirimin metni.
6. Bir yer tutucu eklemek için imleci istediğiniz yere getirin ve **Kullanılabilir değişkenler** altındaki bir etikete tıklayın.
7. Bir bildirim kuralı alıcısında şablon seçilmediğinde bu şablonun kullanılmasını istiyorsanız **Bu kanal için varsayılan şablon yap** seçeneğini açın. Webhook şablonlarında bu seçenek yoktur; webhook alıcısının şablonu her zaman kuralda seçilir.
8. Sonucu **Canlı önizleme** bölümünde kontrol edin (aşağıya bakın).
9. <span class="ui">Kaydet</span> düğmesine tıklayın.

### Örnek

```text
Konu:   [Data Pulse] {job_name} {status} durumuyla tamamlandı

Gövde:  "{job_name}" işi {status} durumuyla tamamlandı.
        Kontrol edilen kural: {total_rules}
        Başarılı: {passed_rules} · Başarısız: {failed_rules} · Hata: {error_rules}
        Çalıştırma ID: {run_id}
        {error}
```

Tüm yer tutucular [Şablon yer tutucuları](../../reference/placeholders.md) sayfasında listelenir.

## Şablonu önizleme

Pencerenin sağ tarafı bir **Canlı önizleme** alanıdır.

1. İsterseniz **Örnek bağlam (JSON)** içindeki örnek değerleri düzenleyin; örneğin `"status"` değerini `"FAILED"` yapın.
2. **Önizle** düğmesine tıklayın.
3. Oluşturulan **Konu** (yalnızca E-posta için) ve **Gövde** aşağıda görünür.

Örnek geçerli bir JSON değilse **Örnek bağlam geçerli JSON olmalıdır.** mesajını görürsünüz.

## Webhook şablonları {#webhook-templates}

Webhook şablonu, bir bildirim kuralı her tetiklendiğinde başka bir sisteme (örneğin bir talep yönetim aracına veya sohbet botuna) yapılacak çağrıyı tanımlar. Pencerede **Konu şablonu** ve **Gövde şablonu** yerine çağrının alanları gösterilir.

### Çağrıyı tanımlama {#define-the-call}

1. **Şablon adı** girin ve **Kanal tipi** olarak **Webhook** seçin.
2. Adresin yanındaki **GET** / **POST** düğmesiyle yöntemi seçin. Varsayılan: **GET**.
3. **İstek URL'i**: `http://` veya `https://` ile başlayan tam adres; örneğin `https://api.example.com/hook`. Burada yer tutucu kullanılamaz. Adres ve parametreler düz metin olarak saklanır; bu yüzden token veya şifreyi buraya yazmayın, **Kimlik doğrulama** bölümünde girin.
4. **Parametreler** bölümünde <span class="ui">Parametre ekle</span> düğmesine tıklayın ve gönderilecek her bilgi için **Ad** ve **Değer** girin. Değerler `{job_name}` gibi yer tutucular içerebilir. Bir satırı kaldırmak için × (**Parametreyi kaldır**) işaretine tıklayın; tamamen boş satırlar yok sayılır.
    - **GET** seçiliyse parametreler adrese sorgu dizesi (query string) olarak eklenir.
    - **POST** seçiliyse parametreler, her parametre bir alan olacak şekilde JSON gövdesi olarak gönderilir.
5. **Kimlik doğrulama** bölümünde Data Pulse'ın diğer sistemde nasıl oturum açacağını seçin (aşağıya bakın).
6. Bir yer tutucu eklemek için **Kullanılabilir değişkenler** altındaki bir etikete tıklayın. İmleç bir parametrenin **Değer** alanındaysa yer tutucu oraya eklenir; değilse yer tutucunun adını taşıyan yeni bir parametre eklenir.
7. Çağrıyı **Canlı önizleme** bölümünde kontrol edin, ardından <span class="ui">Kaydet</span> düğmesine tıklayın. Adres, parametreler ve kimlik doğrulama geçerli olana kadar **Kaydet** devre dışı kalır.

### Örnek {#webhook-example}

*Bir iş başarısız olduğunda başka bir sistemde kayıt açmak.*

| Alan | Değer |
|---|---|
| Yöntem | **POST** |
| İstek URL'i | `https://tickets.example.com/api/incidents` |
| Parametreler | `title` = `Data Pulse: {job_name} {status}` · `run` = `{run_id}` · `failed` = `{failed_rules}` |
| Kimlik doğrulama tipi | **Bearer token** |

### Kimlik doğrulama {#authentication}

| Kimlik doğrulama tipi | Girdiğiniz bilgi | Diğer sisteme gönderilme şekli |
|---|---|---|
| **Yok** | hiçbir şey | — |
| **Bearer token** | **Token**: yalnızca token'ı yapıştırın | `Authorization: Bearer <token>` |
| **Basic auth** | **Kullanıcı adı** ve **Şifre** | `Authorization: Basic …` |
| **API anahtarı** | **Header adı** (varsayılan `X-API-Key`) ve **API anahtarı** | belirttiğiniz header |
| **Özel header'lar** | bir veya daha fazla **Header** ve **Değer** satırı; <span class="ui">Gizli header ekle</span> yeni satır ekler | girdiğiniz header'lar |

Token, şifre ve anahtarlar şifreli saklanır ve bir daha gösterilmez; size de gösterilmez.

### Kayıtlı gizli bilgileri olan bir şablonu düzenleme {#edit-saved-secrets}

Kimlik doğrulama bilgisi kayıtlı bir Webhook şablonunu açtığınızda kayıtlı header'lar maskelenmiş olarak gösterilir; örneğin `Authorization: ••••`. Bunlarla ne yapılacağını seçin:

- **Kayıtlıyı koru**: değiştirmeden saklar (başlangıçtaki seçim).
- **Değiştir**: yeni değerler girersiniz. Burada **Yok** seçmek kayıtlı değerleri kaldırır.
- **Tümünü kaldır**: kaydettiğinizde hepsini siler.

Kayıtlı gizli bilgiler, kaydedildikleri **İstek URL'i** ile birlikte geçerlidir. Adresi değiştirirseniz **Değiştir** veya **Tümünü kaldır** seçeneğini kullanın.

### Çağrıyı önizleme {#preview-the-call}

Örnek değerlerle yapılacak çağrıyı görmek için **Önizle** düğmesine tıklayın:

- **İstek · GET** veya **İstek · POST**: GET için sorgu dizesiyle birlikte tam adres.
- **Gizli header'lar**: header adları; değerleri maskelenir.
- **JSON gövdesi**: gövde; yalnızca POST için.

**Örnek bağlam (JSON)** önizlemenin altında kapalı olarak durur; örnek değerleri değiştirmek için açın.

### Diğer sistemin aldıkları {#what-the-other-system-receives}

- Diğer sistem `2xx` durum koduyla yanıt verdiğinde çağrı teslim edilmiş sayılır. Yönlendirmeler (redirect) izlenmez ve başarısız sayılır.
- Diğer sistem geçici olarak erişilemezse veya çok yavaş yanıt verirse çağrı birkaç kez yeniden denenir. Diğer hatalar yeniden denenmez.
- Her çağrı bir `X-DataPulse-Delivery-Id` header'ı taşır. Aynı bildirim iki kez ulaşırsa teslim numarası aynıdır; diğer sistem tekrarı yok sayabilir.

### Webhook mesajları {#webhook-messages}

| Mesaj | Ne yapmalı |
|---|---|
| **İstek URL'i zorunludur.** / **Geçerli bir http veya https URL'i girin.** | `http://` veya `https://` ile başlayan tam adresi girin. |
| **URL'de değişken kullanılamaz; değişkenleri parametre değerlerinde kullanın.** | Yer tutucuyu bir parametreye taşıyın. |
| **URL'e kullanıcı adı veya şifre yazmayın; gizli header kullanın.** | Bunları adresten kaldırın; **Basic auth** veya başka bir kimlik doğrulama tipi kullanın. |
| **Her parametrenin bir adı olmalıdır.** / **Parametre adları benzersiz olmalıdır.** | Her parametreye ayrı bir ad verin. |
| **Parametre adları yalnız harf, rakam, '_', '.' ve '-' içerebilir.** | Parametrenin adını değiştirin. |
| **Parametre değeri en fazla 1000 karakter olabilir.** / **En fazla 50 parametre tanımlanabilir.** | Değerleri kısaltın veya daha az parametre gönderin. |
| **Her gizli header'ın adı ve değeri olmalıdır.** / **Gizli header adları benzersiz olmalıdır.** / **Geçersiz header adı.** | Header satırlarını tamamlayın veya düzeltin. |
| **Bu header sistem tarafından ayarlanır, kullanılamaz.** | Başka bir header adı kullanın. `Host`, `Content-Type` ve `User-Agent` gibi adlar ayrılmıştır. |
| **Header değeri yalnızca yazdırılabilir ASCII karakterler içerebilir (Türkçe karakter ve satır sonu kullanılamaz) ve 4096 karakteri aşamaz.** | Değerden Türkçe karakterleri ve satır sonlarını kaldırın. |
| **En fazla 20 gizli header tanımlanabilir.** | Gerekmeyen header'ları kaldırın. |
| **Token'ı girin.** / **Kullanıcı adı ve şifreyi girin.** / **Header adını ve API anahtarını girin.** | Kimlik doğrulama alanlarını doldurun. |
| **Kullanıcı adı ':' içeremez.** | İki nokta içermeyen bir kullanıcı adı kullanın. |
| **URL değiştiğinde kayıtlı gizli header'lar korunamaz. Değiştirin veya kaldırın.** | **Değiştir** veya **Tümünü kaldır** seçeneğini kullanın. |

## Şablon yazma kuralları

- Yer tutucular tek süslü parantez kullanır: `{job_name}`.
- Bilinmeyen bir yer tutucu boş metinle değiştirilir.
- Süslü parantezin kendisini göstermek için iki kez yazın: `{{` veya `}}`. Eşi olmayan tek bir `{` veya `}`, şablonun oluşturulmasını engeller.
- Webhook şablonlarında yer tutucular yalnızca parametre değerlerinde çalışır; adreste veya parametre adlarında çalışmaz.
- Varsayılan şablon silinemez. Kaldırmak istiyorsanız önce başka bir şablonu varsayılan yapın.
- Bir bildirim kuralında kullanılan Webhook şablonu silinemez.

## Şablon silme

Satırdaki **Sil** düğmesine tıklayın ve onaylayın. **Bu işlem geri alınamaz.**

**Şablon bir bildirim kuralında kullanılıyor; önce kuraldan kaldırın.** mesajını görürseniz, Webhook şablonunu kullanan tüm bildirim kurallarını (pasif olanlar dahil) açın ve başka bir şablon seçin ya da alıcıyı kaldırın. Ardından şablonu silin.

## İlgili sayfalar

- [Şablon yer tutucuları](../../reference/placeholders.md)
- [Bildirim kuralları oluşturma](notification-rules.md)
