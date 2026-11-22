# Manifest And Handoff

Read this reference before creating or updating an asset manifest, copying generated files into the project, or coordinating batch reports.

## Contents

- Manifest Fields
- File Handoff
- Batch Report Shape
- Minimal Manifest Example

## Manifest Fields

Use JSON with a top-level `assets` array. Include these fields when known:

- `id`: stable asset identifier used in prompts, reports, and code review.
- `kind`: `background`, `character_portrait`, `sprite`, `tileset`, `ui_texture`, `icon`, `effect`, `key_art`, or a project-specific kind.
- `usage`: where the asset is consumed.
- `target_path`: final processed file used by the app or game.
- `raw_path`: project-local copy of the accepted generated source image.
- `dimensions`: `WIDTHxHEIGHT`.
- `format`: usually `png`; use `webp` only when the project supports it.
- `transparent`: boolean.
- `alpha_strategy`: `opaque`, `hard-cutout`, `soft-ui`, `native-ui`, or `semantic-edit`.
- `key_color`: the actual chroma background color for key-color cutouts. Detect it with `artasset.mjs key-scan` (generated greens are often a non-standard value such as `#6af337`); do not assume `#00ff00`.
- `key_tolerance`: optional manifest-check tolerance, default `48`. Use the `suggested_tolerance` reported by `artasset.mjs key-scan` so it matches the background's actual color spread.
- `key_alpha_threshold`: optional alpha threshold for visible key pixels, default `8`.
- `style_anchor`: use the manifest-level style anchor unless an asset needs a narrow variant.
- `references`: optional array of upstream dependencies fed back into the image tool as reference images. Use for character portrait variants (reference the character's front-facing standard portrait) and for composite art such as event CGs and key art (reference the characters and backgrounds shown). Each entry is `{ "id": <another asset id in this manifest>, "role": "character" | "background" }`. Every referenced asset must reach `accepted` status first; its accepted `target_path` image is then attached to the image generation/editing tool so characters stay on-model and reused backgrounds stay continuous. An asset with `references` must be generated after all of them are accepted.
- `prompt`: exact generation prompt.
- `status`: `planned`, `generated`, `processed`, `accepted`, `needs-regeneration`, or `needs-review`.
- `notes`: short QA or integration notes.

## File Handoff

Image tools often save files under opaque generated filenames. Do not rely on directory sort order, timestamps, or memory to map generated files to manifest assets.

For each generated image:

1. Inspect or identify the returned file immediately.
2. Copy it to the asset's `raw_path` before requesting another image for the same batch.
3. Process from `raw_path` to `target_path`.
4. Record `source_path`, `raw_path`, `target_path`, processing command, and acceptance notes in the batch report or manifest notes.

Keep raw files project-local so another agent can reproduce processing without searching `~/.codex/generated_images/`.

## Batch Report Shape

Write batch reports under a project path such as `assets/generated-art/reports/characters.json`.

Use this shape:

```json
{
  "batch": "characters",
  "assets": [
    {
      "id": "char_aoi_neutral",
      "source_path": "/Users/name/.codex/generated_images/.../image.png",
      "raw_path": "assets/generated-art/raw/char_aoi_neutral.key.png",
      "target_path": "assets/generated-art/char_aoi_neutral.png",
      "commands": [
        "node scripts/artasset.mjs process assets/generated-art/raw/char_aoi_neutral.key.png assets/generated-art/char_aoi_neutral.png --remove-bg-color \"#00ff00\" --size 900x1200 --fit contain"
      ],
      "status": "accepted",
      "notes": ""
    }
  ]
}
```

## Minimal Manifest Example

```json
{
  "style_anchor": "painted 2D game art, crisp silhouettes, warm key light, teal shadows, limited palette, no text",
  "assets": [
    {
      "id": "hero_idle_01",
      "kind": "sprite",
      "usage": "player idle frame",
      "target_path": "assets/generated-art/hero_idle_01.png",
      "raw_path": "assets/generated-art/raw/hero_idle_01.key.png",
      "dimensions": "512x512",
      "format": "png",
      "transparent": true,
      "alpha_strategy": "hard-cutout",
      "key_color": "#00ff00",
      "key_tolerance": 48,
      "key_alpha_threshold": 8,
      "style_anchor": "use manifest style_anchor",
      "prompt": "Draw the player character idle frame on a perfectly flat solid #00ff00 chroma key background...",
      "status": "planned",
      "notes": ""
    },
    {
      "id": "dialogue_panel",
      "kind": "ui_texture",
      "usage": "visual novel dialogue panel",
      "target_path": "assets/generated-art/dialogue_panel.png",
      "raw_path": "assets/generated-art/raw/dialogue_panel.png",
      "dimensions": "1200x300",
      "format": "png",
      "transparent": true,
      "alpha_strategy": "native-ui",
      "style_anchor": "use manifest style_anchor",
      "prompt": "Draw an opaque decorative dialogue panel texture without baked transparency; code will provide translucency and glow...",
      "status": "planned",
      "notes": "Use CSS or engine UI for opacity, blur, and glow."
    }
  ]
}
```

## Composite Reference Example

A CG (event illustration / key art) reuses an existing character portrait and background. Generate the portrait and background first, accept them, then generate the CG with both attached as reference images.

```json
{
  "style_anchor": "painted 2D visual novel art, soft cel shading, warm key light, limited palette, no text",
  "assets": [
    {
      "id": "char_aoi_neutral",
      "kind": "character_portrait",
      "usage": "Aoi standing portrait, neutral pose",
      "target_path": "assets/generated-art/char_aoi_neutral.png",
      "raw_path": "assets/generated-art/raw/char_aoi_neutral.key.png",
      "dimensions": "900x1400",
      "format": "png",
      "transparent": true,
      "alpha_strategy": "hard-cutout",
      "key_color": "#00ff00",
      "style_anchor": "use manifest style_anchor",
      "prompt": "Draw Aoi standing portrait on a flat solid #00ff00 chroma key background...",
      "status": "planned",
      "notes": ""
    },
    {
      "id": "bg_classroom_day",
      "kind": "background",
      "usage": "classroom scene, daytime",
      "target_path": "assets/generated-art/bg_classroom_day.png",
      "raw_path": "assets/generated-art/raw/bg_classroom_day.png",
      "dimensions": "1920x1080",
      "format": "png",
      "transparent": false,
      "alpha_strategy": "opaque",
      "style_anchor": "use manifest style_anchor",
      "prompt": "Draw an empty classroom interior, daytime, windows on the left...",
      "status": "planned",
      "notes": ""
    },
    {
      "id": "cg_aoi_classroom_sunset",
      "kind": "key_art",
      "usage": "event CG: Aoi in the classroom at sunset",
      "target_path": "assets/generated-art/cg_aoi_classroom_sunset.png",
      "raw_path": "assets/generated-art/raw/cg_aoi_classroom_sunset.png",
      "dimensions": "1920x1080",
      "format": "png",
      "transparent": false,
      "alpha_strategy": "opaque",
      "references": [
        { "id": "char_aoi_neutral", "role": "character" },
        { "id": "bg_classroom_day", "role": "background" }
      ],
      "style_anchor": "use manifest style_anchor",
      "prompt": "Draw an event CG of Aoi standing by the classroom window. Reference 1 = Aoi portrait: keep her face, hairstyle, outfit, and colors. Reference 2 = classroom background: continue this same room and layout, relit for sunset.",
      "status": "planned",
      "notes": "Blocked until char_aoi_neutral and bg_classroom_day are accepted."
    }
  ]
}
```

## Character Variant Example

A non-standard variant references the character's accepted front-facing standard portrait (`char_aoi_neutral` above) to stay on-model. Generate and accept the standard portrait first.

```json
{
  "id": "char_aoi_smile",
  "kind": "character_portrait",
  "usage": "Aoi standing portrait, smiling variant",
  "target_path": "assets/generated-art/char_aoi_smile.png",
  "raw_path": "assets/generated-art/raw/char_aoi_smile.key.png",
  "dimensions": "900x1400",
  "format": "png",
  "transparent": true,
  "alpha_strategy": "hard-cutout",
  "key_color": "#00ff00",
  "references": [
    { "id": "char_aoi_neutral", "role": "character" }
  ],
  "style_anchor": "use manifest style_anchor",
  "prompt": "Draw Aoi on a flat solid #00ff00 chroma key background. Reference 1 = Aoi standard portrait: keep the same face, hairstyle, proportions, outfit, and colors; change only the expression to a warm smile.",
  "status": "planned",
  "notes": "Variant of char_aoi_neutral; blocked until it is accepted."
}
```
