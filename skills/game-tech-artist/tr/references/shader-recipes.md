# Shader tarifleri

Sık ihtiyaç duyulan küçük shader'lar, motor başına. Her biri değerlerini sanat kitapçığı varsayılanlarıyla parametre olarak dışarı açar. Önce hedef motor sürümünü ve pipeline'ı kontrol et (SKILL.md, 1. adım).

## Hit flash ve dissolve, 2D

### Godot 4 (`canvas_item`)

```glsl
// res://fx/sprite_fx.gdshader: assign via a ShaderMaterial on the Sprite2D / AnimatedSprite2D
shader_type canvas_item;

uniform vec4 flash_color : source_color = vec4(1.0, 1.0, 1.0, 1.0);
uniform float flash_amount : hint_range(0.0, 1.0) = 0.0;
uniform sampler2D dissolve_noise : filter_nearest, repeat_enable;   // a NoiseTexture2D
uniform float dissolve : hint_range(0.0, 1.0) = 0.0;
uniform vec4 edge_color : source_color = vec4(0.95, 0.71, 0.27, 1.0);   // art bible accentPrimary
uniform float edge_width : hint_range(0.0, 0.2) = 0.05;

void fragment() {
	vec4 tex = texture(TEXTURE, UV) * COLOR;
	vec3 rgb = mix(tex.rgb, flash_color.rgb, flash_amount);
	float n = texture(dissolve_noise, UV).r;
	float keep = step(dissolve, n);                                 // 0 where dissolved
	float edge = step(dissolve, n + edge_width) - keep;             // thin band at the border
	rgb = mix(rgb, edge_color.rgb, edge * step(0.001, dissolve));
	COLOR = vec4(rgb, tex.a * max(keep, edge));
}
```

Denetleyici: flash mantığından her karede `material.set_shader_parameter("flash_amount", value)`. Tek bir `ShaderMaterial` kaynağını paylaşan sprite'ların hepsi birlikte parlar: materyalde "Local to Scene" seçeneğini aç ya da her örnek için çoğalt (`_ready` içinde `material = material.duplicate()`). `instance uniform` yalnızca `spatial` shader'larda kullanılır (canvas_item örnek başına uniform desteklemez).

### PixiJS 8 (filtre, WebGL)

```ts
import { Filter, GlProgram, defaultFilterVert } from "pixi.js";

const frag = `
in vec2 vTextureCoord;
out vec4 finalColor;
uniform sampler2D uTexture;
uniform vec3 uFlashColor;
uniform float uFlash;
void main() {
  vec4 c = texture(uTexture, vTextureCoord);
  // premultiplied alpha: mix toward flash * alpha
  finalColor = vec4(mix(c.rgb, uFlashColor * c.a, uFlash), c.a);
}`;

export function makeFlashFilter(): Filter {
  return new Filter({
    glProgram: GlProgram.from({ vertex: defaultFilterVert, fragment: frag }),
    resources: {
      flashUniforms: {
        uFlashColor: { value: new Float32Array([1, 1, 1]), type: "vec3<f32>" },
        uFlash: { value: 0, type: "f32" },
      },
    },
  });
}
// sprite.filters = [flash]; flash.resources.flashUniforms.uniforms.uFlash = value;
```

Filtreler her sprite'ı ekran dışı bir dokuya render eder; parlayan onlarca düşman için tint tabanlı bir flash daha ucuzdur. WebGPU ile render ediliyorsa bir `gpuProgram` (WGSL) sürümü de gerekir.

### Unity URP (HLSL, flash'lı unlit sprite)

```hlsl
// Assets/Shaders/SpriteFlash.shader
Shader "Game/SpriteFlash"
{
    Properties
    {
        [MainTexture] _MainTex ("Sprite", 2D) = "white" {}
        _FlashColor ("Flash Color", Color) = (1,1,1,1)
        _FlashAmount ("Flash Amount", Range(0,1)) = 0
    }
    SubShader
    {
        Tags { "RenderType"="Transparent" "Queue"="Transparent" "RenderPipeline"="UniversalPipeline" }
        Blend SrcAlpha OneMinusSrcAlpha
        Cull Off ZWrite Off

        Pass
        {
            HLSLPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"

            struct Attributes { float4 positionOS : POSITION; float2 uv : TEXCOORD0; float4 color : COLOR; };
            struct Varyings { float4 positionHCS : SV_POSITION; float2 uv : TEXCOORD0; float4 color : COLOR; };

            TEXTURE2D(_MainTex); SAMPLER(sampler_MainTex);
            CBUFFER_START(UnityPerMaterial)
                float4 _MainTex_ST;
                float4 _FlashColor;
                float _FlashAmount;
            CBUFFER_END

            Varyings vert (Attributes v)
            {
                Varyings o;
                o.positionHCS = TransformObjectToHClip(v.positionOS.xyz);
                o.uv = TRANSFORM_TEX(v.uv, _MainTex);
                o.color = v.color;
                return o;
            }

            half4 frag (Varyings i) : SV_Target
            {
                half4 c = SAMPLE_TEXTURE2D(_MainTex, sampler_MainTex, i.uv) * i.color;
                c.rgb = lerp(c.rgb, _FlashColor.rgb, _FlashAmount);
                return c;
            }
            ENDHLSL
        }
    }
}
```

