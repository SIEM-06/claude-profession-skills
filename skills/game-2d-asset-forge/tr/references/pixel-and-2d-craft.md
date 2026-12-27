# Pixel ve 2D zanaatı

SKILL.md'deki özetin arkasındaki kurallar, gerekçeleriyle birlikte; böylece istisnalara kendin karar verebilirsin.

## Renk rampası kurmak

Rampa, tek bir malzemeyi gölgelendirmek için kullanılan 3 ila 5 tondur. Taban olarak sanat kılavuzundaki rengi alıp kur:

1. Kılavuz rengini ortaya koy.
2. Her koyu adımda: açıklığı yaklaşık 10 ila 15 puan düşür, tonu maviye ya da mora doğru 10 ila 20 derece döndür (ten ve ahşap gibi sıcak malzemelerde kırmızı-mora doğru) ve doygunluğu biraz artır; yalnızca en koyu adımda doygunluk yeniden düşer.
3. Her açık adımda: açıklığı artır, tonu sarıya doğru 10 ila 20 derece döndür, en üstte doygunluğu hafifçe düşür.
4. Rampaları paylaş: çim rampasının en koyu tonu taş rampasının gölge tonu olabilir. Toplamda daha az renk, daha bütünlüklü bir görünüm demektir.

Neden: gerçek gölgeler gökyüzüyle (mavi), gerçek parlak noktalar güneşle (sıcak) aydınlanır. Siyah ekleyerek gölgelendirmek renkleri çamurlu ve gri yapar; acemiliği en sık ele veren işaret budur.

Adaçayı yeşili bir tabandan örnek (HSL): gölge 2 `hsl(180 30% 22%)`, gölge 1 `hsl(165 34% 36%)`, taban `hsl(150 30% 52%)`, açık `hsl(133 34% 70%)`, parlak nokta `hsl(116 30% 87%)`. Her adım tonu 15 ila 17 derece kaydırır: aşağı inerken maviye, yukarı çıkarken sarıya doğru.

## Mixel'ler ve tek yoğunluğun önemi

Mixel, komşularından farklı boyutta bir pikseldir: 16x16 çizilmiş bir sprite'ın yanında 32x32 çizilip küçültülmüş bir sprite ya da 1.5x ölçeklenmiş bir sprite. Göz grid'i stil olarak okur; onu bozmak, adını koyamayan insanlara bile hata gibi görünür. Çözümler:

- Her şeyi aynı temel çözünürlük için çiz.
- Tek tek sprite'ları değil, tüm oyunu bir tam sayıyla ölçekle (viewport yöntemi).
- Bir obje daha büyük olmalıysa onu daha büyük çiz, ölçekleme.
- Döndürme: döndürülmüş kareleri çiz (top-down için 8 yön) ya da grid'i koruyan adımlarla döndür (90 derece); serbest döndürme yalnızca hızlı hareket eden parçacıklar için kabul edilebilir.
- Metin: pixel font kendi tasarım boyutunda ya da onun tam katında, aynı grid üzerinde.

## Çizgiler ve eğriler

- **Jaggy (tırtık):** bir eğride düzensiz basamaklar (1, 3, 1, 2). Eğrilerin pürüzsüz okunması için düzenli diziler kullan (3, 2, 1, 1, 2, 3).
- **Double (çift piksel):** bir piksel olması gereken yerde iki piksel kalınlığında çizgi, genelde köşelerde. Fazla pikseli sil.
- **Sel-out (seçici outline):** outline, ışık alan tarafta dolgu renginin daha koyu tonunu, gölgeli tarafta ve arka plana karşı en koyu tonu ya da `shadowTint` rengini alır. Silueti korurken sprite'ı yumuşatır.
- **Pillow shading (yastık gölgelendirme):** ışıktan bağımsız olarak her kenara doğru koyulaşan gölgelendirme. Bunun yerine kılavuzun ışık yönüne göre gölgelendir.
- **Banding (bantlaşma):** outline'ı takip eden paralel ton şeritleri; formu düz gösterir. Bantları formu izleyen küme (cluster) şekilleriyle kır.

