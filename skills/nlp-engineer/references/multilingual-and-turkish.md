# Several languages, and Turkish in depth

Read this before working with text that is not (only) English.

## 1. Any language

- **Detect the language per message,** with a minimum length; under about 20 characters detection is a guess. Expect mixed messages.
- **Unicode:** normalise to NFC for storage. The same visible character can be one or two code points, and then comparisons fail. NFKC also changes appearance (ligatures, full width), so use it for matching, not for display.
- **Broken encoding** ("Ã¼" for "ü") is repaired at the source, by reading with the right encoding.
- **Tokens per word** differ: a language that is split into many pieces costs more, reaches the length limit sooner, and is usually understood less well. Count tokens on 1,000 of your texts.
- **Multilingual or single-language model?** A good single-language encoder is often better for one language. Multilingual ones allow transfer: train on English labels, use elsewhere, with a loss that you must measure.
- **Translating everything to English first** is a fair baseline. It loses politeness, idioms, names, and positions for extraction.
- **Test sets are written in the language,** not translated. Translated text is cleaner than real text.
- Report every language by itself.

## 2. Turkish: what breaks ordinary tools

**The dotted and dotless i.** Turkish has İ/i and I/ı. Standard lowercasing in most programming languages follows general Unicode rules:

- `"IŞIK".lower()` gives `"işik"`, but Turkish needs `"ışık"`.
- `"İ".lower()` gives **two** code points (i and a combining dot), so lengths and positions shift and comparisons fail.

```python
import unicodedata

_LOWER, _UPPER = str.maketrans({"I": "ı", "İ": "i"}), str.maketrans({"ı": "I", "i": "İ"})

def tr_lower(s: str) -> str:
    return unicodedata.normalize("NFC", s).replace("i\u0307", "i").translate(_LOWER).lower()

def tr_upper(s: str) -> str:
    return unicodedata.normalize("NFC", s).replace("i\u0307", "i").translate(_UPPER).upper()

assert tr_lower("IŞIK İZMİR") == "ışık izmir" and tr_upper("ışık izmir") == "IŞIK İZMİR"
assert tr_lower("İZMİR".lower()) == "izmir"      # repairs text that was lowercased wrongly before it reached you
```

Apply it only to Turkish text: "WIFI" and "INFO" become "wıfı" and "ınfo". For mixed text and matching, one robust way is an extra folded field in which i, ı, İ, I become the same letter. **Do not** lowercase for a pretrained cased model. For an uncased Turkish model look up how its training text was lowercased, and do the same. In databases and search engines choose a Turkish collation or analyser explicitly, and test with ISPARTA/ısparta, ISPANAK/ıspanak, and İZMİR/izmir.

**The same trap in other languages and tools.** Java `toLowerCase()` and .NET `ToLower()` use the machine's locale. On a Turkish server `"TITLE"` becomes `"tıtle"`, which breaks keys, enum names, and file extensions. Use `Locale.ROOT` or the invariant culture for identifiers, and the Turkish locale only for Turkish text. In Elasticsearch and OpenSearch the `turkish` analyser handles lowercasing and the apostrophe; put `asciifolding` into a second field.

**Writing without Turkish letters.** People type "cok guzel urun, tesekkurler". Folding ç, ğ, ı, ö, ş, ü helps matching, but merges different words (`öldü` "died" and `oldu` "happened"; `kır` "countryside" and `kir` "dirt"; `açı` "angle" and `acı` "pain"). The circumflex also separates words: `kâr` "profit" and `kar` "snow", `hâlâ` "still" and `hala` "aunt". Keep the original, and add the folded form as a second field or feature. Put such texts into training and test data.

**Agglutination.** One word can carry a phrase:

```text
evlerimizdekilerden  =  ev + ler + imiz + de + ki + ler + den
                        "from the ones in our houses"
```

- Whole-word vocabularies explode. Subword tokenizers or character n-grams help; a stemmer or lemmatiser helps keyword search.
- Stemmers cut too much or too little. Compare search quality with and without.
- Vowel harmony gives every suffix two to eight forms (`-de/-da/-te/-ta`, `-ler/-lar`). A pattern that strips suffixes must list them all.
- Consonants change: `kitap` becomes `kitabı`, `ağaç` becomes `ağacı`, `renk` becomes `rengi`. Vowels drop: `burun` becomes `burnu`. Simple prefix matching misses these.

