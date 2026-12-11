# Üretken Üretim: Hat ve Şablonlar

Mod B için referans. Araca özgü sözdizimi sık değiştiği için bilerek dışarıda bırakıldı. Bir araç adı geçtiğinde güncel dokümantasyonuna bak.

## 1. Yaratıcı brief şablonu

```text
Proje:
Amaç (görselin başarması gereken şey):
Hedef kitle:
Ana mesaj (tek cümle):
Yerleşim ve formatlar (ör. Instagram akışı 4:5, web hero 16:9, baskı A4 300 dpi):
Görsel sayısı:
Marka kısıtları (renkler, yazı tipleri, ton, mevcut stil):
Mutlaka olmalı:
Kesinlikle olmamalı:
Müşterinin beğendiği referanslar (tarif edilir, kopyalanmaz):
Teslim tarihi ve onay adımları:
```

Kullanıcı yalnızca tek satırlık bir istek verdiyse brief'i varsayımlarla doldur, göster ve devam et.

## 2. Sanat yönetimi bloğu

Prompt'tan önce bunu sözle yaz. İki ya da üç yön sun, birini öner.

| Öge | Yanıtladığı soru |
|---|---|
| Konu | Ne gösteriliyor, ne yapıyor |
| Kompozisyon | Kadraj, açı, odak noktası, metin için boşluk |
| Stil ve teknik | Fotoğraf, 3B render, düz vektör, suluboya, kolaj; dönem ve teknik |
| Renk | Palet, baskın ve vurgu renkleri, kontrast düzeyi |
| Işık | Kaynak, yön, nitelik (yumuşak, sert), günün saati |
| Atmosfer | İki üç kelimeyle his |
| Tipografi ihtiyacı | Metin nereye gelecek; o alanı sade tut |

Stilleri nitelikleriyle tarif et. Yaşayan bir sanatçının adını değil, "görünür fırça dokulu, düz perspektifli, mat guaj illüstrasyon" gibi bir tarif yaz.

## 3. Prompt sistemi

Her prompt'u sabit bir temel ve bir değişken kısma ayır. (Prompt'lar araçlar için İngilizce yazılır.)

```text
[VARIABLE] Subject and action: a courier handing a parcel to a customer at a doorway
[VARIABLE] Scene: narrow city street, morning
[BASE] Style: flat vector illustration, geometric shapes, subtle grain texture
[BASE] Color: deep navy, warm coral accent, off-white background
[BASE] Lighting and mood: soft even light, friendly, calm
[BASE] Composition: subject on the right third, empty space on the left for a headline
[BASE] Exclusions: no text, no logos, no watermarks
[PARAMS] Aspect ratio, model version, style strength (use the tool's current syntax)
```

İlkeler:

- Konuyu başa koy; çoğu model baştaki terimlere daha çok ağırlık verir.
- "Stunning" veya "masterpiece" gibi soyut övgü sözcükleri yerine somut adlar ve görsel terimler kullan.
- Tipografinin geleceği yerde boş alan iste.
- Video için şunları ekle: çekim türü, kamera hareketi, konunun hareketi, süre ve çekimler arasında sabit kalması gerekenler.
- Arayüz taslaklarında üretilmiş görseller yalnızca atmosfer referansıdır. Gerçek arayüzü bir tasarım aracında veya kodla, gerçek bileşenlerle kur.

## 4. Seçim ölçütleri

Adayları zevke göre değil, brief'e göre puanla.

| Ölçüt | Soru |
|---|---|
| Mesaj | Ana mesajı açıklama gerektirmeden söylüyor mu? |
| Kitleye uygunluk | Hedef kitle bunun kendisi için yapıldığını anlar mı? |
| Markaya uygunluk | Palet, ton ve stil marka kısıtlarına uyuyor mu? |
| Kompozisyon | Net odak noktası, metin için yer var mı; en küçük yerleşim boyutunda çalışıyor mu? |
| Teknik kalite | Tam boyutta kusursuz mu? |
| Özgünlük | Jenerik "yapay zekâ görünümünden" (aşırı pürüzsüz ten, simetrik yüzler, mor-turkuaz parıltı, kalabalık detay) kaçınıyor mu? |
| Risk | Benzer logolardan, gerçek yüzlerden ve hassas klişelerden arınmış mı? |

