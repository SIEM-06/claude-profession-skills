# Araçlar, iş akışları ve ajanlar

Model işlem yapacaksa, birkaç adım atacaksa ya da başka sistemlere bağlanacaksa oku.

## 1. En küçük yapıyı seç

| Kalıp | Ne zaman | Örnek |
|---|---|---|
| Tek çağrı | Tek net dönüşüm | Destek kaydını özetle |
| Kontrollü zincir | Sabit adımlar | Çıkar, kodla doğrula, taslak yaz |
| Yönlendirici | Belirgin girdi türleri | İade, teknik, satış |
| Paralel | Bağımsız parçalar ya da birkaç oy | Sözleşmeyi 12 kurala göre kontrol et |
| Üret ve eleştir | Net ölçüt var ve düzeltme gerçekten işe yarıyor | Çeviri, testli kod |
| Yönetici ve işçiler | Alt görevler iş görülmeden bilinmiyor ve ayrılabiliyor | Çok kaynaklı araştırma |
| Ajan döngüsü | Yol bilinmiyor, sonuç doğrulanabilir, hata geri alınabilir | Bozuk testi düzelt |

Ajan sınavı: ortam ona doğru yapıp yapmadığını söyleyebiliyor mu (test, sorgu sonucu, sağlama)? Bu geri bildirim yoksa adımlar hatayı çoğaltır: adım başına %95 güvenilirlik on adımda %60 olur.

Çok ajanlı tasarım birkaç kat token harcar ve her devirde bilgi kaybeder. Önce iyi araçlara sahip tek ajanı dene.

## 2. Araç, okuyan biri için arayüzdür

- Aracı yeni bir çalışma arkadaşına anlatır gibi adlandır ve tarif et: ne yapar, ne zaman kullanılır, ne zaman **kullanılmaz**, birimler, biçimler, bir örnek.
- Az sayıda, amacı ayrı araç. İki araçtan hangisinin uyduğunu insan söyleyemiyorsa model de söyleyemez.
- Her API ucunu sarmak yerine aracı göreve göre şekillendir (`schedule_meeting`).
- Hatayı zorlaştır: serbest metin yerine seçenek listesi, kesin tarih, önceki çağrıdan gelen kimlik.
- Hata mesajı yol göstersin: "`date` YYYY-MM-DD olmalı; 3/4/26 gönderdin", "400 Bad Request"ten iyidir.
- Küçük, anlamlı sonuç döndür, devamını almanın yolunu ver. Sonuç kesildiyse söyle.
- Yazma yapan araç idempotency key kabul etsin: model ya da ağ yeniden deneyecek.
- Araçları da değerlendir: 20 görev çalıştır, kayıtları oku, tarifleri düzelt.

## 3. Döngü

```python
import json, time
from typing import Any, Callable

class ToolError(Exception):
    """Raise this in a tool when its text is safe and useful for the model to read."""

def run_agent(call_model: Callable[[list[dict]], dict], tools: dict[str, Callable[..., Any]],
              task: str, *, needs_approval: set[str], approve: Callable[[str, dict], bool],
              polling: frozenset[str] = frozenset(),       # status checks that may repeat
              max_steps: int = 15, max_seconds: float = 300, max_result_chars: int = 8000) -> dict:
    """Provider-neutral loop. `call_model` returns {"text": str, "stop": "end" | "tools" | any other reason,
    "tool_calls": [{"id", "name", "args"}]}. Give every model and tool call its own timeout as well."""
    messages = [{"role": "user", "content": task}]
    start, waited = time.monotonic(), 0.0             # time spent waiting for people does not count
    seen: dict[str, int] = {}
    declined: set[str] = set()
    for step in range(max_steps):
        if time.monotonic() - start - waited > max_seconds:
            return {"status": "timeout", "messages": messages}
        reply = call_model(messages)
        if reply["stop"] != "tools" or not reply["tool_calls"]:
            # only "end" is success: cut off, refused, or filtered is not, and its half-written calls are dropped
            messages.append({"role": "assistant", "content": reply["text"]})
            status = {"end": "done", "tools": "invalid_tool_call"}.get(reply["stop"], reply["stop"])
            return {"status": status, "answer": reply["text"], "steps": step + 1, "messages": messages}
        messages.append({"role": "assistant", "content": reply["text"], "tool_calls": reply["tool_calls"]})
        for call in reply["tool_calls"]:
            name, args = call["name"], call["args"]
            key = name + json.dumps(args, sort_keys=True, default=str)
            if name not in polling:
                seen[key] = seen.get(key, 0) + 1
            repeated, late = seen.get(key, 0) > 3, time.monotonic() - start - waited > max_seconds
            runs = name in tools and isinstance(args, dict) and not (repeated or late or key in declined)
            if runs and name in needs_approval:            # never ask about a call that will not run
                t = time.monotonic()
                if not approve(name, args):
                    declined.add(key)
                waited += time.monotonic() - t
            if name not in tools:
                result = f"Error: no tool named {name}. Available: {sorted(tools)}"
            elif not isinstance(args, dict):
                result = "Error: arguments must be a JSON object."
            elif key in declined:
                result = "The user declined this action. Do not retry it."
            elif late:
                result = "Error: not run, the time limit was reached."
            elif repeated:
                result = "Error: this exact call was already made 3 times. Try something different or stop and explain."
            else:
                try:
                    result = json.dumps(tools[name](**args), default=str, ensure_ascii=False)
                except ToolError as e:                       # the model gets a chance to recover
                    result = f"Error: {e}"
                except Exception as e:                       # log the details yourself: they may hold keys or URLs
                    result = f"Error: the tool failed ({type(e).__name__}). Check the arguments."
            if len(result) > max_result_chars:
                result = result[:max_result_chars] + " ...[truncated]"
            messages.append({"role": "tool", "tool_call_id": call["id"], "content": result})
        if len(declined) >= 3:                               # stop before people click "yes" out of fatigue
            return {"status": "declined", "messages": messages}
    return {"status": "step_limit", "messages": messages}
```