**Negation sits inside the word.** `geldi` "came", `gelmedi` "did not come"; also `değil`, `yok`, and `-sız/-siz/-suz/-süz` (`sorunsuz` "without problems" is positive although it contains `sorun` "problem"). Keyword sentiment fails here. A rule on the letters `-me/-ma` fails too: they also form nouns (`gelme` "coming", `dondurma` "ice cream", `açıklama` "statement"), and the separate question particle `mi/mı/mu/mü` (`geldi mi?`) is no negation. Inability is `gelemedi` "could not come", habitual negation `gelmez`. Use a model, and test these pairs explicitly.

**Suffix after an apostrophe** on names: `Ankara'da`, `Ayşe'nin`, `Migros'tan`. People often leave it out or use another character (`’`). Decide whether the suffix belongs to the entity (usually not), and strip it when normalising names. Common names are also ordinary words (`Deniz` "sea", `Umut` "hope", `Barış` "peace"), so dictionaries alone produce many false hits.

**Flexible word order,** dropped subjects, and politeness (`sen` or `siz`) matter for generation and dialogue: keep one form of address.

**Formats:** `1.250,50 TL` (point for thousands, comma for decimals), `21.12.2026`, phone `0(5xx) xxx xx xx` or `+90`. The percent sign stands in front (`%18`, `yüzde 18`). Ordinals use a full stop (`3. kat`, `15. madde`), which breaks sentence splitters. Currency is `TL`, `₺`, or `TRY`, before or after the number. The identity number has 11 digits, does not start with 0, and ends in two check digits: d10 = ((d1+d3+d5+d7+d9) × 7 − (d2+d4+d6+d8)) mod 10, d11 = (d1 + ... + d10) mod 10. **Do not keep identity numbers** without need.

```python
import re
from decimal import Decimal

def parse_tr_amount(s: str) -> Decimal | None:
    """The single amount in `s` in Turkish format. None if there is none or several, or if it is a percentage,
    a code, or unclear. "1.234" is read as 1234: ambiguous if your sources mix number formats."""
    found = list(re.finditer(r"\d(?:[\d.,]*\d)?", s))                       # whole number first, then check it
    if len(found) != 1 or re.search(r"(?i)\by[uü]zde(?!n)", s):           # "yüzde 18", but not "bu yüzden"
        return None
    number, before, after = found[0].group(), s[:found[0].start()], s[found[0].end():]
    if not re.fullmatch(r"([1-9]\d{0,2}(\.\d{3})+|\d+)(,\d{1,2})?", number):
        return None
    if before.rstrip().endswith("%") or after.lstrip().startswith("%"):
        return None
    if re.search(r"[\w.,]$|\w[-−]$|[-−]\s+$", before):                     # ".50", "X250", "A-1250", "Toplam - 250"
        return None
    if not re.match(r"\s*(TL|TRY|₺)?(?![\w])(?![-−/]\w)", after):
        return None
    brackets = before.endswith("("), after.startswith(")")
    if brackets == (True, False):                                         # "(250,00 TL)": a remark or a minus?
        return None
    value = Decimal(number.replace(".", "").replace(",", "."))
    return -value if before.endswith(("-", "−")) or all(brackets) else value

assert parse_tr_amount("Toplam 1.250,50 TL") == Decimal("1250.50")
assert parse_tr_amount("Bu yüzden 250 TL iade istiyorum") == Decimal("250")
assert parse_tr_amount("İade: -1.250,00 TL") == parse_tr_amount("(1.250,00)") == Decimal("-1250")
unclear = ["%18", "yüzde 18", "12.50 TL", ".50 TL", "Sipariş A-1250", "Toplam - 250,00 TL", "10-20 TL"]
assert all(parse_tr_amount(x) is None for x in unclear)                  # ask, do not guess
```

## 3. Turkish test set, minimum

Upper case with I and İ, text without Turkish letters, negation inside the word, "sorunsuz" type words, irony ("Harika, yine bozuldu"), English mixed in ("app crash oluyor"), slang and stretched letters ("çoook iyi"), suffix on names, long compound forms, several complaints in one message. Ten examples of each show more than one overall score.

## 4. Models and tools

There are Turkish encoders, multilingual encoders, and morphological analysers. Their quality and upkeep change, so search the hub for current ones, check licence and training data, and run your own comparison of a Turkish encoder, a multilingual encoder, and TF-IDF with character n-grams. The last one is a stronger rival in Turkish than many expect.
