# Stüdyo protokolü: beş oyun sanatı skill'i nasıl birlikte çalışır

Bu dosya beş oyun sanat stüdyosu skill'inin hepsinde aynıdır. Değiştirirsen beş klasörün hepsinde değiştir.

## Beş rol

| Skill | Sahibi olduğu | Okuduğu | Asla düzenlemediği |
|---|---|---|---|
| `oyun-sanat-yonetmeni` | `docs/art-bible.md`, tema token dosyası, manifest'in üst düzey alanları | tüm depo | oynanış kodu |
| `oyun-arayuz-gelistiricisi` | UI bileşenleri, ekranlar, UI tema kaynakları | art bible, token'lar, manifest | art bible, token değerleri |
| `oyun-2d-varlik-atolyesi` | 2D sprite'lar, tile'lar, ikonlar, atlaslar, 2D yükleyiciler | art bible, token'lar, manifest | UI yerleşimi, shader'lar |
| `oyun-3d-hatti` | mesh'ler, materyaller, ışık düzeni, model yükleyiciler | art bible, token'lar, manifest | UI, post-processing |
| `oyun-teknik-sanatcisi` | shader'lar, VFX, post-processing, kamera hissi, kalite ayarları | art bible, token'lar, manifest | token değerleri, varlık kaynak dosyaları |

Manifest'teki `owner`, `from` ve `to` alanları, Türkçe skill'lerde bile her zaman şu İngilizce kimlikleri kullanır, çünkü `scripts/validate_manifest.py` bunları denetler: `oyun-sanat-yonetmeni` -> `game-art-director`, `oyun-arayuz-gelistiricisi` -> `game-ui-implementer`, `oyun-2d-varlik-atolyesi` -> `game-2d-asset-forge`, `oyun-3d-hatti` -> `game-3d-pipeline`, `oyun-teknik-sanatcisi` -> `game-tech-artist`.

Başka bir rolün sahibi olduğu bir şeye ihtiyaç duyan rol, manifest'in `requests` dizisine bir istek yazar (aşağıya bakın) ve kullanıcıya söyler. Diğer rolün dosyasını sessizce değiştirmez. Tek istisna: her rol başka bir rolün dosyasındaki bariz bir yazım hatasını ya da bozuk bir import'u düzeltebilir, ancak bunu cevabında belirtmek zorundadır.

## Üç ortak dosya

Beş rolün hepsi çalışmaya başlamadan önce bunları okur. Kullanıcının stili hiçbir zaman iki kez anlatmak zorunda kalmamasının nedeni bunlardır.

1. **`docs/art-bible.md`**: en fazla yaklaşık 80 satırda görsel kurallar. Temel ilkeler, kamera ve ölçek, renk tablosu, ışık, konturlar, tipografi, yasak kalıplar ve dış üreticiler için `STYLE_TOKEN_BLOCK`.
2. **Tema token dosyası**: aynı renkler ve sayılar, oyunun içe aktardığı kod olarak. Yolu motora bağlıdır:
   - Web (TypeScript): `src/config/artTokens.ts`, UI DOM/CSS ise ek olarak `src/styles/art-tokens.css`
   - Godot 4: `res://config/art_tokens.gd`
   - Unity: `Assets/Scripts/Config/ArtTokens.cs`
   - Diğer motorlar: en yakın karşılığı, manifest'in `tokenFile` alanına kaydedilir
3. **`docs/asset-manifest.json`**: stüdyonun ürettiği ya da beklediği her şeyin kaydı. Şema aşağıdadır; her skill'de `scripts/validate_manifest.py` olarak bir doğrulayıcı bulunur.

Proje bunları zaten başka bir yerde tutuyorsa ikinci bir kopya oluşturmak yerine mevcut konumu kullan ve onu manifest'in `paths` nesnesine yaz.

## Ortak dosyalar eksik olduğunda

- Art bible yoksa ve kullanıcı UI, sprite, model ya da efekt istediyse durma. Mevcut görselleri oku, onlardan küçük, geçici bir token kümesi çıkar, bunu kodda `// TEMP TOKENS: run game-art-director` yorumuyla (ya da dilin karşılığıyla) işaretle ve cevapta `oyun-sanat-yonetmeni` çalıştırılınca bunun birleştirileceğini söyle.
- Başka bir rolün içinden asla eksiksiz bir art bible uydurma. Bu sanat yönetmeninin işidir ve birbiriyle yarışan iki bible hiç olmamasından kötüdür.

## Çalışma sırası

1. Başta bir kez `oyun-sanat-yonetmeni`, görsel bir yenilemede yeniden.
2. Diğer dördü herhangi bir sırayla, kullanıcı isterse paralel olarak, çünkü her biri farklı dosyaların sahibidir.
3. Kullanıcı build'i oynadıktan sonra: her seferinde tek bir role küçük "delta" istekleri ("arka plan çok parlak, oyuncu kayboluyor"). Rol yalnızca kendi dosyalarını değiştirir ve tüm kurulumunu yeniden çalıştırmaz.