## Oyun boyutunda okunabilirlik

Bir varlığı her zaman oyuncunun gördüğü boyut ve hızda, gerçek arka plan üzerinde değerlendir:

- Yalnızca yakınlaştırılmış halde değil, 1x'te ve oyunun ölçeğinde önizle.
- Sprite'ı bölümün en koyu ve en açık arka planlarına koy.
- Göz kısma ya da bulanıklaştırma testi: ekran görüntüsünü bulanıklaştır; oyuncu ve tehditler yine öne çıkmalı.
- Hareket testi: kare kare iyi görünen bir animasyon hızlanınca sıçrayabilir ya da kayabilir; oyunda döngü halinde izle.

## Oyunlarda en çok önemli olan animasyon ilkeleri

- **Hazırlık (anticipation)** oyuncuya düşman saldırılarına tepki verecek zaman tanır. Düşmanın saldırıya hazırlanması süs değil, oynanıştır: oyuncunun kaçması gereken bir işaret için 0.3 ila 0.6 sn.
- **Darbede bekleme** (2 ila 4 kare ya da bir kare artı teknik sanatçıdan hit-stop) ağırlık hissi verir.
- **Smear kareleri:** hızlı bir savuruş sırasında tek bir uzatılmış kare hareket bulanıklığı gibi okunur.
- **Yaylar:** uzuvlar ve silahlar düz çizgilerde değil, yaylar üzerinde hareket eder.
- **Örtüşme ve takip (overlap and follow-through):** saç, pelerin ve kuyruk gövde durduktan sonra yerine oturur.
- **Sabit temas:** yere basması gereken ayaklar kaymaz; adımı hareket hızıyla eşleştir.
- **Okunabilir ilk kare:** animasyon kesilirse ya da oyuncu yalnızca bir anlığına görürse diye, bir saldırının ilk karesi daha baştan "saldırı" demeli.

## Sprite sheet düzeni

- Satır başına bir animasyon ya da animasyon başına bir şerit; sheet başına tek tip hücre boyutu.
- Kare başına kırpma yerine hücre boyutunu en büyük kareden biraz büyük bırak (savuruşlar ve efektler için); kare başına offset destekleyen bir paketleyici kullanılıyorsa bu durum değişir.
- Motor herhangi bir filtreleme ya da mipmap ile örnekleme yapıyorsa taşmayı önlemek için hücreler arasında 1 ila 2 px şeffaf boşluk bırak.
- Dosyaları `<entity>_<animation>.png`, kareleri `<entity>_<animation>_<index>` (sıfırdan başlayan) olarak adlandır; manifest id'si temel adla eşleşir.

## İzometriğe özgü noktalar

- 2:1 dimetrik: çizgiler 1 aşağı için 2 piksel yana basamaklanır. 64x32'lik bir tile'ın üstü baklava biçimindedir; duvarlar dikey yükselir.
- Tüm objeler aynı taraftan aydınlatılır; hangi taraf olduğunu kılavuz belirler.
- Sıralama: sprite'ın tepesine göre değil, tabanının (en alt noktanın) y değerine göre çiz; her sprite'a taban pivotunu ver.
- Oyuncunun arkasından geçebildiği uzun objelerin ya katmanlara bölünmesi ya da oyuncu arkalarındayken kesilip soldurulması (cut-away, fade) gerekir.

## Vektör ve boyama stilleri

- Çizgi kalınlığı bir stil kararıdır: büyük ve küçük varlıklar uyuşsun diye onu varlık yüksekliğinin bir oranı olarak yaz (örneğin 1/32).
- Gölgelendirme 2 ila 3 düz şekille (taban, gölge, parlak nokta), kılavuzun ışığıyla hizalı.
- Doku katmanları (kağıt, fırça) tüm varlıklar için ekran ya da dünya uzayında sabit bir ölçekte; her sprite'la birlikte ölçeklenmez.
- Vektör sanatı oyun için rasterleştirirken tam gösterim boyutunda ya da mipmap'li olarak iki katında dışa aktar; motorun küçük bir dışa aktarımı büyütmesine asla izin verme.
