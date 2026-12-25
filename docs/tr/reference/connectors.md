# Bağlayıcı türleri ve alanları

Bu sayfada, **Kaynak Bağlantıları** iletişim penceresinde her bağlayıcının gösterdiği alanlar listelenir. **\*** zorunlu alanları gösterir; varsayılan değerler köşeli parantez içinde verilmiştir. Adımlar için [Veri kaynağı bağlama](../guides/connect-data-source.md) sayfasına bakın.

!!! tip "Salt okunur bir veritabanı kullanıcısı kullanın"
    Data Pulse verilerinizi yalnızca okur. Veritabanı ekibinizden, yalnızca kontrol etmek istediğiniz tabloları okuyabilen ve başka hiçbir yetkisi olmayan bir kullanıcı isteyin.

## RDBMS

=== "PostgreSQL"

    | Alan | Notlar |
    |---|---|
    | **Host** \* | Sunucu adı veya IP adresi. |
    | **Port** | [5432] |
    | **Database** \* | Veritabanı adı. |
    | **Schema** | [public] |
    | **SSL Mode** | [SSL Required (Recommended)]. Seçenekler: **Disabled** (yalnızca yerel/test), **SSL Required (Recommended)**, **Verify CA Certificate**, **Verify Full Certificate Chain** (en güvenli). |
    | **Username** \*, **Password** \* | Kimlik bilgileri. |

=== "MySQL"

    | Alan | Notlar |
    |---|---|
    | **Host** \* | |
    | **Port** | [3306] |
    | **Database** \* | |
    | **Enable SSL/TLS** | [kapalı] |
    | **Verify SSL Certificate** | [açık] |
    | **Username** \*, **Password** \* | Kimlik bilgileri. |

=== "Oracle"

    | Alan | Notlar |
    |---|---|
    | **Host** \* | |
    | **Port** | [1521] |
    | **Service Name** | Örneğin `ORCL`. |
    | **SID** | Servis adına alternatiftir. |
    | **Username** \*, **Password** \* | Kimlik bilgileri. |

=== "SQL Server"

    | Alan | Notlar |
    |---|---|
    | **Host** \* | |
    | **Port** | [1433] |
    | **Database** \* | |
    | **Encrypt Connection** | [açık] |
    | **Trust Server Certificate** | [kapalı] — yalnızca geliştirme veya test sunucularında açın. |
    | **Username** \*, **Password** \* | Kimlik bilgileri. |

## Data_Warehouse

=== "ClickHouse"

    | Alan | Notlar |
    |---|---|
    | **Host** \* | |
    | **Port** | [8123] — HTTP için 8123, HTTPS için 8443. |
    | **Database** \* | |
    | **Secure HTTPS/TLS Connection** | [kapalı] |
    | **Verify SSL Certificate** | [açık] |
    | **Read-Only Username** \* | Kullanıcının ClickHouse'ta **mutlaka** salt okunur bir profili olmalıdır. |
    | **Password** \* | |

## Düzenlerken kimlik bilgileri

Kaydedilmiş kimlik bilgileri hiçbir zaman gösterilmez. Bir bağlantıyı düzenlerken, kayıtlı kimlik bilgilerini korumak için bu alanları boş bırakın veya değiştirmek için doldurun.

## İlgili sayfalar

- [Veri kaynağı bağlama](../guides/connect-data-source.md)
