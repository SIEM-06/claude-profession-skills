# Shader recipes

Small, commonly needed shaders, per engine. Each exposes its values as parameters with art-bible defaults. Check the target engine version and pipeline first (SKILL.md, step 1).

## Hit flash and dissolve, 2D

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

Controller: `material.set_shader_parameter("flash_amount", value)` each frame from the flash logic. Sprites sharing one `ShaderMaterial` resource would all flash together: enable "Local to Scene" on the material, or duplicate it per instance (`material = material.duplicate()` in `_ready`). Use `instance uniform` only in `spatial` shaders (canvas_item does not support per-instance uniforms).

### PixiJS 8 (filter, WebGL)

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

Filters render each sprite to an offscreen texture; for dozens of flashing enemies, a tint-based flash is cheaper. With WebGPU rendering, a `gpuProgram` (WGSL) version is also needed.

### Unity URP (HLSL, unlit sprite with flash)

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

Drive it with a `MaterialPropertyBlock` (`block.SetFloat("_FlashAmount", v); renderer.SetPropertyBlock(block);`) so instances do not create material copies. The `UnityPerMaterial` buffer keeps the shader SRP Batcher compatible. This sprite shader is unlit; in a lit 2D renderer setup, use Shader Graph's Sprite Lit target with the same lerp instead.

## Hit flash, 3D

### Three.js (WebGLRenderer, patching a standard material)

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

Each enemy needs its own material clone (or per-instance attributes with `InstancedMesh`) for independent flashes. Shader chunk names change between versions occasionally; if `onBeforeCompile` stops matching, check the installed version's chunk list. For WebGPURenderer, use TSL instead: `material.colorNode = mix(texture(map), color(flashColor), uniform(0))` with `MeshStandardNodeMaterial`.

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

Set per instance: `mesh_instance.set_instance_shader_parameter("flash_amount", v)`.

## Outlines

| Method | Good for | Cost |
|---|---|---|
| Inverted hull (second pass, back faces, vertices pushed along normals) | toon characters, props | one extra draw per object; breaks on hard edges without smoothed normals |
| Screen-space (depth and normal edge detection in post) | whole-scene ink look | one full-screen pass; resolution-scaled width |
| Sprite outline (sample neighbours' alpha) | 2D sprites, pickups highlight | per sprite; width in texels |

Godot sprite outline (1 texel, pixel-art friendly):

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

The sprite needs 1 px of transparent padding around it, or the outline is cut at the cell edge. With atlases, `TEXTURE_PIXEL_SIZE` refers to the whole atlas texture, which is what you want for neighbour sampling.

## Toon ramp (3D)

Godot: `diffuse_mode = DIFFUSE_TOON` on `StandardMaterial3D` gives a hard terminator; for a stylized 3-band ramp, a `spatial` shader with a `light()` function:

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

Three.js: `MeshToonMaterial` with a nearest-filtered gradient map (see the 3D skill's materials recipe). Unity URP: Shader Graph with a custom function reading the main light (`GetMainLight()`), stepped with a ramp texture.

## Pixelate and CRT (post-processing)

Pixelation for 3D-rendered pixel art: render to a low-resolution target (for example 320x180) with nearest filtering and upscale by a whole number; it is cheaper and cleaner than a pixelate shader. In Godot: a `SubViewport` at the base resolution inside a `SubViewportContainer` with `stretch = true` and `stretch_shrink` set to the scale; or the project stretch settings. In Three.js: `renderer.setPixelRatio(1)` with a small render target and a nearest-filtered full-screen quad.

Scanlines, subtle (Godot `canvas_item` on a full-screen `ColorRect` with `hint_screen_texture`):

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

Keep the strength low; scanlines over small text hurt legibility. Tie `line_strength` to `fxQuality` and to a settings toggle.
