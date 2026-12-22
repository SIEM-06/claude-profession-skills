# Modeller, ince ayar, sunum ve maliyet

Model seçerken, ince ayara karar verirken ya da yaparken, model barındırırken, maliyet ve gecikmeyi düşürürken oku.

## 1. Model seçmek

1. Kesin sınırlarla ele: veri kuralları ve bölge, diller, kipler, bağlam boyutu, bütçe, lisans.
2. Üç aday bırak: güçlü, orta boy ve küçük ya da açık ağırlıklı.
3. **Kendi** değerlendirmeni çalıştır. Genel sıralamalar aday seçmeye yarar, karar vermeye değil.
4. Çıtayı biraz payla geçen en ucuzunu al. Nedenini ve ne zaman yeniden bakılacağını yaz.

| | API modeli | Kendi barındırdığın açık ağırlıklar |
|---|---|---|
| En uygun | En yüksek yetenek, hızlı başlangıç, dalgalı yük | Katı veri kuralları, sürekli yüksek hacim, özel ağırlık, çevrimdışı |
| Ödediğin | Token başına | Dolu ya da boş GPU saati, artı nöbet tutanlar |
| Riskler | Fiyat ve sürüm değişimi, kesinti, koşullar | Güvenlik, güncelleme, kapasite, kalite farkı |

Açık ağırlıkların lisansını oku: bazıları ticari kullanımı, kullanıcı sayısını ya da başka model eğitmeyi kısıtlar. "Açık" bir lisans değildir.

**Başa baş hacim** (ayda milyon token) = sabit aylık maliyet (GPU, nöbet payı) ÷ **senin** girdi çıktı oranına göre harmanlanmış, önbellek ve toplu işlem indirimleri **düşülmüş** milyon token API fiyatı. GPU sayısını gecikme sınırında en yoğun saate göre, arıza ve yayınlar için bir yedekle birlikte belirle. Tepe çoğu zaman ortalamanın 3-10 katıdır; aylık ortalamaya göre hesap, kendi sunucunu olduğundan birkaç kat ucuz gösterir. Boşta duran GPU en pahalı token'dır.

## 2. İnce ayar yapmalı mı?

İyi nedenler: örneklerin tutamadığı tutarlı üslup ya da biçim; ayarlanmış küçük modelin büyüğün yerini aldığı dar görev; alana özgü etiketler; düşük gecikme.
Kötü nedenler: değişen bilgi eklemek (arama kullan), belirsiz prompt'u onarmak, "bize ait olsun".

Ön koşullar: değerlendirme seti, ölçülmüş prompt temel çizgisi ve birkaç yüzden birkaç bine **mükemmel** örnek. Nitelik niceliği geçer: denetlenmiş 500 örnek genelde toplanmış 10.000'den iyidir.

| Yöntem | Veri | Ne için |
|---|---|---|
| SFT (denetimli) | Girdi ve ideal çıktı | Biçim, üslup, dar görev |
| DPO ve benzerleri | Tercih edilen ve reddedilen yanıt | Ton, yararlılık, bir alışkanlığı azaltma |
| Puanlayıcıyla pekiştirme (GRPO gibi) | Sonucu kontrol edilebilir görevler | Akıl yürütme, kod; puanlayıcıda açık varsa model onu sömürür |
| Damıtma | Güçlü modelin çıktıları | Ucuz küçük model; sağlayıcının koşullarına bak |
| Ön eğitime devam | Büyük ham metin | Yeni dil ya da jargon; nadiren gerekir |

**Önce LoRA.** Eklenen küçük matrisleri eğitir, çok daha az bellek ister, küçük dosya verir. QLoRA donmuş tabanı da kuantize eder. Tam ince ayar yalnızca LoRA ölçülebilir biçimde yetersizse.

```python
from datasets import Dataset
from peft import LoraConfig
from trl import SFTConfig, SFTTrainer

rows = Dataset.from_list([{                     # your data; in this format only the completion is learned
    "prompt": [{"role": "user", "content": "..."}],
    "completion": [{"role": "assistant", "content": "..."}]}])

trainer = SFTTrainer(
    model=MODEL_ID,                         # a chat model whose licence allows this
    args=SFTConfig(
        output_dir="out", num_train_epochs=2, learning_rate=1e-4,
        per_device_train_batch_size=2, gradient_accumulation_steps=8,
        max_length=2048, eval_strategy="epoch", save_strategy="epoch", report_to="none",
    ),
    train_dataset=rows, eval_dataset=valid_rows,
    peft_config=LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05,
                           target_modules="all-linear", task_type="CAUSAL_LM"),
)
trainer.train()
```

TRL 1.20 ile küçücük bir modelde çalıştırıldı. Argüman adlarını kendi sürümünle karşılaştır; birkaç kez değişti. Bu sürüm bfloat16'yı varsayılan açar, bu yüzden CPU'da deneme `use_cpu=True` ister. Sonra olağan hatalar:

