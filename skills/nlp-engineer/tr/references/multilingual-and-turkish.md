# Birkaç dil ve derinlemesine Türkçe

(Yalnızca) İngilizce olmayan metinle çalışmadan önce oku.

## 1. Her dilde

- **Dili mesaj bazında tespit et,** alt uzunluk sınırıyla; yaklaşık 20 karakterin altında tespit tahmindir. Karışık mesaj bekle.
- **Unicode:** saklarken NFC'ye normalleştir. Aynı görünen karakter bir ya da iki kod noktası olabilir ve karşılaştırma başarısız olur. NFKC görünümü de değiştirir (bitişik harfler, tam genişlik); gösterim için değil eşleştirme için kullan.
- **Bozuk kodlama** ("ü" yerine "Ã¼") kaynakta, doğru kodlamayla okuyarak onarılır.
- **Kelime başına token** değişir: çok parçaya bölünen dil daha pahalıdır, uzunluk sınırına erken ulaşır ve genelde daha az iyi anlaşılır. Kendi 1.000 metninde token say.
- **Çok dilli mi, tek dilli model mi?** İyi bir tek dilli kodlayıcı o dilde çoğu zaman daha iyidir. Çok dilli olan aktarım sağlar: İngilizce etiketle eğit, başka dilde kullan; ölçmen gereken bir kayıpla.
- **Her şeyi önce İngilizceye çevirmek** makul bir temel çizgidir. Nezaketi, deyimleri, adları ve çıkarım için konumları kaybeder.
- **Test seti o dilde yazılır,** çevrilmez. Çeviri metin gerçek metinden temizdir.
- Her dili kendi başına raporla.

## 2. Türkçe: sıradan araçları ne bozar

**Noktalı ve noktasız i.** Türkçede İ/i ve I/ı vardır. Çoğu programlama dilinde standart küçük harfe çevirme genel Unicode kurallarını izler:

- `"IŞIK".lower()` sonucu `"işik"` olur, oysa Türkçede `"ışık"` gerekir.
- `"İ".lower()` **iki** kod noktası verir (i ve birleşen nokta); uzunluklar ve konumlar kayar, karşılaştırma başarısız olur.

```python
import unicodedata

_LOWER, _UPPER = str.maketrans({"I": "ı", "İ": "i"}), str.maketrans({"ı": "I", "i": "İ"})

def tr_lower(s: str) -> str:
    return unicodedata.normalize("NFC", s).translate(_LOWER).lower()

def tr_upper(s: str) -> str:
    return unicodedata.normalize("NFC", s).translate(_UPPER).upper()

assert tr_lower("IŞIK İZMİR") == "ışık izmir" and tr_upper("ışık izmir") == "IŞIK İZMİR"
```

Yalnızca Türkçe metne uygula: "WIFI" ve "INFO", "wıfı" ve "ınfo" olur. Karışık metinde ve eşleştirmede sağlam bir yol, i, ı, İ ve I'nın aynı harfe dönüştüğü ek bir alandır. Önceden eğitilmiş, harf büyüklüğüne duyarlı (cased) modelde küçük harfe **çevirme.** Uncased Türkçe modelde eğitim metninin nasıl küçültüldüğüne bak ve aynısını yap. Veritabanında ve arama motorunda Türkçe collation ya da çözümleyiciyi açıkça seç, ISPARTA/ısparta, ISPANAK/ıspanak ve İZMİR/izmir ile dene.

**Aynı tuzak başka dillerde ve araçlarda.** Java `toLowerCase()` ve .NET `ToLower()` makinenin yerel ayarını kullanır. Türkçe sunucuda `"TITLE"`, `"tıtle"` olur; anahtarları, enum adlarını ve dosya uzantılarını bozar. Tanımlayıcılarda `Locale.ROOT` ya da invariant culture, Türkçe yerel ayarı yalnızca Türkçe metinde kullan. Elasticsearch ve OpenSearch'te `turkish` çözümleyicisi küçük harfi ve kesme işaretini halleder; `asciifolding`'i ikinci bir alana koy.

**Türkçe harfsiz yazım.** İnsanlar "cok guzel urun, tesekkurler" yazar. ç, ğ, ı, ö, ş ve ü'yü sadeleştirmek eşleştirmeye yardım eder ama farklı kelimeleri birleştirir (`öldü` ve `oldu`; `kır` ve `kir`; `açı` ve `acı`). Düzeltme işareti de kelime ayırır: `kâr` ve `kar`, `hâlâ` ve `hala`. Aslını sakla, sade halini ikinci alan ya da özellik olarak ekle. Böyle metinleri eğitim ve test verisine koy.

**Eklemeli yapı.** Tek kelime bir ifadeyi taşıyabilir:

```text
evlerimizdekilerden  =  ev + ler + imiz + de + ki + ler + den
```

