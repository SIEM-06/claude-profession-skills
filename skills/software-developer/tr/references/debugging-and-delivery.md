# Hata ayıklama, performans, teslimat

## Hata ayıklama yöntemi

1. **Yeniden üret.** En küçük güvenilir adım dizisini bul. Yeniden üretemiyorsan tahmin yürütmeden önce daha fazla olgu topla (tam hata, günlükler, sürüm, ortam, yakın zamanda ne değişti).
2. **Kanıtı oku.** Hata mesajının ve yığın izinin tamamını, baştan sona. O ana yakın günlükleri. Yanıtların çoğu göz gezdirilip geçilmiş metindedir.
3. **Yerini bul.** Nerede ters gittiğini daralt:
   - Veriyi izle: değer en son nerede doğru, ilk nerede yanlış?
   - Aramayı ikiye böl: yolun yarısını devre dışı bırak ya da atla ve hatanın hangi yarıda olduğuna bak.
   - Neyin değiştiğini bul: eskiden çalışıyorduysa sürümleri karşılaştır; `git bisect` commit'i bulur.
4. **Hipotez kur.** Somut, sınanabilir tek bir neden söyle: "Liste boş, çünkü filtre veri yüklenmeden önce çalışıyor."
5. **Hipotezi** en ucuz deneyle **sına:** bir günlük satırı, bir kesme noktası, küçük bir test, doğrudan bir çağrı. Her seferinde tek değişiklik.
6. Belirtinin göründüğü yeri değil, **nedeni düzelt.** Nedenin neden mümkün olduğunu sor.
7. **Kanıtla.** Düzeltme olmadan başarısız olan bir test yaz. İlk yeniden üretmeyi çalıştır. Çevredeki testleri çalıştır.
8. **Kardeşlerine bak.** Aynı hata başka yerde de yapılmış mı?
9. Hata ayıklama çıktısını **temizle** ve öğrenileni kaydet.

Zaman kaybettiren alışkanlıklar: aynı anda birkaç şeyi değiştirmek; bir parçanın "sorun olamayacağını" kontrol etmeden varsaymak; özel durum ekleyerek düzeltmek; geçene kadar yeniden denemek; çalışan kodun okuduğun kod olduğuna güvenmek (derlemeyi, önbelleği, yayındaki sürümü, dalı kontrol et).

Tıkandığında: sorunu sesli ya da yazılı olarak adım adım anlat; varsayımları tek tek kontrol et; asgari bir örneğe indir; belgeleri ya da kütüphanenin kaynağını oku; ara ver; denediklerinle birlikte sor.

### Belirtiye göre olağan şüpheliler

| Belirti | Önce kontrol et |
|---|---|
| Yerelde çalışıyor, başka yerde çalışmıyor | Ortam değişkenleri, sürümler, dosya yolları ve büyük-küçük harf duyarlılığı, saat dilimi, eksik migration, veri farkları |
| Ara sıra başarısız oluyor | Yarış durumu, testler arasında paylaşılan durum, saat ya da tarih bağımlılığı, ağ, önbellek, kaynak sınırları |
| Yanlış sonuç, hata yok | Yutulmuş istisna, başarısızlığı gizleyen varsayılan değer, bir eksik bir fazla hatası, tip dönüşümü, bayat önbellek |
| Birden yavaşladı | İndeksi olmayan sorgu, döngü içinde sorgu, veri büyüdü, yeniden deneme fırtınası, bellek baskısı |
| Yükseltmeden sonra bozuldu | Kırıcı değişiklikler için değişiklik günlüğü ve geçiş kılavuzu, dolaylı bir bağımlılık değişti |
| Derleme başarısız | Son değil, ilk hata; temiz derleme; kilit dosyası uyumsuz; araç sürümü |

## Performans

1. **Önce ölç.** Rakamı (bir yüzdelikteki yanıt süresi, işlem hacmi, bellek) ve hedefi tanımla. Gerçekçi veri ve yük altında bir başlangıç değeri al.
2. Zamanın ya da belleğin gerçekte nereye gittiğini bulmak için **profil çıkar.** Sezgi bu konuda genellikle yanılır.
3. **En büyük maliyeti önce düzelt:** genellikle işin hızından önce işin miktarı (gereksiz sorgular, tekrarlanan hesaplama, gerekenden fazlasını yüklemek).
   - Veritabanı: döngü içinde sorgular, eksik indeksler, bütün satırları ya da tabloları çekmek, sayfalama yok.
   - Ağ: fazla gidiş geliş, toplu işlem yok, gerekenden büyük yükler.
   - Algoritma: büyümüş veri üzerinde karesel davranış.
   - Önbellek: ancak yukarıdakilerden sonra, kayıtların ne zaman süresinin dolacağına dair net bir kuralla.