Mesaj biçimini üreticinin güncel API'sine uyarla. Hangi çatı olursa olsun kalması gerekenler: adım ve süre sınırı, tekrar koruması, reddin gerçekten bitirdiği kodda onay, bilgi olarak dönen hatalar ve saklanan tam kayıt. Kullanım verisinden para sınırı ekle. Modele yalnızca onun için yazdığın hata metinleri dönsün: HTTP ve veritabanı istemcilerinin ham hataları anahtar taşıyabilir.

## 4. Sonuca göre izin

| Etki | Örnek | Kontrol |
|---|---|---|
| Herkese açık okuma | Web araması | İzin ver, içeriği düşmanca say |
| Özel okuma | CRM, e-posta | **Kullanıcının kendi** hakları, en dar kapsam |
| Geri alınabilir yazma | Taslak, etiket | İzin ver, kaydet, geri alma sun |
| Geri alınamaz ya da dışa dönük | Gönder, öde, sil, yayımla, yayına al | Bir insan tam içeriği onaylar |
| Kod çalıştırma | Kabuk, yorumlayıcı | Kimlik bilgisi olmayan sandbox, kısıtlı ağ |

Onay ekranı gerçekte ne olacağını modelin anlatımından değil argümanlardan alıp gösterir. Önemsiz şeyler için onay isteme; insanlar okumayı bırakır.

**Tehlikeli birleşim:** özel veriye erişim, güvenilmeyen içerik ve dışarı veri gönderme yolu. Üçü bir aradaysa tek zehirli belge veri çalabilir. Üçünden birini kaldır.

## 5. MCP ve bağlantılar

Model Context Protocol, araçları ve veriyi birçok istemciye sunmak için ortak bir standarttır. Birkaç yapay zeka uygulaması aynı sisteme ihtiyaç duyuyorsa sunucu yaz; tek uygulama içinde düz fonksiyon aracı kullan. Üçüncü taraf sunucuyu kurduğun kod gibi gör: incele, sürümü sabitle, kapsamı daralt ve araç tariflerinin de enjekte edilmiş talimat taşıyabileceğini unutma. Kullanıcının token'ını başka servislere aktarma. Taşıma ve yetkilendirme hâlâ gelişiyor; güncel spesifikasyona bak.

## 6. Uzun görevler

- Durumu bağlamın dışında tut: plan dosyası, kontrol listesi, commit'ler. Yeniden başlayınca baştan değil kaldığı yerden devam eder.
- Bağlam dolunca hedefi, kararları, kısıtları ve açık konuları koruyarak sıkıştır.
- Alt ajana eksiksiz görev tarifi ver: amaç, kapsam, neyin dışarıda olduğu, sonucun biçimi.
- Sonu, modele bitip bitmediğini sorarak değil bir şey çalıştırıp doğrulayarak getir.

## 7. Ajanı değerlendirmek

Kesin yolu değil **sonucu** puanla (veritabanındaki satır doğru mu, testler geçiyor mu). Diyaloglarda kullanıcıyı senaryolaştır ya da canlandır, konuşmanın sonundaki durumu puanla. Her görevi birkaç kez çalıştır, başarı **oranını** yaz. Başarı başına adım, maliyet ve süreyi izle. Başarısız kayıtları oku ve ilk yanlış adımı işaretle.