Kazananı ve ikincinin neden kaybettiğini tek cümleyle belirt.

## 5. İyileştirme

- Her turda tek değişkeni değiştir ve neyin değiştiğini not et.
- Yerel kusurları yeniden üretmek yerine düzenleme araçlarıyla (inpainting, silme, genişletme) düzelt.
- Kelimeler yetmediğinde referans görsel kullan.
- Görsel brief'i karşıladığında dur. Fazladan turlar genellikle bir kusuru başka bir kusurla değiştirir.

## 6. Seride tutarlılık

- Temel bloğu tüm görsellerde aynı tut.
- Varsa aracın stil ve karakter referans özelliklerini kullan; adları ve sınırları için güncel dokümantasyona bak.
- Tek bir kompozisyonun küçük varyasyonları gerektiğinde, araç destekliyorsa seed'i sabitle.
- Seri için küçük bir stil sayfası oluştur: palet değerleri, çizgi kalınlığı, doku, ışık yönü, karakter tarifi.
- Seriyi tek tek değil, yan yana incele.

## 7. Kalite kontrol listesi

- [ ] Eller, parmaklar, dişler, gözler, kulaklar
- [ ] Metin, sayılar, tabelalar (hata bekle; gerçek yazıyla değiştir)
- [ ] Nesne mantığı: yansımalar, gölgeler, perspektif, birbirine karışan nesneler
- [ ] Kenarlar ve arka planlar: haleler, tekrar eden desenler, erimiş detaylar
- [ ] Marka güvenliği: mevcut bir logoya, ürüne veya karaktere benzeyen bir şey yok
- [ ] İnsanlar: gerçek bir kişiye benzerlik yok; saygılı, klişesiz temsil
- [ ] Kullanılacağı en küçük boyutta okunabilirlik
- [ ] Üzerine binen metnin kontrastı (en az 4,5:1)
- [ ] Web kullanımı için alt metin yazıldı

## 8. Bitirme ve dışa aktarım

- Tipografiyi, logoyu ve yerleşimi bir tasarım aracında ekle; üretilmiş metne veya işarete asla güvenme.
- Logolar ve ikonlar vektör olarak bitmelidir. Üretimi keşif için kullan, sonra yeniden çiz.
- Yalnızca seçimden sonra büyüt ve sonucu %100 ölçekte incele.
- Yerleşime göre dışa aktar: doğru en-boy oranı ve piksel boyutu, ekran için sRGB, yalnızca matbaa istediğinde CMYK ve 300 dpi, yükleme süresinin önemli olduğu yerde sıkıştırılmış web formatları.
- Dosyaları tutarlı adlandır (proje_gorsel_boyut_surum) ve seri ileride genişletilebilsin diye nihai prompt paketini dosyalarla birlikte sakla.

## 9. Hak ve beyan kontrol listesi

- [ ] Stil hedefi olarak yaşayan bir sanatçının adı geçmiyor
- [ ] Rızası olmadan gerçek bir kişinin benzerliği yok
- [ ] Üçüncü taraf logosu, karakteri veya ticari görünümü yok
- [ ] Aracın güncel ticari kullanım koşulları kullanıcının planı için kontrol edildi
- [ ] Yapay zekâ çıktısının telif korumasının belirsiz olduğu durumlarda müşteri bilgilendirildi (logo ve temel marka varlıkları için önemli)
- [ ] Platform ve ülke için beyan veya etiketleme gereklilikleri kontrol edildi; özellikle gerçekçi medya ve reklam için

Bu liste genel bilgidir, hukuki tavsiye değildir.

## 10. Teslim için prompt paketi formatı

```text
PROJECT: <ad>
DIRECTION: <seçilen sanat yönetiminin tek satırlık özeti>
TOOL AND VERSION: <şu tarihte doğrulandığı hâliyle>

BASE BLOCK:
<sabit stil, renk, ışık, kompozisyon, hariç tutulanlar>

ASSET 1: <ad, yerleşim, en-boy oranı>
<değişken blok>

ASSET 2: ...

PARAMETERS: <aracın güncel sözdizimi>
REFERENCES: <stil veya karakter referans dosyaları>
NOTES: <ne işe yaradı, nelerden kaçınılmalı, kullanıldıysa seed'ler>
```