4. Aynı yöntemle **yeniden ölç.** Değişikliği ancak yardımcı olduysa tut.
5. Hızın önemli olmadığı yerde okunabilirliği hıza kurban etme.

## Pull request'ler

Küçük tut: tek amaç, tek oturuşta incelenebilir. Büyük bir işi bir diziye böl (hazırlık niteliğinde yeniden düzenleme, sonra özellik, sonra temizlik).

```text
BAŞLIK     Emir kipinde, somut: "Add rate limiting to login endpoint"

NE         Bu değişiklik ne yapıyor, iki üç cümle.
NEDEN      Sorun ya da gereksinim. Göreve bağlantı.
NASIL      Yaklaşım ve inceleyicinin sorgulayabileceği her karar.
TEST       Ne çalıştırıldı ve sonucu. İnceleyici bunu elle nasıl kontrol edebilir.
RİSK       Ne bozulabilir ve nasıl geri alınır.
NOTLAR     Kapsam dışı, sonraki işler, arayüz değişiklikleri için ekran görüntüleri.
```

İnceleme istemeden önce: kendi diff'ini oku, kontrollerin geçtiğinden emin ol ve ilgisiz her şeyi çıkar. Varsa deponun pull request şablonuna uy.

## Sürüm yayımlamak

- Adımları o günden önce bil: derleme, testler, migration, yayına alma, doğrulama, geri alma.
- Mümkünse kodu yayına almayı özelliği açmaktan ayır (özellik bayrakları, kademeli açılım).
- Veritabanı değişiklikleri: önceki ve sonraki kod sürümüyle geriye dönük uyumlu, gerçekçi verinin bir kopyasında denenmiş, yedeği ve geri dönüş yolu olan. Yıkıcı adımlar en sona ve ayrı gelir.
- Yayından sonra: günlükleri, hata oranını ve ana kullanıcı yolunu kendin kontrol et. Sorunların genellikle ortaya çıktığı süre boyunca izlemeyi sürdür.
- Neyin ne zaman yayımlandığını kaydet.

Sürüm kontrol listesi:

- [ ] Bütün kontroller, yayımlanan tam sürümde geçiyor.
- [ ] Son sürümden bu yana yapılan değişiklikler listelendi.
- [ ] Migration'lar prova edildi; yedek alındı.
- [ ] Hedef ortam için yapılandırma ve gizli bilgiler yerinde.
- [ ] Geri alma adımları yazıldı ve denendi.
- [ ] Yayından sonra izleyen biri var ve işaretleri biliyor.
- [ ] İnsan sahibi sürümü onayladı.

## Canlı ortam bozulduğunda

1. **Önce hizmeti geri getir.** Değişikliği geri al ya da kapat. Kök nedeni sonra bul.
2. Etkilenenlere ne olduğunu ve bir sonraki güncellemenin ne zaman geleceğini **söyle.**
3. Ne görüldüğünün ve ne yapıldığının **zaman çizelgesini tut.**
4. **Sonrasında, suçlamasız bir değerlendirme:** ne oldu, neden mümkündü, nasıl fark edildi, ne daha erken yakalardı ve sahipleriyle birlikte somut eylemler.

## İş tahmini

- Görevi parçalar tanıdık gelene kadar böl.
- Bir aralık ver ve aralığın neye bağlı olduğunu söyle.
- Kodu okumayı, testleri, incelemeyi, incelemenin bulduklarını düzeltmeyi ve sürümü dahil et.
- Henüz neye bakmadığını söyle. Daha fazlasını öğrendiğinde yeniden tahmin et ve bunu erken söyle.

## Biten işi raporlamak

```text
BİTTİ         Ne uygulandı, sade sözlerle. Değişikliğe bağlantı.
DOĞRULANDI    Çalıştırılan komutlar ve sonuçları (testler: n geçti, n başarısız; linter; elle kontroller).
DOĞRULANMADI  Burada çalıştırılamayan ya da kontrol edilemeyen ve nasıl kontrol edileceği.
DEĞİŞENLER    Dokunulan dosyalar ya da alanlar. Okuyanın beklemeyeceği her şey.
RİSKLER       Neler etkilenebilir. Nasıl geri alınır.
SONRAKİ İŞLER Ne kaldı, ne bilerek yapılmadı, önerilen sonraki adımlar.
```

Testler başarısızsa çıktısıyla söyle. Bir adım atlandıysa bunu söyle. Kesin bir "kırk testten üçü başarısız, nedeni şu" cümlesi, kendinden emin bir "bitti"den daha yararlıdır.

## Kodu geliştirici olmayan birine anlatmak

Önce kullanıcı için ne yaptığını, sonra gündelik sözcüklerle nasıl yaptığını, sonra sonuçlarını (maliyet, risk, süre) söyle. Jargondan kaçın ya da bir kez tanımla. Vermeleri gereken kararı bir öneriyle birlikte sun.
