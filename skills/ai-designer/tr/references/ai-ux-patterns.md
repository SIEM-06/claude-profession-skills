# Yapay Zekâ Deneyimi Tasarımı: Kalıplar ve Şablonlar

Mod A için referans. Projenin ihtiyaç duyduğu kısımları kullan; dosyanın tamamını cevaba dökme.

## 1. Etkileşim modelini seçmek

| Model | Ne zaman kullanılır | Ne zaman kaçınılır |
|---|---|---|
| **Yapay zekâsız (düz kontrol)** | Görev belirlenimci ve bir buton, filtre ya da form işi görüyor | Kullanıcının gerçekten açık uçlu girdiye ihtiyacı var |
| **Satır içi öneri** (otomatik tamamlama, akıllı varsayılanlar) | Kullanıcı zaten bir alanda veya editörde çalışıyor; tek tuşla kabul ediyor ya da yok sayıyor | Önerinin güvenilmesi için açıklama gerekiyor |
| **Tek tıkla eylem** ("Özetle", "Kısalt") | Niyet yaygın ve öngörülebilir | Kullanıcının sonucu birçok yönde yönlendirmesi gerekiyor |
| **Yan panel copilot** | Kullanıcı bir nesne (belge, kayıt, tasarım) üzerinde çalışıyor ve bağlam içinde yardım istiyor | Bağlanacak bir nesne yok |
| **Sohbet** | Görev keşif amaçlı, çok turlu ve öngörülmesi zor | Kullanımın çoğunu aynı üç istek oluşturuyor (onları buton yap) |
| **Arka plan ajanı** | Görev uzun, çok adımlı ve kullanıcı süreci değil sonucu istiyor | Eylemler geri alınamaz ve önceden incelenemiyor |

Temel kural: kullanıcıyı kontrolde bırakırken ondan en az şeyi isteyen seçeneği seç. Gerektiğinde modelleri birleştir; örneğin iyileştirme için sohbet açan tek tıkla eylemler.

## 2. Durum tablosu şablonu

Her yapay zekâ yüzeyi için bir tablo doldur. Her satırda gerçek metin olmalı.

| Durum | Tetikleyici | Kullanıcı ne görür | Metin | Mevcut eylemler |
|---|---|---|---|---|
| Boşta / boş | İlk ziyaret, henüz soru yok | Yetenek satırı, 3-4 başlangıç prompt'u | "Siparişleriniz, iadeleriniz veya teslimat süreleri hakkında sorun." | Başlangıç seç, yaz |
| Giriş | Kullanıcı yazıyor | Giriş alanı, gönder butonu, ek kuralları | İşe göre kapsamı belli yer tutucu | Gönder, ekle, iptal |
| İşleniyor | İstek gönderildi | 1 saniye içinde ilerleme; akan metin veya adım listesi | "Sipariş geçmişiniz kontrol ediliyor…" | Durdur |
| Kısmi sonuç | Akış sürüyor veya ajan görevin ortasında | Gelen, bitmediği belli olan içerik | Adım etiketleri | Durdur, okumaya devam et |
| Sonuç | Tamamlandı | Cevap, kaynaklar, yapay zekâ etiketi | yok | Kopyala, düzenle, yeniden dene, geri bildirim, uygula |
| Düşük güven | Zayıf arama sonucu, belirsiz istek | Sade dilde çekinceli cevap veya netleştirici soru | "Eşleşen iki sipariş buldum. Hangisini kastediyorsunuz?" | Seç, yeniden ifade et |
| Hata (sistem) | Zaman aşımı, servis kapalı | Neyin başarısız olduğu, sade dille; girdi korunur | "Bu çok uzun sürdü, durdurdum. Mesajınız kayıtlı." | Yeniden dene, yapay zekâsız yol |
| Ret | Kapsam dışı veya güvensiz | Ne yapamadığı ve ne yapabildiği | "Tıbbi tavsiye veremem. Klinik bulmanıza yardımcı olabilirim." | Alternatif, insana devret |
| Yarıda kesildi | Kullanıcı durdurdu veya ayrıldı | Kısmi çıktı saklanır ve işaretlenir | "Durduruldu. Şu ana kadar hazırladığım kısım burada." | Devam et, sil |
| Sınıra ulaşıldı | Kota, bağlam uzunluğu | Sınır ve sonraki adım | "Bu konuşma uzadı. Cevapların doğru kalması için yenisini başlatın." | Yeni sohbet, özet |

## 3. Gecikme

- Yaklaşık 0,1 saniyeye kadar anlık hissedilir; gösterge gerekmez.
- Yaklaşık 1 saniyeye kadar kullanıcının akışı bozulmaz; hafif bir gösterge göster.
- Yaklaşık 10 saniyeden sonra dikkat dağılır; adlandırılmış ilerleme adımları göster, kullanıcının ayrılıp bildirim almasına izin ver ve her zaman Durdur seçeneği sun.
- Cevap uzunsa metni akıt. Çıktı yalnızca tamamlandığında işe yarıyorsa (yapılandırılmış form doldurma, bir sayı) akıtma; iskelet göster.
- Ekran okuyucular için başlangıcı ve bitişi "polite" canlı bölgede duyur. Her token'ı duyurma.

## 4. Otonomi merdiveni

Seviyeyi hatanın maliyetine göre eşle.

