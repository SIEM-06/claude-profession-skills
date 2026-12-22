# Sınıflandırma ve bilgi çıkarma

Metin sınıflandırıcı, varlık tanıma ya da alan çıkarma kurarken oku.

## 1. Geçilmesi gereken temel çizgi

```python
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import StratifiedGroupKFold, cross_val_predict
from sklearn.pipeline import make_pipeline, make_union

features = make_union(
    TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True),
    TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=2, sublinear_tf=True),
)
clf = make_pipeline(features, LogisticRegression(max_iter=2000, class_weight="balanced"))

cv = StratifiedGroupKFold(5, shuffle=True, random_state=0)
for model in (DummyClassifier(strategy="stratified", random_state=0), clf):
    pred = cross_val_predict(model, texts, labels, groups=groups, cv=cv)   # groups: see template_key
    print(classification_report(labels, pred, zero_division=0))
```

Karakter n-gram'ları yazım hatasında ve zengin biçimbilimde yardımcı olur. Buradaki küçük harfe çevirme genel Unicode kurallarını izler; Türkçe için `preprocessor` ver (`multilingual-and-turkish.md` dosyasına bak). Doğrusal modelin bir sınıftaki en büyük ağırlıkları, konu yerine imza ya da şablon öğrendiyse bunu hemen gösterir.

`class_weight="balanced"` nadir sınıflara ve makro F1'e yardım eder ama olasılıkları bozar. 6. bölümde onlara eşik koyacaksan `class_weight=None` ile karşılaştır ya da doğal sınıf paylı veride yeniden kalibre et.

## 2. Embedding ve doğrusal model

Dillerine uygun cümle embedding modeliyle kodla, sonra lojistik regresyon. Az etikette güçlüdür. Modelin yönergesine bak: çoğu, sorgu ve belge için önek ya da prompt ister; unutmak kaliteyi sessizce düşürür. Birkaçını **kendi** doğrulama verinde karşılaştır.

## 3. Kodlayıcıya ince ayar

```python
import numpy as np
from sklearn.metrics import f1_score
from transformers import (AutoModelForSequenceClassification, AutoTokenizer, DataCollatorWithPadding,
                          EarlyStoppingCallback, Trainer, TrainingArguments)

tok = AutoTokenizer.from_pretrained(MODEL_ID)
model = AutoModelForSequenceClassification.from_pretrained(
    MODEL_ID, num_labels=len(names), id2label=dict(enumerate(names)),
    label2id={n: i for i, n in enumerate(names)})

encode = lambda b: tok(b["text"], truncation=True, max_length=256)
train_ds, valid_ds = (d.map(encode, batched=True) for d in (train_ds, valid_ds))   # columns: text, label

args = TrainingArguments(
    output_dir="out", num_train_epochs=5, learning_rate=2e-5, weight_decay=0.01,
    per_device_train_batch_size=16, warmup_steps=0.1, save_total_limit=2,   # below 1: share of all steps
    eval_strategy="epoch", save_strategy="epoch", load_best_model_at_end=True,
    metric_for_best_model="macro_f1", greater_is_better=True, report_to="none", seed=0)

trainer = Trainer(
    model=model, args=args, train_dataset=train_ds, eval_dataset=valid_ds,
    processing_class=tok, data_collator=DataCollatorWithPadding(tok),
    compute_metrics=lambda p: {"macro_f1": f1_score(p.label_ids, np.argmax(p.predictions, -1), average="macro")},
    callbacks=[EarlyStoppingCallback(early_stopping_patience=2)])
trainer.train()
```

transformers 5 ile denendi; eski sürümlerde argüman adları farklıdır (orada `warmup_ratio=0.1`). `label`, 0'dan başlayan sınıf numaralarını tutar. `max_length` seçmeden önce token uzunluğu dağılımına bak. Uzun metinde: başını ve sonunu al, böl ve birleştir ya da uzun bağlamlı kodlayıcı kullan. Birbirine yakın iki modelden birini seçmeden önce üç seed ile tekrarla.

**Metin başına birkaç etiket:** etiket başına sigmoid (`problem_type="multi_label_classification"`, float hedefler) ve doğrulama verisinde belirlenen etiket başına eşik. `compute_metrics` içindeki `argmax` yerine 0,5 olasılığa karşılık gelen `(p.predictions > 0).astype(int)` yaz; `argmax` burada hata verir.

## 4. Varlık tanıma

