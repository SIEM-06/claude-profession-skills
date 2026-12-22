# Performans, platformlar ve maliyet

Sorgu ya da iş yavaş veya pahalıyken ya da teknoloji seçerken oku.

## 1. Yavaş sorgu

1. Gerçek sayılarla plana bak (`EXPLAIN ANALYZE` komutu çalıştırır; veri değiştiren komutta transaction açıp geri al ya da düz `EXPLAIN` kullan).
2. En çok süre ya da bayt harcayan adımı ve tahmini satır sayısının gerçekten çok saptığı ilk adımı bul.
3. Şu sırayla düzelt:

| Bulgu | Düzeltme |
|---|---|
| Döndürdüğünden çok fazlasını okuyor | Bölüm ya da indeks sütununda **etrafına fonksiyon koymadan** filtrele; daha az sütun seç |
| Join satır çoğaltıyor | Anahtarı düzelt, önce topla |
| Tahminler çok sapmış | İstatistikleri yenile, sorguyu böl |
| Büyük sıralama ya da diske taşma | Daha az sütun, daha erken daha az satır; bellek en son |
| Aynı ağır parça defalarca hesaplanıyor | Tabloya yaz |
| `where date(created_at) = '2026-01-05'` | `where created_at >= timestamptz '2026-01-05 00:00+00' and created_at < timestamptz '2026-01-06 00:00+00'` (PostgreSQL; dilimi kendi lehçendeki sabitin içine yaz, yoksa oturumun saat dilimi günü kaydırır) |

**Satır tabanlı (PostgreSQL, MySQL):** filtreye uyan indeksler ve sıra: önce eşitlik sütunları, sonda aralık. Her indeks yazmayı yavaşlatır. **Sütun tabanlı (ambarlar):** en çok filtrelenen sütuna göre bölümleme ve kümeleme, az sütun.

## 2. Dosyalar ve bölümler

- Sorguların filtrelediği şeye, genelde tarihe göre bölümle. Bir gigabayt ve üzeri bölüm hedefle. Kullanıcı kimliğine göre bölümlemek milyonlarca küçük dosya üretir.
- Çok sayıda küçük dosyayı listelemek ve açmak yavaştır. Düzenli birleştir (compaction).
- Bölüm içinde, en çok kullanılan ikinci filtreye göre sırala ya da kümele.
- Tablo biçimleri (Iceberg, Delta Lake, Hudi) dosyalara transaction, şema değişikliği, time travel ve satır düzeyinde değişiklik ekler. Bakım da ister: birleştirme, eski kopyaların süresini doldurma, sahipsiz dosyaları silme. Seçtiğin biçim sürümünü hangi motorların yalnızca okuyabildiğine değil yazabildiğine bak.

## 3. Spark

Önce gerekli olup olmadığını sor. DuckDB ya da Polars ile tek makine, birçok işte onlarca ile yüzlerce gigabaytı çok daha az işletme yüküyle kaldırır.

| Arayüzdeki işaret | Anlamı | Yapılacak |
|---|---|---|
| Bir görev diğerlerinden çok uzun | Çarpık anahtar | Adaptive execution çözsün; null ya da varsayılan anahtarı ayrı işle; anahtarı tuzla |
| Büyük shuffle | Join ya da gruplama veri taşıyor | Erken filtrele, küçük tarafı broadcast et, yinelenen join'i bucket'la |
| Spill | Bölümler belleğe büyük | Daha çok bölüm, daha az sütun |
| Binlerce minik görev | Fazla bölüm ya da küçük dosya | Coalesce, birleştir |
| Driver belleği bitti | Büyük veride `collect()` ya da `toPandas()` | Dışarı yaz ya da önce topla |
| Aşama tekrar tekrar hesaplanıyor | Yeniden kullanılan sonuçta önbellek yok | Önbelleğe al, sonra bırak |

Yerleşik fonksiyonları tercih et; satır bazlı Python fonksiyonu yavaş, vektörleştirilmiş olanı daha iyidir. "Bir bakayım" diye satır sayma: her eylem planı yeniden çalıştırır.

## 4. Platform seçmek

| Durum | Makul seçim |
|---|---|
| Küçük şirket, tek uygulama veritabanı | Okuma replikasından doldurulan ayrı ve yazılabilir bir PostgreSQL (ya da DuckDB), dbt ya da düz SQL, zamanlayıcı, BI aracı. Replikanın kendisi salt okunurdur: dbt orada tablo kuramaz |
| Tek makinede dosya ve analiz | Parquet ile DuckDB ya da Polars |
| Birkaç kaynak, birkaç analist | Yönetilen bulut ambarı ve yönetilen veri alma |
| Çok büyük, birkaç motor, aynı veride ML ve BI | Açık tablo biçimiyle nesne depolama |
| Saniyeler içinde tepki | Kafka gibi bir günlük ve akış işleyici |

Yalnızca özellikleri değil insanları say: kim güncelleyecek, kim nöbet tutacak? Yönetilen bağlayıcı para, ev yapımı bağlayıcı hafta sonu harcar. Her yeni araç için sor: neyin yerini alacak?

**Karar notu:** ihtiyaç, seçenekler, karar, nedenler, aylık maliyet, nasıl çıkılacağı, ne zaman yeniden bakılacağı.

## 5. Maliyet

- En pahalı on sorguyu ve hattı bul. Genelde faturanın yarısından fazlasıdır.
- Yaygın israf: haftada bir okunan rapor için her saat tam yeniden kurma, gece yenilenen panolar, `SELECT *`, bölüm filtresi yok, kendiliğinden durmayan ambar, sınırsız time travel, okunmayan tablolar.
- Büyük tablolarda bölüm filtresini zorunlu kıl. Sorgu ve kullanıcı başına sınır koy.
- Tablo başına maliyeti okuyan sayısının yanında göster. O konuşma kendini çözer.
- **Büyük işten önce tahmin et:** okunan bayt × bayt fiyatı ya da süre × saat fiyatı × boyut. Bir bölümde dene ve çarp.

## 6. Araçlar değişir

Sürüm ya da özellik önermeden önce (Airflow, dbt, Spark, Iceberg, Delta, bulut ambarı) güncel sürüme ve lisansa bak. Neyi ne zaman kontrol ettiğini söyle.
