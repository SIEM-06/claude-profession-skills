# Veri kalitesi, sözleşmeler ve işletme

Test eklerken, arayüz üzerinde anlaşırken, olay yönetirken ya da hassas veriyle çalışırken oku.

## 1. Emeğe göre değerli testler

| Test | Neyi yakalar | Başarısız olunca |
|---|---|---|
| Anahtar tekil ve dolu | Join ve yeniden çalıştırma tekrarları | Durdur |
| Kaynağın tazeliği | Akış gelmedi | Durdur ya da uyar |
| Aynı haftanın gününe göre hacim | Yarım ya da çift yükleme | Uyar; uçlarda durdur |
| Referanslar var | Kayıp boyut satırları | Sınırlı uyarı |
| Kabul edilen değerler | Kaynakta yeni durum | Uyar |
| Toplamlar kaynağa eşit | Kaybolan ya da ikiye katlanan para | Finansta durdur |
| İş kuralı (`shipped_at >= paid_at`) | Mantık ve kaynak hataları | Duruma göre |
| Kilit sütunların dağılımı | Birim ya da para birimi değişimi | Uyar |

- Yanlış veri eski veriden kötüyse **durdur**, yoksa **uyar.** Buna tüketiciyle karar ver.
- **Yaz, test et, yayımla:** gizli tabloya kur, test et, sonra değiştir. Tüketici test edilmemiş hali hiç görmez. `dbt build` tek başına bunu yapmaz: önce tabloyu değiştirir, sonra test eder; hata yalnızca alttaki modelleri durdurur. Ayrı bir şemaya ya da dala kur, testler geçince değiştir.
- Sınırları geçmişten belirle. Hep başarısız olan test, insanlara testleri yok saymayı öğretir.
- Başarısız satırlar saklanır; inceleme örneklerle başlar.

## 2. Mutabakat

Gün ve kaynak bazında karşılaştır: satır sayısı, tekil anahtar, ana tutarların toplamı, en erken ve en geç zaman.

```sql
select coalesce(s.d, t.d) as d, s.n as source_n, t.n as target_n, s.keys as source_keys, t.keys as target_keys,
       s.amt as source_amt, t.amt as target_amt
from (select order_date as d, count(*) as n, count(distinct order_id) as keys, sum(amount_eur) as amt
      from src_orders where ordered_at < :cutoff group by 1) s
full outer join (select order_date as d, count(*) as n, count(distinct order_id) as keys, sum(amount_eur) as amt
      from mart_orders where ordered_at < :cutoff group by 1) t on s.d = t.d
where s.n is distinct from t.n or s.keys is distinct from t.keys or s.amt is distinct from t.amt
order by 1;
```

İki tarafın da kesim saati aynı olmalı, yoksa bugün hep farklı çıkar; para birimi de aynı olmalı. Tam ondalık tutarlar birebir tutmalı; toleransı yalnızca kur çevriminin yuvarladığı yerde tanı. Tutan satır sayısı tek başına az şey kanıtlar: bir sipariş iki kez, bir başkası hiç yoksa sayı yine aynıdır.

## 3. Üretici ile tüketici arasında sözleşme

```yaml
dataset: orders
owner: shop-team            # a team, with a channel
grain: one row per order
key: [order_id]
freshness: complete by 06:00 Europe/Istanbul for the previous day
columns:
  order_id:   {type: string, required: true}
  status:     {type: string, allowed: [placed, paid, shipped, cancelled]}
  amount_eur: {type: "decimal(12,2)", required: true, meaning: "gross, including tax, before refunds"}
  email:      {type: string, sensitive: true}
deletes: soft, column deleted_at
changes: additions any time; removals and changes of meaning with 30 days notice and a new version
```

Sözleşme ancak **üreticinin CI'ında kontrol ediliyorsa** işler. Yoksa bir dilektir.

**Şema değişiklikleri:** isteğe bağlı sütun eklemek güvenlidir. Yeniden adlandırmak değildir: yenisini ekle, ikisini doldur, tüketicileri taşı, eskisini kaldır. Aynı ad altında değişen anlam en kötü durumdur, çünkü hiçbir şey hata vermez. Yeni ad ver.

## 4. Sayılar tutmadığında

1. İki sorguyu, saat dilimini, filtreleri, çekilme zamanını al.
2. En kaba düzeyde karşılaştır, sonra fark tek yerde kalana kadar böl (gün, ülke, ürün).
3. Katman katman git: kaynak, ham, staging, mart, rapor. İlk farkı bul.
4. Yalnızca bir tarafta olan tek tek anahtarları al.
5. Olağan nedenler: join kaynaklı tekrar, saat dilimi, iptal ya da test kayıtları, geç satırlar, para birimi, iadeler, farklı tanım. Sonuncusu hata değil, verilmesi gereken bir karardır.
6. Bulduğun sayılar farka **denk gelmeli.** "Çoğunlukla saat dilimi" bitmiş iş değildir.

## 5. Olaylar

Kullanıcılara erken söyle ("salıdan beri satış rakamları yanlış, kullanmayın, sonraki bilgi 14:00'te"), yayılmayı durdur (yayımlamayı kes, panoyu işaretle), düzelt, backfill yap, mutabakat yap, yeniden haber ver. Sonra bunu yakalayacak testi ekle.

**Runbook kaydı:** hat ne yapar, sahip, kaynağın muhatabı, yeniden çalıştırma komutu, backfill komutu, yeniden çalıştırmak güvenli mi: evet ya da hayır, ona ne bağlı, bilinen hatalar.

**Tablo başına söz:** tazelik, eksiksizlik, destek saatleri. Ölç ve sonucu yayımla.

## 6. Hassas veri

- Sütunları ham katmana inmeden **önce** sınıflandır. Kimsenin ihtiyaç duymadığı kişisel veriyi atmak ya da token'a çevirmek, "önce hamı yükle" kuralının istisnasıdır. Gereken kişisel veriyi token ile birleşen ayrı bir tabloda tut; böylece ham dosyalar ve geçmiş kopyaları onu taşımaz, biri silinmek istediğinde de değişmeden kalabilir.
- E-posta ya da telefonu hash'lemek anonimleştirme değil takma addır: bilinen değerler hash'lenip karşılaştırılabilir. Anahtarlı hash ya da token kullan, yine de kişisel veri say.
- Role göre erişim, ambarda satır ve sütun kuralları, erişim kayıtları.
- **Silme her yere ulaşmalı:** ham dosyalar, kopyalar, kendi döngüsünde yedekler, dışa aktarımlar, eğitim setleri. Kişiden tablolara harita tut. Zamanda geri gidebilen tablo biçimlerinde silinen satır, eski kopyalar süresi dolana kadar kalır.
- Test ortamında sentetik ya da maskeli veri.

## 7. Okunan belge

Yayımlanan her tablo için: tek cümle amaç, tane, sahip, tazelik, üç örnek sorgu, bilinen tuzaklar. Metrikler için: tanım, formül, filtreler, saat dilimi, sahip. Soy ağacını koddan üret. Aylardır kimsenin okumadığı tabloyu sorup kaldır.

## 8. Makine öğrenmesi için veri

- Geçmişi sakla, yoksa geçmişteki bir anın özellikleri kurulamaz.
- Yalnızca ne zaman olduğunu değil **değerin ne zaman öğrenildiğini** de ver.
- Eğitim seti yeniden kurulabilsin diye kopya ya da tablo sürümü.
- Değişen tanımları duyur: pano kullanıcısı fark eder, model etmez.
