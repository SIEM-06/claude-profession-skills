# Veri ve etiketleme

Etiket tasarlarken, etiketlemeyi düzenlerken ya da metin veri setini bölerken oku.

## 1. Etiket şeması

- Etiketler **eylemi** izler. "Fatura sorusu" ile "fatura talebi" aynı kişiye gidiyorsa tek sınıftır.
- Her sınıfın adı, tek cümle tanımı, neyin girdiği, neyin girmediği ve biri sınırda olmak üzere üç örneği vardır.
- 5-15 sınıf yönetilebilir. Daha fazlası varsa iki düzey kullan.
- Tek etiket mi, birkaç mı? Metinlerin yaklaşık %10'undan fazlası iki sınıfa uyuyorsa birkaç etikete izin ver ya da öncelik kuralı yaz.
- "Diğer" koy. Kabaca %10-15'i geçerse oku: bir sınıf eksiktir.

**Kılavuz kaydı**

```text
Sınıf: IPTAL
Anlamı: müşteri sözleşmeyi şimdi ya da belirli bir tarihte bitirmek istiyor.
Evet: "Ay sonunda hesabımı kapatın lütfen."
Hayır: "İptal edersem ne olur?" -> SOZLESME_SORUSU (soruyor, talep etmiyor)
Sınırda: "Bu düzelmezse bırakacağım." -> SIKAYET (tehdit, talep yok)
Kural: şikayet ve açık iptal birlikteyse IPTAL seç.
```

## 2. Süreç

1. 50 tanesini kendin etiketle. Şemayı onar.
2. İki kişi aynı 100 metni bağımsız etiketler.
3. Uyuşmayı ölç, **her** anlaşmazlığı konuş, kılavuzu iyileştir.
4. Kararlı olana kadar tekrarla, sonra ana kısmı tek kişiyle etiketle; %10'u denetim için çift olsun.
5. Anlaşmazlığa üçüncü kişi karar verir. Test seti iki kez etiketlenir ve hakemden geçer.

**Uyuşma:** dengesiz sınıflarda yüzde uyuşma yanıltır. İki kişide Cohen kappa, daha çok kişide ya da boşlukta Krippendorff alfa kullan. Alışılmış yorum: kappa 0,6'nın ya da alfa 0,67'nin altındaysa tanım hazır değil, 0,8'in üstü iyi. Tek sınıf baskınsa ikisi de sert düşer: %98 negatifte 100'de iki anlaşmazlık 0,5'e yakın kappa verebilir. Bu yüzden her sınıftan yeterince içeren bir örnekte sınıf bazında ve karışıklık tablosuyla bak. Sıralı ölçekte ağırlıklı biçimi, metin başına birkaç etikette etiket başına ayrı sayı kullan. Varlıklarda etiketçiler arası F1 hesapla, çünkü kappa için iyi tanımlı "negatif" yoktur.

Düşük uyuşma bilgidir: bazı soruların tek yanıtı yoktur. O zaman soruyu değiştir ya da yanıtların dağılımını sakla.

## 3. Kaç etiket?

Sınıf başına 30-50 ile başla, eğit, öğrenme eğrisi çiz. Yükseldiği sürece daha çok veri yarar. Seni nadir sınıf sınırlar: onu anahtar kelimeyle, bilinen vakalara benzerlikle ya da eşiğe yakın model skorlarıyla **yalnızca eğitim için** ara. Test seti rastgele örnek olarak kalır ya da ağırlıkları bilinir, yoksa kesinliği gerçek hakkında hiçbir şey söylemez.

## 4. LLM ile etiketlemek

İlk taslak ve hacim için iyi, gerçeğin kendisi olarak risklidir.

- Aynı kılavuzu ver; sınıfı, alıntılanan kanıtı ve "emin değilim"i iste.
- Sistemlerinden bir şey çıkmadan önce: sağlayıcının saklama ve eğitim koşullarına bak, gerekmeyen kişisel veriyi maskele, metni veri olarak işaretle; çünkü bir mesaj talimat içerebilir.
- Toplam en az 100-200 insan etiketine karşı ölç ve her sınıfı ayrı yaz. Nadir ya da pahalı sınıflarda her biri yaklaşık 30 olana dek vaka ekle.
- Denetim kısmında insanlar öneriyi karar verdikten **sonra** görür; yoksa kolayına gelip onaylar.
- Test setini insanlar etiketler.
- Eğitilmiş model ile etiketin güçlü biçimde ayrıştığı yerleri bulan kontroller (confident learning türü) yanlış etiketleri iyi yakalar. Çapraz doğrulama tahminlerini kullan.

## 5. Metni bölmek

- Birebir tekrarlar için normalleştirip hash al; yakın tekrarlar için MinHash ya da embedding. Olağan şüpheliler bülten, otomatik yanıt ve formlardır.
- Birlikte tut: bir konuşma, bir yazar, bir belge, bir şablon.
- Model yeni konularla karşılaşacaksa zamana göre böl.
- Gruplama izin verdiği ölçüde bütün parçalarda aynı sınıf payı.

```python
import re, unicodedata, hashlib

def template_key(text: str) -> str:
    """Same key for texts that differ only in numbers, codes, links, addresses, case, or spacing. Not names."""
    t = unicodedata.normalize("NFKC", text).casefold()
    t = t.replace("i\u0307", "i").replace("ı", "i")      # Turkish: İPTAL = iptal, KAPI = kapı
    t = re.sub(r"https?://\S+|\S+@\S+", "0", t)
    t = re.sub(r"\b(?=[\w-]*\d)(?=[\w-]*[^\W\d_])[\w-]+", "0", t)      # ord-8a2f
    t = re.sub(r"\d+(?:[.,]\d+)*", "0", t)
    t = re.sub(r"\s+", " ", t).strip()
    return hashlib.sha1(t.encode()).hexdigest()
```

Adları da değişen şablonlar yakın kopya araması ister. Birkaç bağ varsa (aynı şablon, aynı yazar, aynı konuşma) onları **tek** grup numarasında topla: herhangi birini paylaşan satırları bağla ve bağlı bileşenleri al. Yalnızca şablona göre gruplamak konuşmaları böler.

## 6. Kişisel veri

Görevin ihtiyaç duymadığı ad, numara ve adresi türü belli yer tutucuyla (`[AD]`, `[TELEFON]`), eğitimde ve kullanımda aynı biçimde maskele. Otomatik maskeleme bazılarını kaçırır: duyarlılığı bir örnekte ölç, sonucu yine hassas say. Sentetik metin testlere ve nadir sınıflara yardım eder, ama sentetik metinde ölçülen skor gerçek metin hakkında az şey söyler. Böyle bir skor yazdığında bunu belirt.