| Seviye | Davranış | Uygun olduğu yer | Gerekli kontroller |
|---|---|---|---|
| 1. Öner | Bir seçenek gösterir; eylemi kullanıcı yapar | Yüksek riskli veya yeni özellikler | Kapat |
| 2. Taslak | Sonucun tamamını hazırlar; yürürlüğe girmeden önce kullanıcı onaylar | Mesajlar, düzenlemeler, satın almalar | Düzenle, onayla, reddet |
| 3. Geri alınabilir şekilde yap | Hemen yapar; geri almak kolaydır | Düşük riskli, geri alınabilir eylemler | Görünür geri al, etkinlik kaydı |
| 4. Yap ve raporla | Arka planda çalışır, sonra raporlar | Güvenilirliği kanıtlanmış rutin görevler | Etkinlik kaydı, duraklat, kapsam ayarları |

Kurallar:
- Geri alınamayan, maliyetli veya dışarıya dönük eylemler (gönder, öde, sil, yayımla), kullanıcı açıkça izin vermedikçe 2. seviyede veya altında kalır.
- Ajanlarda yürütmeden önce planı, yürütme sırasında ilerlemeyi, sonrasında değişiklik farkıyla birlikte özeti göster.
- Sistem güven kazandıkça kullanıcının otonomiyi kademeli artırmasına izin ver. Asla sessizce artırma.

## 5. Güven kalibrasyonu

- **Kaynaklar:** olguların önemli olduğu yerde iddia düzeyinde kaynak göster; kaynak bağlantısı tam ilgili pasajı açsın.
- **Yapay zekâ etiketi:** üretilen içeriği işaretle ve içerik paylaşılan bir alana kopyalandığında işareti koru.
- **Belirsizlik:** bir nedene bağlı sözlerle ifade et ("2026 için politika belgesi bulamadım, bu yüzden 2025'e dayanıyor"). Kalibre edilmemişse sayısal güven değeri verme.
- **Doğrulama:** kontrolü tek tık uzağa koy (kaynağı gör, aslıyla karşılaştır, değişiklikleri göster).
- **Kaçınılacak aşırı güven sinyalleri:** zayıf kanıtla otoriter ton, içeriğin üretilmiş olduğunu gizlemek, muhakeme ima eden insan personaları.

## 6. Hata ve toparlanma kontrol listesi

Aşağıdakilerin her biri için spesifikasyon, kullanıcının ne gördüğünü ve sonra ne yapabileceğini belirtir:

- Cevap yanlış ve kullanıcı fark ediyor. (Düzenle, yönlendirerek yeniden dene, bildir.)
- Cevap yanlış ve kullanıcı fark etmiyor. (Kaynaklarla, inceleme adımlarıyla ve otonomi sınırlarıyla azalt.)
- Sistem isteği yanlış anladı. (Netleştirici soru, yorumlanan niyeti göster.)
- Sistem yavaş veya erişilemez. (Girdiyi koru, yapay zekâsız yedek yol.)
- Sistem reddediyor. (Kapsamı açıkla, alternatif sun.)
- Kullanıcı bir insan istiyor. (Bağlam taşınarak devret; kullanıcı kendini tekrar etmesin.)

## 7. Konuşma tasarımı

Diyalog yazmadan önce tanımla:

- **Rol:** asistanın ne işe yaradığı, tek cümleyle.
- **Ses:** üç sıfat ve her biri için "şu, şu değil" örneği (örneğin "doğrudan, ama kaba değil").
- **Sınırlar:** reddettiği konular ve nasıl reddettiği.
- **Tur kuralları:** her seferinde tek soru; eylemden önce onay; önce cevap; ilk yanıt kısa, ayrıntı teklifiyle.

Teslim edilecek örnek diyalog seti:

1. Mutlu yol.
2. Belirsiz istek (netleştirme).
3. Kapsam dışı istek (yönlendirmeli ret).
4. Görev ortasında hata (toparlanma).
5. Sinirli kullanıcı (yatıştırma ve insana devir).

## 8. Metrikler

| Soru | Metrik |
|---|---|
| Kullanıcılar işi bitirebiliyor mu? | Görev tamamlama oranı |
| Çıktı kullanılacak kadar iyi mi? | Kabul oranı, kabul sonrası düzenleme miktarı |
| Sistem onları anlıyor mu? | Yeniden deneme ve yeniden ifade etme oranı |
| Yeterince hızlı mı? | İlk token süresi, işe yarar sonuca ulaşma süresi |
| Yerinde güveniyorlar mı? | Kaynak açma oranı, geçersiz kılma oranı, bildirilen hatalar |
| Zarifçe hata veriyor mu? | Yedek yola ve insana devir oranı, hata sonrası terk |

Sayıları gerçek konuşma dökümlerinin nitel incelemesiyle eşleştir; metrikler tek başına bir şeyin neden başarısız olduğunu gizler.

## 9. Teslim için spesifikasyon taslağı

1. Problem ve hedef kullanıcı
2. Etkileşim modeli ve gerekçesi (reddedilen alternatiflerle)
3. Kullanıcı akışı (numaralı adımlar veya diyagram)
4. Durum tablosu
5. Otonomi seviyesi ve onay kuralları
6. Konuşma tasarımı ve örnek diyaloglar
7. Tüm durumlar için mikro metinler
8. Erişilebilirlik notları
9. Veri ve gizlilik notları (ne gönderiliyor, saklanıyor, gösteriliyor)
10. Metrikler ve test planı
11. Açık sorular ve riskler