Örneklerin materyal kopyası oluşturmaması için bir `MaterialPropertyBlock` ile sür (`block.SetFloat("_FlashAmount", v); renderer.SetPropertyBlock(block);`). `UnityPerMaterial` buffer'ı shader'ı SRP Batcher ile uyumlu tutar. Bu sprite shader'ı unlit'tir; ışıklı bir 2D renderer kurulumunda bunun yerine aynı lerp ile Shader Graph'ın Sprite Lit hedefini kullan.

## Hit flash, 3D

### Three.js (WebGLRenderer, standart bir materyale yama)

```ts
import * as THREE from "three";

/** Adds a uFlash uniform to a MeshStandardMaterial; returns the uniform to animate. */
export function addFlash(material: THREE.MeshStandardMaterial, flashColor = new THREE.Color("#FFFFFF")) {
  const uniforms = { uFlash: { value: 0 }, uFlashColor: { value: flashColor } };
  material.onBeforeCompile = (shader) => {
    Object.assign(shader.uniforms, uniforms);
    shader.fragmentShader = shader.fragmentShader
      .replace("#include <common>", "#include <common>\nuniform float uFlash;\nuniform vec3 uFlashColor;")
      .replace("#include <dithering_fragment>", "#include <dithering_fragment>\ngl_FragColor.rgb = mix(gl_FragColor.rgb, uFlashColor, uFlash);");
  };
  material.customProgramCacheKey = () => "flash";
  return uniforms.uFlash;
}
```

Bağımsız flash'lar için her düşmanın kendi materyal klonu (ya da `InstancedMesh` ile örnek başına attribute'ları) olmalı. Shader chunk adları sürümler arasında zaman zaman değişir; `onBeforeCompile` eşleşmeyi bırakırsa kurulu sürümün chunk listesine bak. WebGPURenderer için bunun yerine TSL kullan: `MeshStandardNodeMaterial` ile `material.colorNode = mix(texture(map), color(flashColor), uniform(0))`.

### Godot 4 (`spatial`)

```glsl
shader_type spatial;
uniform vec4 albedo : source_color = vec4(0.37, 0.69, 0.58, 1.0);
uniform sampler2D albedo_tex : source_color, filter_linear_mipmap;
instance uniform float flash_amount : hint_range(0.0, 1.0) = 0.0;   // per-instance, no material copies
uniform vec4 flash_color : source_color = vec4(1.0);

void fragment() {
	vec3 base = albedo.rgb * texture(albedo_tex, UV).rgb;
	ALBEDO = mix(base, vec3(0.0), flash_amount);
	EMISSION = flash_color.rgb * flash_amount * 2.0;   // emission stays bright regardless of lighting
	ROUGHNESS = 0.6;
}
```

Örnek başına ayarla: `mesh_instance.set_instance_shader_parameter("flash_amount", v)`.

## Outline'lar

