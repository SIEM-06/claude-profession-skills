# Erişilebilirlik ve girdi

Oyun erişilebilirliğinin çoğu, ilk ekrandan itibaren planlanırsa ucuz, sona eklenirse pahalıdır. Bu dosya varsayılan olarak inşa edilmeye değer kazanımları, her ekranın fare olmadan çalışması için girdinin nasıl bağlanacağını ve tam yönergelerin nerede bulunacağını listeler.

Uygulayıcıların yazdığı ücretsiz, ayrıntılı kaynaklar: Game Accessibility Guidelines (gameaccessibilityguidelines.com), Xbox Accessibility Guidelines (learn.microsoft.com) ve AbleGamers'ın "Includification" rehberi. Bu dosya yazılırken açılmadılar; tam bir denetim için bunları kullan.

## Varsayılan olarak inşa et

| Ayar ya da davranış | Neden | Notlar |
|---|---|---|
| Arayüz ölçeği (%80 ila 150) | küçük ekranlar, TV mesafesi, az gören oyuncular | 1080p referansından ölçekle; yerleşimleri uç değerlerde yeniden kontrol et |
| Varsayılan olarak açık altyazılar; boyut, arka plan ve konuşmacı adıyla | sağır ve işitme güçlüğü çeken oyuncular, gürültülü odalar, ana dili farklı olanlar | arka plan paneli %50 ila 75 opaklıkta; en fazla iki satır, satır başına yaklaşık 40 karakter |
| Yeniden atanabilir kontroller | motor engeller, solak oyuncular, bozuk tuşlar | atamaları tuşa göre değil eyleme göre sakla; komut ipuçlarında geçerli atamayı göster |
| Basılı tutma yerine aç/kapat seçenekleri | bir tuşu basılı tutamayan oyuncular | koşma, nişan alma, eğilme, şarj etme için |
| Azaltılmış hareket | harekete duyarlılık, vestibüler bozukluklar | ekran sarsıntısını, kamera sallanmasını, arayüz zıplamasını kapatır; oyun-teknik-sanatcisi'nin `reducedMotion` bayrağıyla eşgüdüm sağla |
| Flaş azaltma | ışığa duyarlı epilepsi | saniyede 3'ten hızlı tam ekran flaş yok; büyük kırmızı flaşları sınırla |
| Renkten bağımsız işaretler | renk görme eksikliği (erkeklerin yaklaşık %8'i) | takım, nadirlik ve tehlike için rengin yanında ikon, şekil ya da desen |
| Metin kontrastı 4.5:1 | az gören oyuncular, aydınlık odalar | sanat kılavuzundan; dünyanın üzerindeki metne arka plan ya da dış çizgi ekle |
| Her yerde duraklatma (tek oyunculu) | kesintiler, yorgunluk, bakım sorumlulukları | |
| Zorluk ya da yardım seçenekleri | pek çok neden | ayrı seçenekler (alınan hasar, zamanlama aralıkları, nişan yardımı) tek bir kaydırıcıdan iyidir |

Bunları Görüntü, Ses, Kontroller, Erişilebilirlik olarak gruplayan bir ayarlar ekranı, uzun tek bir listeden daha iyi bir varsayılandır.

## Girdi mimarisi

Tuşları değil eylemleri bağla. Her motorda bu yerleşik olarak var:

- **Godot:** Project Settings > Input Map. Oynanış kodunda `KEY_SPACE` yerine her zaman `Input.is_action_pressed("jump")` kullan. Arayüz gezinmesi zaten `ui_up`, `ui_down`, `ui_left`, `ui_right`, `ui_accept`, `ui_cancel` eylemlerini kullanır; bunlara gamepad olaylarını ekle. Çalışma zamanında yeniden atama için `InputMap` üzerinde düzenleme yap ve atamaları `user://` altına kaydet.
- **Unity:** Input Actions asset'iyle birlikte Input System paketi; ayrı `Gameplay` ve `UI` action map'leri, bir menü açıkken `UI` etkin, `Gameplay` devre dışı. Yeniden atamayı `PerformInteractiveRebinding()` halleder; `SaveBindingOverridesAsJson()` ile kaydet.
- **Web:** küçük bir eylem eşleme nesnesi (`{ jump: ["Space", "gamepad:0"] }`), klavye için `KeyboardEvent.code` (klavye düzeninden bağımsız), gamepad için her karede yoklanan `navigator.getGamepads()`.

Komut ipuçları son kullanılan cihazı izler: bir tuşa basıldıktan sonra klavye glifleri, bir gamepad düğmesine basıldıktan sonra gamepad glifleri gösterilir ve geçiş ayar değiştirmeden olur. Pek çok ücretsiz komut ikonu seti var; yayınlamadan önce her setin lisansını kontrol et ve manifeste kaydet.

## Menüler için focus kuralları

1. Her ekranın açıldığında tanımlı bir ilk focus'u vardır.
2. Yön hareketi o yöndeki en yakın kontrole gider; listelerde başa sarma sorun değildir, bütün bir grid boyunca başa sarma genellikle kafa karıştırır.
3. Geri eylemi her zaman çalışır ve bir seviye yukarı çıkar; en üst seviyedeki duraklatma menüsünde oyunu sürdürür.
4. Bir modal açmak focus'u onun içinde hapseder; kapatmak focus'u onu açan kontrole geri verir.
5. Focus asla görünmez bir kontrolde ya da devre dışı olup nedeni açıklanmayan bir kontrolde durmaz.
6. Kaydırma container'ları focus alan öğeyi görünür tutacak şekilde kayar.
7. Fare hover'ı ile klavye focus'u farklı olabilir; fare hareket ettiğinde görsel olarak hover kazanır, bir yöne basıldığında focus kazanır.

## Güvenli alanlar

- **TV ve konsol:** platform kendi güvenli alanını bildirmiyor ya da kullanıcı kalibrasyonu sunmuyorsa, kritik arayüzü her kenarda yaklaşık %5'lik bir boşluğun içinde tut.
- **Mobil:** cihazın bildirdiği güvenli alanı kullan (çentikler, yuvarlak köşeler, ana ekran göstergesi). Web: `<meta name="viewport" content="viewport-fit=cover">` ile birlikte `padding: env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left)`. Godot: `DisplayServer.get_display_safe_area()`. Unity: `Screen.safeArea`.
- **Steam Deck:** 1280x800 (16:10); 1080p boyutlarındaki metin küçük kalır, bu yüzden arayüz ölçeği ayarını orada test et.

## Çevrilecek metin

- Oyuncunun gördüğü tüm string'ler ilk günden itibaren id ile anahtarlanmış bir tabloda (`menu.start`, `hud.ammo`) durur; çoğul biçimleri çeviri sistemi halleder.
- %30 ila 40 fazladan alan bırak; İngilizceye tam sığan sabit genişlikli butonlardan kaçın.
- Cümleleri parçalardan kurma (`"You found " + count + " " + item`); kelime sırası diller arasında farklıdır. Yer tutuculu bütün şablonlar kullan.
- Türkçe, yerel ayara duyarlı büyük/küçük harf dönüşümü ister: `i` harfinin büyüğü `İ`, `I` harfinin küçüğü `ı`'dır. Büyük harfli başlık ve butonlar için ASCII büyütme değil, motorun yerel ayara duyarlı fonksiyonlarını kullan.