Palette ya da stilde bir değişiklik sanat yönetmenine geri döner. Sanat yönetmeni manifest'te `styleVersion` değerini artırır ve `styleVersion` değeri daha düşük olan her varlık, sahibi ona yeniden bakana kadar `stale` olarak işaretlenir.

## Manifest şeması (sürüm 1)

```json
{
  "manifestVersion": 1,
  "project": "Ember Hollow",
  "engine": "godot-4",
  "styleVersion": 1,
  "targetResolution": [1920, 1080],
  "pixelGrid": 16,
  "unitsPerMeter": 1,
  "tokenFile": "res://config/art_tokens.gd",
  "paths": { "artBible": "docs/art-bible.md" },
  "sprites": [],
  "models3d": [],
  "uiScreens": [],
  "shaders": [],
  "vfx": [],
  "requests": []
}
```

`pixelGrid`, pixel olmayan oyunlar için `null` olur. `unitsPerMeter` Godot, Unity ve Three.js için `1` olur; başka birimler kullanan motorlar için ayarla (Unreal santimetre kullanır, yani `100`).

Beş varlık dizisindeki her girdinin şu alanları vardır:

| Alan | Tür | Anlamı |
|---|---|---|
| `id` | string, dosya genelinde benzersiz | `snake_case`, örneğin `hero_idle`, `prop_barrel`, `hud_main`, `fx_hit_flash` |
| `owner` | beş skill kimliğinden biri (İngilizce: `game-art-director`, `game-ui-implementer`, `game-2d-asset-forge`, `game-3d-pipeline`, `game-tech-artist`) | onu kimin yaptığı ve kimin değiştirebileceği |
| `status` | aşağıya bakın | ne durumda olduğu |
| `path` | string | projedeki dosya yolu (beklerken planlanan yol) |
| `styleVersion` | tam sayı | üretildiği `styleVersion` |

Durum değerleri: `procedural-live` (kodda üretilmiş ve çalışıyor), `awaiting-raster` (dışarıdan bir 2D görsel bekleniyor; bir yedek çalışıyor), `awaiting-model` (dışarıdan bir 3D model bekleniyor; bir yedek çalışıyor), `imported` (dış dosya yerinde ve bağlanmış), `stale` (daha eski bir stil sürümü için üretilmiş), `deprecated` (yalnızca başvurular kaldırılana kadar tutuluyor).

Diziye göre işe yarar isteğe bağlı alanlar:

- `sprites`: `size` `[w, h]`, `frames` (animasyon adından frame sayısına nesne), `pivot` (`"bottom-center"`, `"center"` ya da piksel cinsinden `[x, y]`), `filter` (`"nearest"` ya da `"linear"`), `prompt` (varsa kullanılan dış prompt), `source` (`"procedural"`, `"midjourney"`, `"flux"`, `"hand-drawn"`...)
- `models3d`: `targetHeightM`, `triBudget`, `pivot`, `fallback` (prosedürel yedeğin yolu), `prompt`, `source`
- `uiScreens`: `route` ya da `scene`, `hotkey`, `states` (liste)
- `shaders` ve `vfx`: `target` (neye bağlı olduğu), `params` (addan varsayılan değere nesne), `quality` (`"low"`, `"high"` ya da `"all"`)

`requests` girdileri: `{ "from": "game-ui-implementer", "to": "game-art-director", "what": "need a disabled-state colour with 3:1 against bgElevated", "status": "open" }`. Sahibi, isteği karşıladığında `status` değerini `done` yapar.

## Sohbette devir

Her rol cevabını kendi SKILL.md dosyasında verilen kısa çıktı sözleşmesiyle bitirir: değişen dosyalar, çalışan oyunda nerede görüleceği ve ayarlamaya değer iki ila dört düğme. Uzun gerekçeler dosyalara yazılır ya da hiç yazılmaz, sohbete değil.

## Dil

Kullanıcıya onun yazdığı dilde cevap ver. Depoya giden dosya içerikleri (kod, yorumlar, art bible, manifest), proje zaten başka bir dil kullanmıyorsa İngilizcedir. Dış üretici prompt'ları her zaman İngilizcedir, çünkü üreticiler İngilizceye göre ayarlanmıştır.

## Her zaman kullanıcıya geri dönenler

- Bir dış üreticide (Midjourney, FLUX, Meshy, Tripo ve benzerleri) para ya da kredi harcamak veya birine kaydolmak.
- Lisans açısından hassas bir kaynak seçmek: fontlar, varlık paketleri, internette bulunan modeller. Lisansı manifest girdisinin `license` alanına kaydet.
- Kullanıcının kendi görsellerini kaldıran ya da değiştiren her şey.
- Yapay zekâyla üretilmiş içeriği ticari bir sürümde yayınlamak. Platformlar beyan ister (Steam'in içerik anketi oyuncuların gördüğü yapay zekâ üretimi içeriği sorar) ve neyin beyan edileceğine kullanıcı karar verir.
