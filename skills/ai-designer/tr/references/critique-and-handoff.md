# Eleştiri ve Teslim

Mod C için ve Mod A ile B'nin kapanış adımı için referans.

## 1. Eleştiriden önce

Baştan üç şeyi belirt:

1. **Neyi incelediğin** (ekranlar, akış tarifi, konuşma dökümü, görsel) ve neyi görmediğin.
2. **Hangi hedefe göre değerlendirdiğin.** Kullanıcı hedef vermediyse çıkarım yap ve bunu söyle.
3. **İncelemenin düzeyi**: kavram (doğru şey mi yapılıyor?), yapı (akış ve hiyerarşi) veya yüzey (görsel detay ve metin). Yapısal sorunu olan bir kavramda piksel cilalama.

## 2. Önem ölçeği

| Önem | Anlamı |
|---|---|
| **Engelleyici** | Kullanıcı görevi tamamlayamıyor, yanıltılıyor veya zarara açık kalıyor. Yayından önce düzelt. |
| **Büyük** | Birçok kullanıcı zorlanacak veya güvenini kaybedecek. Yakında düzelt. |
| **Küçük** | Sürtünme yaratıyor ama kullanıcı ilerleyebiliyor. |
| **Cila** | Kaliteyi artırır; görev başarısını etkilemez. |

## 3. Bulgu formatı

```text
[Önem] Kısa başlık
Ne: gözlemlenebilir sorun ve yeri
Neden önemli: kullanıcıya veya işe etkisi
Düzeltme: somut bir değişiklik; gerekiyorsa örnek metin veya yerleşimle
```

## 4. Yapay zekâ özellikleri için ölçütler

Her birini iyi, zayıf veya eksik olarak değerlendir ve kanıt göster.

| Alan | Kontrol |
|---|---|
| Uygunluk | Burada yapay zekâ doğru araç mı; etkileşim modeli işi gören en hafif model mi? |
| Beklenti | Kullanıcı denemeden önce sistemin ne yapıp ne yapamadığını biliyor mu? |
| Girdi | Ne sorulacağı ve nasıl sorulacağı açık mı? Başlangıç önerileri veya örnekler var mı? |
| İlerleme | 1 saniye içinde geri bildirim ve durdurma yolu var mı? |
| Çıktı | Sonuç göz gezdirilebilir, yapay zekâ olarak etiketli ve kolayca kullanılabilir, kopyalanabilir veya düzenlenebilir mi? |
| Güven | Olguların önemli olduğu yerde kaynak ve belirsizlik gösteriliyor mu? |
| Kontrol | Kullanıcı düzenleyebiliyor, geri alabiliyor ve onaylayabiliyor mu? Otonomi riske uygun mu? |
| Hata | Yanlış, yavaş, reddedilmiş ve erişilemez durumları, ileriye dönük bir yolla birlikte tasarlanmış mı? |
| Geri bildirim | Kullanıcı kötü çıktıyı az emekle bildirebiliyor mu? |
| Erişilebilirlik | Klavye, ekran okuyucu duyuruları, kontrast, hedef boyutu, hareket |
| Gizlilik | Kullanıcıya hangi verinin kullanıldığı ve saklandığı söyleniyor mu? |
| Ses | Ton tutarlı mı; hak edilmemiş insansı iddialardan arınmış mı? |

## 5. Görseller için ölçütler (yapay zekâyla üretilenler dahil)

| Alan | Kontrol |
|---|---|
| Mesaj | Ana fikir yaklaşık üç saniyede anlaşılıyor mu? |
| Hiyerarşi | Tek bir odak noktası var mı; göz amaçlanan sırayla ilerliyor mu? |
| Kompozisyon | Denge, hizalama, boşluk ve metin için yer |
| Renk | Palet disiplini, kontrast, markaya uygunluk |
| Tipografi | Okunaklı, sınırlı sayıda aile, gerçek yazı (üretilmiş değil) |
| Tutarlılık | Serinin veya markanın geri kalanıyla uyuşuyor mu? |
| İşçilik | Kusurlar, kenar kalitesi, nihai boyutta çözünürlük |
| Özgünlük | Jenerik yapay zekâ estetiğinden ve benzerlerden kaçınıyor mu? |
| Risk | Benzerlik, marka, klişe ve beyan sorunları |
| Erişilebilirlik | Metin kontrastı, alt metin, yalnızca renkle taşınan anlam olmaması |

## 6. Eleştiri çıktısının yapısı

1. İki üç cümlelik özet: hedefini karşılıyor mu ve en büyük tek sorun ne.
2. İşe yarayanlar (bunları koru).
3. Önem sırasına göre bulgular.
4. Emeğe göre etkisi en yüksek üç düzeltme.
5. Gerçek kullanıcılarla neyin test edileceği ve bunun en ucuz yolu.

## 7. Teslim kontrol listeleri

**Mühendisliğe (yapay zekâ özelliği):**

- [ ] Akış ve durum tablosu gerçek metinlerle tamam
- [ ] Otonomi ve onay kuralları belirtildi
- [ ] Model için davranış spesifikasyonu: rol, kapsam, ton, retler, format
- [ ] Değerlendirme vakası olarak kullanılabilecek örnek diyaloglar
- [ ] Eşik değerleriyle yükleme, akış ve zaman aşımı davranışı
- [ ] Erişilebilirlik notları: odak sırası, canlı bölgeler, etiketler
- [ ] Metriklere eşlenmiş analitik olayları
- [ ] Sahibi belli açık sorular

**Üretim ekibine veya müşteriye (görsel varlıklar):**

- [ ] Gerekli boyut ve formatlarda nihai dosyalar
- [ ] Düzenlenebilir kaynak dosyalar
- [ ] İleride genişletme için prompt paketi ve stil sayfası
- [ ] Kalite kontrol sonucu
- [ ] Hak ve beyan notları
- [ ] Her web görseli için alt metin