| Yöntem | Uygun olduğu yer | Maliyet |
|---|---|---|
| Ters gövde (inverted hull: ikinci geçiş, arka yüzler, normaller boyunca itilmiş vertex'ler) | toon karakterler, prop'lar | nesne başına bir ek çizim; yumuşatılmış normaller olmadan sert kenarlarda bozulur |
| Ekran uzayı (post aşamasında derinlik ve normal ile kenar tespiti) | tüm sahnede mürekkep görünümü | bir tam ekran geçiş; çözünürlüğe göre ölçeklenen genişlik |
| Sprite outline (komşuların alpha'sını örnekle) | 2D sprite'lar, toplanabilir nesne vurgusu | sprite başına; genişlik texel cinsinden |

Godot sprite outline (1 texel, piksel sanata uygun):

```glsl
shader_type canvas_item;
uniform vec4 outline_color : source_color = vec4(0.11, 0.106, 0.18, 1.0);   // art bible shadowTint
uniform bool enabled = true;

void fragment() {
	vec4 c = texture(TEXTURE, UV);
	float a = texture(TEXTURE, UV + vec2(TEXTURE_PIXEL_SIZE.x, 0.0)).a
	        + texture(TEXTURE, UV - vec2(TEXTURE_PIXEL_SIZE.x, 0.0)).a
	        + texture(TEXTURE, UV + vec2(0.0, TEXTURE_PIXEL_SIZE.y)).a
	        + texture(TEXTURE, UV - vec2(0.0, TEXTURE_PIXEL_SIZE.y)).a;
	float edge = step(0.5, a) * (1.0 - step(0.5, c.a)) * float(enabled);
	COLOR = mix(c, outline_color, edge);
}
```

Sprite'ın çevresinde 1 px saydam boşluk olmalı, yoksa outline hücre kenarında kesilir. Atlas'larda `TEXTURE_PIXEL_SIZE` tüm atlas dokusunu ifade eder; komşu örneklemesi için istenen de budur.

## Toon ramp (3D)

Godot: `StandardMaterial3D` üzerinde `diffuse_mode = DIFFUSE_TOON` sert bir ışık-gölge sınırı verir; stilize 3 bantlı bir ramp için `light()` fonksiyonlu bir `spatial` shader:

```glsl
shader_type spatial;
uniform vec4 albedo : source_color = vec4(1.0);
uniform vec4 shadow_tint : source_color = vec4(0.23, 0.29, 0.42, 1.0);   // art bible shadowTint
uniform float bands : hint_range(2.0, 6.0) = 3.0;

void fragment() { ALBEDO = albedo.rgb; }

void light() {
	float ndl = clamp(dot(NORMAL, LIGHT), 0.0, 1.0) * ATTENUATION;
	float stepped = floor(ndl * bands) / (bands - 1.0);
	vec3 lit = mix(shadow_tint.rgb, vec3(1.0), clamp(stepped, 0.0, 1.0));
	DIFFUSE_LIGHT += ALBEDO * lit * LIGHT_COLOR / PI;
}
```

Three.js: nearest filtreli bir gradyan haritasıyla `MeshToonMaterial` (oyun-3d-hatti skill'inin materyal tarifine bak). Unity URP: ana ışığı okuyan (`GetMainLight()`) ve bir ramp dokusuyla basamaklandıran özel fonksiyonlu Shader Graph.

## Pikselleştirme ve CRT (post-processing)

3D render edilen piksel sanat için pikselleştirme: nearest filtrelemeyle düşük çözünürlüklü bir hedefe (örneğin 320x180) render et ve tam sayı katıyla büyüt; bir pikselleştirme shader'ından daha ucuz ve daha temizdir. Godot'da: `stretch = true` ve ölçeğe ayarlanmış `stretch_shrink` ile bir `SubViewportContainer` içinde temel çözünürlükte bir `SubViewport`; ya da proje stretch ayarları. Three.js'de: küçük bir render hedefi ve nearest filtreli tam ekran bir quad ile `renderer.setPixelRatio(1)`.

Hafif scanline'lar (`hint_screen_texture` kullanan tam ekran bir `ColorRect` üzerinde Godot `canvas_item`):

```glsl
shader_type canvas_item;
uniform sampler2D screen_tex : hint_screen_texture, filter_linear_mipmap;
uniform float line_strength : hint_range(0.0, 0.5) = 0.12;
uniform float lines_per_screen = 270.0;    // match the base resolution height for pixel games
uniform float vignette : hint_range(0.0, 1.0) = 0.25;

void fragment() {
	vec3 c = texture(screen_tex, SCREEN_UV).rgb;
	float line = 0.5 + 0.5 * sin(SCREEN_UV.y * lines_per_screen * TAU);
	c *= 1.0 - line_strength * line;
	vec2 d = SCREEN_UV - 0.5;
	c *= 1.0 - vignette * dot(d, d) * 2.0;
	COLOR = vec4(c, 1.0);
}
```

Yoğunluğu düşük tut; küçük metnin üzerindeki scanline'lar okunabilirliği bozar. `line_strength` değerini `fxQuality` ayarına ve bir ayar anahtarına bağla.
