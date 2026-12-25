# Alanlar ve kullanıcılar

Alan, tek bir iş birimine ait çalışma alanıdır. Kişiler yalnızca atandıkları alanları görür. Bu sayfada alanların nasıl oluşturulacağı ve kullanıcıların nasıl atanacağı anlatılır.

## Ön koşullar

- Giriş yapmış her kullanıcı alan oluşturabilir, düzenleyebilir ve silebilir.
- Kullanıcıları bir alana atamak veya alandan çıkarmak için **Admin** rolü gerekir.

## Alan oluşturma

1. **Sistem → Alanlar** sayfasını açın ve <span class="ui">Yeni Alan</span> düğmesine tıklayın.
2. **Alan Adı** — zorunludur ve benzersiz olmalıdır, örneğin `Finance`.
3. **Açıklama** — isteğe bağlıdır.
4. <span class="ui">Kaydet</span> düğmesine tıklayın.

Ad zaten kullanılıyorsa **Domain already exists** (alan zaten mevcut) mesajını görürsünüz.

## Alan bulma

- **Alan ara...** — ad veya açıklamayla eşleşir.
- Her kartta ad, bir **Aktif** etiketi, açıklama ile **Oluşturulma** ve **Son Güncelleme** tarihleri gösterilir.

## Kullanıcıyı alana atama

1. Alan kartında **Kullanıcı Ata** (+ işaretli kişi simgesi) düğmesine tıklayın.
2. **Atanmış kullanıcılar** listesi, erişimi olan kişileri rolleriyle birlikte gösterir.
3. **Kullanıcı** — kişiyi arayın (**Kullanıcı ara...**).
4. **Rol** — isteğe bağlıdır; kişinin bu alandaki rolü, örneğin `DOMAIN_OWNER` veya `DOMAIN_MEMBER`.
5. <span class="ui">Ata</span> düğmesine tıklayın.

Kişi bundan sonra alanı **Bağlam Alanı** altında seçebilir.

Erişimi kaldırmak için **Atanmış kullanıcılar** listesinde kişinin yanındaki kırmızı **Çıkar** düğmesine tıklayın. Bu işlem onay istenmeden hemen geçerli olur.

!!! info "Listede görünmeyen kullanıcılar"
    Kişiler Data Pulse'a ilk kez giriş yaptıktan sonra listede görünür. Onlardan bir kez giriş yapmalarını isteyin, ardından atamayı yapın.

## Alanı düzenleme veya silme

- **Düzenle** (kalem) — adı veya açıklamayı değiştirir.
- **Sil** (çöp kutusu) — onay verdikten sonra alanı kaldırır. **Bu işlem geri alınamaz.** Alanın tüm kullanıcı atamaları da alanla birlikte kaldırılır.

!!! warning "Uyarı"
    Bir alanı yalnızca kişilerin ihtiyaç duyduğu veri kaynaklarını, süitleri veya işleri artık içermiyorsa silin.

## Sorun giderme

| Mesaj | Ne yapmalı |
|---|---|
| **User already assigned to this domain** (kullanıcı bu alana zaten atanmış) | Kişinin zaten erişimi var. |
| **Missing required roles: ['Admin']** (gerekli roller eksik) | Kullanıcıları yalnızca yöneticiler atayabilir. |

## İlgili sayfalar

- [Roller ve yetkiler](../reference/roles.md)
- [Giriş yapma ve ekranı tanıma](../getting-started/signing-in.md#choose-your-context-domain)
