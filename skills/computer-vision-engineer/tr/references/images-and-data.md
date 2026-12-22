# Görüntüler ve veri

Kamera kurulumu planlarken, görüntü toplarken ya da etiketlerken, bölerken veya artırırken oku.

## 1. Görünecek mi? Önce hesapla

```text
mm başına piksel       = piksel olarak görüntü genişliği / mm olarak görüş alanı
nesnedeki piksel       = mm olarak nesne boyutu × mm başına piksel
görüş alanı            ≈ sensör genişliği × mesafe / odak uzaklığı      (mesafe odak uzaklığından çok büyükse)
hareket bulanıklığı    = mm/sn hız × sn pozlama × mm başına piksel      (piksel)
```

Örnek: görüş alanı 400 mm, kamera 2448 piksel geniş: mm başına 6,1 piksel. 0,3 mm'lik çizik 1,8 piksel kaplar: çok az. Karşıtlığı yüksek bir çiziği bulmaya yeten 3-4 piksel için mm başına 10-13 piksel gerekir: yaklaşık 185-245 mm'lik görüş, yani iki ya da üç kamera. Enini ölçmek için (yaklaşık 10 piksel) mm başına 33 piksel, yani yaklaşık 73 mm'lik görüş gerekir. 500 mm/sn'lik bant, 1 ms pozlamada ve mm başına 6,1 pikselde 3 piksel bulanıklaşır; 0,2 ms'de 0,6 piksel.

Bu rakamlar üst sınırdır: gerçekte neyin ayırt edildiğini merceğin keskinliği, odak ve alan derinliği belirler. Test kartına ya da gerçek parçaya bak.

**Ardından ağ görüntüyü küçültür.** 2448 pikseli 640'a indirmek her şeyi 3,8'e böler. Yanıt çoğu zaman başka model değil, karolama ya da daha büyük girdidir.

## 2. Işık ve kamera

- **İç mekân, denetimli ortam:** ışığı kendi lambanla, gün ışığına karşı kapakla ve sabit pozlama, kazanç ve beyaz dengesiyle sabit tut. Otomatik ayarlar görüntüyü çekimden çekime değiştirir.
- **Dış mekân ya da değişen ışık:** sabit pozlama öğlen bembeyaz, gece simsiyah görüntü verir. Sınırlı otomatik pozlama kullan: en uzun pozlama (hareket bulanıklığı) ve en yüksek kazanç (gürültü). Gündüz ve gece (kızılötesi) kipi arasındaki geçişi dene.
- Yön ortaya çıkarır: çizik ve kabartma için alçak yan ışık, dış hat ve delik için arka ışık, parlak parça için yaygın ışık, parlamaya karşı polarize filtre.
- Hızlı harekette global shutter; rolling shutter hareketliyi eğer.
- İşaretli sabit montaj. Kamera yerine konabilsin diye konumu ve ayarları kaydet.
- JPEG ve video sıkıştırması ince dokuyu yok eder. Test görüntülerini sistemin gerçekte alacağı biçimde sakla.

## 3. Toplama

Değişen koşulları listele (saha, kamera, ışık, hava, arka plan, tür, durum, açı, mesafe, kalabalık), sonra birleşimlerin tablosunu doldur. Yalnızca kolay olanları değil, kullanımda beklenenleri kapsa.

- **Çeşitlilik sayıyı geçer.** 50 durumdan 500 görüntü, tek durumdan 5.000 görüntüden iyidir.
- Kaba başlangıç: sınıflandırıcıya ince ayar için sınıf başına 100-300 görüntü, tespit için sınıf başına birkaç yüz ile 1.500 nesne. Sonra kararı öğrenme eğrisine bırak.
- Tipik arka planlı **boş görüntüler** ekle. Onlarsız yanlış alarm artar.
- Nadir olaylar: güvenle canlandır, dikkatle kes yapıştır, eğitimde sentetik görüntü kullan. Yalnızca gerçeklerde test et.
- Videodan her kareyi değil farklı olanları seç (sahne değişimi, hareket).
- Kayıt tut: saha, kamera, zaman, ayarlar, kullanım hakkı.

## 4. Etiketleme kuralları

Resimlerle yaz: kutu sıkı mı, paylı mı; gizli nesne (görünen kısım mı, tahmini bütünü mü); kenarda kesilen; etiketlenecek en küçük boyut; gruplar; yansımalar ve nesnenin resmi; kuşkulu durumlar ("yok say" etiketi).

- **Bütün** örnekleri etiketle. Etiketsiz kalan nesne, tespit modeline onu bastırmayı öğretir.
- İki kişi 50 görüntü etiketler. Kutuları eşleştir, karşılaştır. İnsanların kusur üzerinde anlaşamadığı yerde hiçbir model kararlı olmaz; kuralı kalite yöneticisine sor.
- Model destekli etiketleme zaman kazandırır ama etiketçi fazla kolay onaylar. Rastgele bir kısmı sıfırdan kontrol et.
- Her dışa aktarımdan sonra rastgele 50 görüntüye kutuları çiz. Tipik hatalar: yer değiştirmiş x ve y, mutlak sanılan göreli değer, bir kaymış sınıf numarası, yok sayılan EXIF döndürmesi.

## 5. Bölme

Kullanımda yeni olana göre grupla: saha, kamera, gün, üretim partisi, kişi, video. Yakın kopyalar algısal hash ya da embedding ile bulunur. Bütün bir sahayı ya da dönemi son test olarak ayır. Skor 0,95'ten (rastgele bölme) 0,70'e (yeni saha) düşüyorsa gerçek olan 0,70'tir.

## 6. Artırma

| Değişiklik | Neye iyi | Ne zaman zararlı |
|---|---|---|
| Yatay çevirme | Çoğu sahne | Yazı, trafik işareti, sağ sol önemliyse |
| Dikey çevirme, döndürme | Havadan, mikroskop, serbest duran parça | Sokak sahnesi, dik duran nesne |
| Kırpma, ölçek | Neredeyse her zaman | Nesne kaybolup etiketi kaldığında |
| Parlaklık, karşıtlık, renk | Değişen ışık | Sınıf rengin kendisiyse |
| Bulanıklık, gürültü, sıkıştırma | Gerçek kamera | Kusuru gizlediğinde |
| Mozaik, karıştırma | Az verili tespit | Eğitimin sonu; son epoch'larda kapat |

Kutu ve maske görüntüyle birlikte hareket etmeli; kutular verilirse kütüphane bunu yapar. Kütüphanenin lisansına da bak: klasik `albumentations` MIT lisanslıdır ama artık etkin geliştirilmiyor, ardılı AGPL ya da ticari lisanslı; `torchvision.transforms.v2` de kutu ve maskeyi işler.

```python
import torch
from torchvision import tv_tensors
from torchvision.transforms import v2

train_tf = v2.Compose([
    v2.RandomPhotometricDistort(p=0.5),
    v2.RandomIoUCrop(),
    v2.RandomHorizontalFlip(p=0.5),
    v2.Resize((640, 640)),
    v2.SanitizeBoundingBoxes(),          # drops boxes that became empty, with their labels
    v2.ToDtype(torch.float32, scale=True),
])
h, w = image.shape[-2:]                  # image: uint8 tensor, C×H×W
image, target = train_tf(tv_tensors.Image(image), {
    "boxes": tv_tensors.BoundingBoxes(boxes, format="XYXY", canvas_size=(h, w)),
    "labels": labels,
})
```

`Resize((640, 640))` oranları değiştirir. Yayındaki sistem bunun yerine dolgu yapıyorsa (letterbox) burada da aynısını yap.