- Sınırları yaz: unvanla mı ("Dr. Ayşe Kaya")? Ekle mi ("İstanbul'da")? İç içe mi?
- BIO biçiminde etiket. Alt kelime tokenlaştırmasından sonra yalnızca kelimenin ilk parçası etiketi alır; gerisi ve özel token'lar -100 olur, kayıp onları yok sayar. Eki dışarıda bırakmak için önce kesme işaretinden böl (`İstanbul` + `'da`), yoksa etiket bütün kelimeyi kapsar. Tahminleri kaynaktaki karakter konumlarına geri çevir.
- BIO **iç içe** varlıkları ifade edemez (üniversite adının içindeki şehir). Yalnızca dıştakini etiketle ya da aralık tabanlı model kullan.
- Token'ı değil sınırı ve türü birebir tutan **bütün varlığı** ölç (örneğin `mode="strict", scheme=IOB2` ile `seqeval`; varsayılanı gevşektir). Token'ların çoğu "O" olduğu için token doğruluğu hep yüksektir. Kısmi eşleşmeyi ayrı yaz; çoğu zaman yalnızca bir sınır kuralı ister.
- Belgeye göre böl. Eğitimde ve testte aynı adların bulunması zayıf genellemeyi gizler: eğitimde hiç görülmemiş varlıkların skorunu da yaz.

## 5. Metinden alan çıkarmak

Güven sırası: sağlama hesabı olan düzenli ifade, sonra model, sonra şemalı LLM.

```python
import re

IBAN_LENGTH = {"TR": 26, "DE": 22, "GB": 22, "NL": 18, "FR": 27, "ES": 24, "IT": 27}   # extend for your countries

def valid_iban(s: str) -> bool:
    s = re.sub(r"\s", "", s).upper()
    if not re.fullmatch(r"[A-Z]{2}\d{2}[A-Z0-9]+", s, flags=re.ASCII) or len(s) != IBAN_LENGTH.get(s[:2]):
        return False                    # without the length check, 1 in 97 truncated numbers would pass
    return int("".join(str(int(c, 36)) for c in s[4:] + s[:4])) % 97 == 1

def locate(quote: str, source: str) -> list[tuple[int, int]]:
    """All places where the quoted evidence stands, ignoring spacing, never inside a longer word or number."""
    parts = quote.split()
    if not parts:
        return []
    body = r"\s+".join(map(re.escape, parts))
    left = r"(?<!\w)(?<!\d[.,])" if parts[0][0].isalnum() else ""
    right = r"(?!\w)(?![.,]\d)" if parts[-1][-1].isalnum() else ""
    return [m.span() for m in re.finditer(left + body + right, source)]
```

LLM ile: değeri **ve** birebir alıntıyı iste, alıntısı kaynakta olmayan değeri reddet, birkaç yerde geçen alıntıyı incelemeye gönder (ya da daha uzun alıntı iste), null'a izin ver, tarih ve tutarı kodda normalleştir. "1.250,00" ile "1,250.00" yerel ayara bağlıdır; "03/04" belirsizdir. Belgenin ülkesinden çöz ya da sor, asla tahmin etme.

**Alan bazında metrik:** doğru, yanlış, kaçırılmış, uydurulmuş. Para ve kimliklerde "yanlış", "kaçırılmış"tan çok daha kötüdür.

## 6. Güven ve inceleme

**Güven dürüst mü?** İnce ayarlı kodlayıcılar genelde aşırı emindir: önce, erken durdurmanın ve model seçiminin kullanmadığı bir veri parçasında temperature scaling uygula. LLM'in kendi hakkında yazdığı yüzde olasılık değildir. Sunuluyorsa token olasılıklarını, yoksa tekrarlanan çalıştırmalar arasındaki uyuşmayı kullan.

1. Aynı parçayı güvene göre sırala, doğruluğu otomatik işlenen paya karşı çiz.
2. İşin gerektirdiği doğruluk için eşiği seç; bedeller farklıysa ve sınıfta yeterli vaka varsa sınıf bazında. Sonra doğruluğu ve otomatik payı dokunulmamış test setinde bir kez doğrula.
3. Gerisini öneri ve kanıtla insana gönder. Kararları yeni eğitim verisi olur; hangilerinin önceden doldurulduğunu not et. Otomatik işlenenlerden küçük bir rastgele örneği de insana baktır: yoksa emin hatalar görünmez kalır ve yeni veri yalnızca sınırdaki vakalardan oluşur.
4. Modeller hiç görmedikleri dünyadan gelen metinde çok emin olabilir. "Diğer" oranını ve eğitim verisine uzaklığı izle.

## 7. Davranış testleri

Beklenen sonucu bilinen, her değişiklikte çalıştırılan küçük setler: olumsuzluk ("memnun değilim"), yazım hataları, değişen adlar (sonucu değiştirmemeli), eklenen nezaket sözleri, büyük harf, boş metin, yalnızca emoji, başka dil, aşırı uzun metin, tek mesajda iki konu.
