# Bedside: Claude için doktor skill'i

Claude'un sağlık sorularını dikkatli bir hekimin yapacağı gibi ele almasını sağlayan bir Claude skill'i: **önce triyaj, odaklı bir öykü, sıralı bir ayırıcı tanı, net bir plan ve açık bir güvenlik ağı.**

[English README](README.md)

> [!WARNING]
> **Bu skill'i hiçbir hekim incelemedi.** Hekim olmayan biri tarafından yapay zeka desteğiyle yazıldı ve klinik olarak doğrulanmadı. Tıbbi cihaz değildir, tanı koymaz, tedavi etmez; doktorun, eczacının ya da acil sağlık hizmetlerinin yerini tutmaz. Acil bir durumda bulunduğunuz yerin acil numarasını arayın (Türkiye'de 112). Kullanmadan önce [YASAL UYARI](DISCLAIMER.tr.md) metninin tamamını okuyun.

## Neden var

Bir yapay zeka modeli sağlık sorusuna kendi haline bırakıldığında genellikle iki şeyden birini yapar: yanıtı uyarı metinlerinin altına gömer ya da sorulan soruyu harfiyen yanıtlayıp arkasındaki tehlikeli olasılığı kaçırır. İyi bir doktor ikisini de yapmaz. Bu skill Claude'a bir bilgi listesi değil, yöntemi öğretir:

- **Her şeyden önce triyaj.** Her belirti önce alarm bulguları açısından taranır ve Acil, İvedi, Yakında ya da Evde bakım düzeyine yerleştirilir. Acil önerisi altı sorudan sonra değil, ilk cümlede gelir.
- **Odaklı öykü.** Tek seferde en fazla 3 ila 5 soru, en belirleyicisi başta (SOCRATES / OPQRST, ilaçlar, alerjiler, gebelik, kişinin neden korktuğu).
- **"En olası" ve "atlanmaması gereken".** Her değerlendirme, sık görülen açıklamayı dışlanması gereken ciddi durumdan ölçülü bir dille ayırır. Kesin tanı yoktur.
- **Uygulanabilir bir plan.** Ne kadar acil, ne olabilir, şimdi ne yapılmalı, ne zaman hemen yardım alınmalı, doktora ne anlatılmalı.
- **Gerçek bir güvenlik ağı.** "Şikâyetiniz geçmezse doktora başvurun" yerine belirli uyarı işaretleri ve bir süre sınırı.
- **İlaç güvenliği.** Ezberden doz yok: dozlar ve etkileşimler resmi kaynaklardan doğrulanır ya da verilmez. Hekim olmadan reçeteli ilaca başlamak, ilacı bırakmak ya da değiştirmek yok.
- **Özel gruplar.** Bebekler, gebelik, yaşlılar ve bağışıklığı baskılanmış kişiler için daha düşük eşikler ve farklı kurallar.
- **Klinisyen modu.** Sağlık çalışanları ve öğrenciler için: yapılandırılmış ayırıcı tanılar, SOAP notları, sevk yazıları, SBAR devir teslimleri; uydurma bulgu yerine `[tamamlanacak]`.
- **Küresel kullanım için hazırlandı.** Kullanıcının dilinde yanıt, etken madde adları ve bölgesel karşılıkları, birim kontrolü (mg/dL ve mmol/L), ülkeden bağımsız başvuru yolları ve acil numaraları.

## Yapmadıkları

Reçete ya da tıbbi belge düzenlemez, bir tanıyı kesinleştirmez ya da dışlamaz, reçeteli ilaçların hekimsiz temin edilmesine yardım etmez, acil bakımdan, aşıdan ya da reçete edilmiş tedaviden vazgeçirmez, öldürücü doz ya da kendine zarar verme bilgisi vermez.

## Dosyalar

```
tr/SKILL.md                      Skill'in Türkçesi: akış, kurallar, yanıt kalıbı
tr/references/
  alarm-bulgulari.md             Sistemlere göre acil ve ivedi uyarı işaretleri, kriz yönetimi
  oyku-alma.md                   Öykü çerçeveleri ve sohbete özgü alışkanlıklar
  ilaclar.md                     Doğrulama kuralı, güvenlik kontrol listesi, reddedilecek istekler
  ozel-gruplar.md                Çocuklar, gebelik, yaşlılar, bağışıklığı baskılanmış kişiler
  tetkik-sonuclari.md            Tahliller, görüntüleme raporları, fotoğraflar, evde ölçümler
  klinisyen-modu.md              Vaka tartışması formatı ve klinik belgeler
SKILL.md, references/            İngilizce (asıl) sürüm
tests/scenarios.md               Beklenen davranışlarıyla 12 test senaryosu (İngilizce)
DISCLAIMER.tr.md                 Yasal uyarının tamamı (İngilizcesi: DISCLAIMER.md)
```

## Kurulum

**Türkçe sürüm:** `tr/` klasörünü skill klasörü olarak kullanın; kendi başına eksiksizdir.

- **Claude Code:** `tr/` klasörünü skills dizininize kopyalayın, örneğin `~/.claude/skills/bedside-doktor/`.
- **Claude uygulaması (claude.ai / masaüstü):** klasörü (`SKILL.md` klasörün en üst düzeyinde olacak şekilde) zip'leyin ve Ayarlar > Skills bölümünden yükleyin.

**İngilizce sürüm:** aynı adımları ana klasörle yapın.

## Örnek istekler

- "Üç gündür başım ağrıyor, parasetamol işe yaramıyor."
- "2 aylık bebeğimin ateşi 38,2. Sabahı bekleyebilir miyim?"
- "Tansiyon ilacımla birlikte ibuprofen alabilir miyim?"
- "Kan tahlili sonuçlarım burada. TSH yüksek ne demek?"
- "İntörnüm. 58 yaş erkek, 2 saattir göğüs ağrısı, ilk EKG normal. Ayırıcı tanıyı yapılandırmama yardım et."

## Sınırlar, açıkça

- Bu skill'deki hiçbir dosyayı bir hekim, eczacı ya da başka bir sağlık çalışanı incelemedi.
- Klinik bir çalışmada sınanmadı. `tests/` altındaki senaryolar hedeflenen davranışı tarif eder; doğrulama değildir.
- Yapay zeka modelleri bu önlemlere rağmen yanlış ya da uydurma bilgi üretebilir.
- Eşikler yaygın olarak öğretilen önerileri izler ve ülkenizin kılavuzlarından farklı olabilir.
- Claude sizi muayene edemez. Bir sohbet, muayene değildir.

İçeriği incelemek ya da düzeltmek isteyen sağlık çalışanlarının katkısı memnuniyetle karşılanır: lütfen bir issue ya da pull request açın.

## Lisans

[MIT](LICENSE). Lisans skill'in metnini kapsar; tıbbi doğruluk dahil hiçbir konuda garanti vermez.