- Eğitim ile sunum arasında **yanlış chat template.** Özel token'larıyla tam bir eğitim örneği yazdır, sunucunun gönderdiğiyle karşılaştır.
- Yalnızca yanıt öğrenilecekken kaybın kullanıcının metninde de hesaplanması. Düz `messages` verisi varsayılan olarak bunu yapar. Yukarıdaki gibi prompt ve completion kullan ya da çok turlu konuşmalarda `assistant_only_loss=True` ver; bu, sohbet şablonunda `{% generation %}` işaretleri ister ve TRL bunları yalnızca tanıdığı model ailelerine ekler.
- Tur sonu token'ı öğrenilmemiş: model hiç durmaz.
- Eğitim verisinde test vakaları ya da onların başka ifadeleri.
- **Başka yerde gerileme.** Genel yeteneği ve güvenlik davranışını önce ve sonra test et; ince ayar ret davranışını zayıflatabilir.

## 3. Açık ağırlıkları sunmak

Elle yazılmış döngü değil çıkarım motoru kullan (vLLM, SGLang, TensorRT-LLM; yerelde llama.cpp ve benzeri). Getirdikleri: sürekli batch'leme, KV cache için sayfalı bellek, önek önbelleği, akış, OpenAI uyumlu uç.

**Bellek:** ağırlıklar + KV cache + ek yük.

```text
ağırlık  = parametre × parametre başına bayt      (8B, 4 bit ≈ 4 GB, 16 bit ≈ 16 GB)
KV cache = 2 × katman × kv_head × head_dim × bayt × aynı anda tutulan token
```

Örnek: 32 katman, 8 KV head, head boyutu 128, 16 bit: 2 × 32 × 8 × 128 × 2 = 131.072 bayt, token başına 128 KiB. Her biri 8.000 token'lı 20 kullanıcı: yaklaşık 21 GB, ağırlıklardan fazla. GPU'yu yalnızca model boyutu değil, bağlam uzunluğu ve eşzamanlılık belirler.

**Gerçekçi yükte ölç:** ilk token'a kadar geçen süre, çıktı token'ı başına süre, gecikme sınırında saniyedeki istek; birkaç eşzamanlılık düzeyinde ve gerçek prompt uzunluklarıyla.

**Seçenekler:** kuantize ağırlık (değerlendirmeyi özellikle kendi dillerinde yeniden çalıştır), önek önbelleği (ortak sistem prompt'unda büyük kazanç), spekülatif çözümleme (tek akışta hızlandırır, dolu sunucuda daha az yarar), sığmayan model için birden çok GPU.

## 4. Maliyet ve gecikmeyi düşürmek

1. **Özelliğe göre ölç:** görev başına çağrı, girdi ve çıktı token'ı, önbellek isabeti. Genelde bir özellik baskındır.
2. Girdiyi kısalt: daha az ve daha iyi bölüm, kırpılmış geçmiş ve araç sonucu.
3. Çıktıyı kısalt: daha azını iste; çıktı token'ı genelde girdinin birkaç katıdır.
4. **Düşünme düzeyi:** göreve göre belirle, değerlendirmeyi geçen en düşük düzeyi dene; düşünme token'ları genelde çıktı olarak ücretlenir.
5. **Prompt önbelleği:** sabit önek önde; içinde zaman damgası ya da kullanıcı adı yok. İsabet oranına kullanım verisinden bak.
6. **Yönlendir:** kolay vakaya küçük model, düşük güvende ya da kalan kontrolde büyüğe geç. Geçişin maliyetini kat.
7. Bekleyebilen iş için çoğu zaman ciddi indirimli batch arayüzü.
8. Birebir aynı sorularda yanıtın tamamını önbelleğe al; "benzer" olanlarda dikkatli ol, farklı haklara sahip kullanıcılar arasında asla paylaşma.
9. Akış kullan, bağımsız çağrıları paralel çalıştır. Algılanan hız önemlidir.
10. Hacim karşıladığında küçük modele ince ayar.

**Örnek.** Ayda 30.000 istek, 6.000 girdi ve 400 çıktı token'ı, milyonu 3 ve 15 (örnek fiyat, teklif değil): girdi 180M × 3 = 540, çıktı 12M × 15 = 180, toplam 720. Getirilen bağlamı yarıya indirip girdiyi 3.500 token yapmak: 315 + 180 = 495. Önbellek ya da küçük model bunun üstüne gelir.

## 5. Modeli güvenle değiştirmek

Yeni sürüm daha iyi olsa da farklı davranır. Bugünkü sonuçları dondur, yenisinde tam değerlendirmeyi çalıştır, vaka vaka karşılaştır, prompt'u uyarla (eski geçici çözümler artık zarar verebilir), küçük bir paya yayınla, dönüş yolunu açık tut. Model kimliklerini ayar dosyasına koy, sağlayıcının emeklilik tarihlerini not et.