- Bütün kelimelere dayanan sözlük patlar. Alt kelime tokenizer'ı ya da karakter n-gram'ı yardımcı olur; anahtar kelime aramasında kök ya da gövde bulucu işe yarar.
- Kök bulucular fazla ya da az keser. Arama kalitesini onunla ve onsuz karşılaştır.
- Ünlü uyumu her eke iki ile sekiz arası biçim verir (`-de/-da/-te/-ta`, `-ler/-lar`). Ek söken kalıp hepsini saymalıdır.
- Ünsüzler değişir: `kitap`, `kitabı`; `ağaç`, `ağacı`; `renk`, `rengi`. Ünlü düşer: `burun`, `burnu`. Basit önek eşleştirmesi bunları kaçırır.

**Olumsuzluk kelimenin içindedir.** `geldi`, `gelmedi`; ayrıca `değil`, `yok` ve `-sız/-siz/-suz/-süz` (`sorunsuz`, içinde `sorun` geçtiği halde olumludur). Anahtar kelimeye dayalı duygu analizi burada çöker. `-me/-ma` harflerine dayalı kural da çöker: isim de türetirler (`gelme`, `dondurma`, `açıklama`), ayrı yazılan soru eki `mi/mı/mu/mü` (`geldi mi?`) ise olumsuzluk değildir. Yetersizlik `gelemedi`, geniş zaman olumsuzu `gelmez` olur. Model kullan ve bu çiftleri açıkça test et.

Özel adlarda **kesme işaretinden sonra ek:** `Ankara'da`, `Ayşe'nin`, `Migros'tan`. İnsanlar çoğu zaman yazmaz ya da başka karakter (`’`) kullanır. Ekin varlığa dahil olup olmadığına karar ver (genelde değildir), adı normalleştirirken sök. Yaygın adlar aynı zamanda sıradan kelimelerdir (`Deniz`, `Umut`, `Barış`); bu yüzden sözlük tek başına çok yanlış bulgu üretir.

**Esnek kelime sırası,** düşen özne ve hitap (`sen` ya da `siz`) metin üretiminde ve diyalogda önemlidir: tek hitap biçiminde kal.

**Biçimler:** `1.250,50 TL` (binlik nokta, ondalık virgül), `21.12.2026`, telefon `0(5xx) xxx xx xx` ya da `+90`. Yüzde işareti önde durur (`%18`, `yüzde 18`). Sıra sayısı nokta alır (`3. kat`, `15. madde`) ve cümle bölücüleri bozar. Para birimi `TL`, `₺` ya da `TRY` olarak sayının önünde ya da ardında gelir. T.C. kimlik numarası 11 hanelidir, 0 ile başlamaz ve iki kontrol hanesiyle biter: d10 = ((d1+d3+d5+d7+d9) × 7 − (d2+d4+d6+d8)) mod 10, d11 = (d1 + ... + d10) mod 10. Gerekmedikçe **kimlik numarası saklama.**

```python
import re
from decimal import Decimal

def parse_tr_amount(s: str) -> Decimal | None:
    """The single amount in `s` in Turkish format, or None if there is none, several, a percentage, or
    another format. "1.234" is read as 1234: ambiguous if your sources mix number formats."""
    if re.search(r"(?i)y[uü]zde", s):
        return None
    found = re.findall(r"((?<![^\W_])[%(\-−])?\s*(\d(?:[\d.,]*\d)?)\s*(%?)", s)        # whole number first, then check it
    if len(found) != 1:
        return None
    before, number, after = found[0]
    if before == "%" or after or not re.fullmatch(r"([1-9]\d{0,2}(\.\d{3})+|\d+)(,\d{1,2})?", number):
        return None
    value = Decimal(number.replace(".", "").replace(",", "."))
    return -value if before else value                          # "-250,00" and "(250,00)" are negative

assert parse_tr_amount("Toplam 1.250,50 TL") == Decimal("1250.50")
assert parse_tr_amount("İade: -1.250,00 TL") == Decimal("-1250")
assert parse_tr_amount("Sipariş A-1250") == Decimal("1250")      # a hyphen after a letter is not a minus
assert parse_tr_amount("%18") is None and parse_tr_amount("yüzde 18") is None
assert parse_tr_amount("12.50 TL") is None      # not Turkish format: ask, do not guess
```

## 3. En az Türkçe test seti

I ve İ içeren büyük harf, Türkçe harfsiz metin, kelime içi olumsuzluk, "sorunsuz" türü kelimeler, ironi ("Harika, yine bozuldu"), karışan İngilizce ("app crash oluyor"), argo ve uzatılmış harf ("çoook iyi"), adlarda ek, uzun ekli biçimler, tek mesajda birkaç şikayet. Her birinden on örnek, tek bir genel skordan fazlasını gösterir.

## 4. Modeller ve araçlar

Türkçe kodlayıcılar, çok dilli kodlayıcılar ve biçimbilimsel çözümleyiciler vardır. Kaliteleri ve bakımları değişir; güncellerini model merkezinde ara, lisansı ve eğitim verisini kontrol et, kendi karşılaştırmanı yap: bir Türkçe kodlayıcı, bir çok dilli kodlayıcı ve karakter n-gram'lı TF-IDF. Sonuncusu Türkçede çoğu kişinin beklediğinden güçlü bir rakiptir.
