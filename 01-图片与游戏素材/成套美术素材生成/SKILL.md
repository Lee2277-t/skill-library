---
name: assetelier
description: Plan, generate, verify, post-process, and integrate bitmap art assets for games and asset-heavy apps. Use when Codex needs sprites, tilesets, backgrounds, textures, UI art, icons, illustrations, transparent cutouts, style-consistent generated assets, asset manifests, image QA, or local image post-processing for project art.
when-not-to-use: 不用于矢量或程序化素材、高端抠图修型，也不扩展本地脚本做工具开发
---

# Assetelier

Use this skill to make project art a first-class implementation dependency. Prefer real generated bitmap assets for visual surfaces; do not substitute SVG, CSS gradients, or decorative code art unless the project explicitly needs vector or procedural assets.

V1 is built-in-tool-first. Use the image generation or image editing tool available in the current Codex session. Do not require `OPENAI_API_KEY`, OpenAI API scripts, MCP servers, Python, or external hosted services. If no image generation tool is available, stop and state that new raster assets cannot be generated in this session, then still provide the asset plan and prompts.

The local Node CLI is a deterministic utility, not an art-quality matte engine. Use it for repeatable resizing, padding, PNG/WebP export, simple flat-key removal, spritesheets, and manifest checks. Do not expand local scripts ad hoc to solve visual problems unless the user explicitly asks for tool development.

## Core Workflow

1. Inspect the project before planning. Find asset folders, naming conventions, sprite dimensions, UI scale, engine imports, and current visual style. If no convention is obvious, put generated outputs under `assets/generated-art/`.
2. Copy the bundled CLI into the project when the project is writable: `mkdir -p scripts && cp [skill-dir]/scripts/artasset.mjs scripts/artasset.mjs && chmod +x scripts/artasset.mjs`. Use `node scripts/artasset.mjs ...` after that.
3. Create or update an asset manifest before generation. Include stable `id`, `target_path`, `raw_path`, `dimensions`, `format`, `transparent`, `alpha_strategy`, and `prompt` fields when known. Read `references/manifest.md` before writing a new manifest or batch report.
4. Define one shared style anchor. Include medium, projection/camera, line treatment, lighting, palette, material language, level of detail, outline rules, and forbidden artifacts. Reuse it in every prompt.
5. Generate assets in dependency order, in small batches. Generate each character's front-facing standard portrait before its other variants, and generate backgrounds and character portraits before any composite illustration (event CG, key art, scene art) that reuses them. Keep related assets together. Ask for exact aspect, framing, isolation, and no unwanted text unless text is required.
6. Immediately copy each accepted generated image to its manifest `raw_path`, then process from `raw_path` to `target_path`. Do not infer identities later from generated-image timestamps or newest filenames.
7. Post-process only when dimensions, alpha, padding, spritesheets, or manifest QA must be deterministic. Keep art-quality decisions in the agent workflow.
8. Visually inspect before integration. Reject assets that miss art direction, have broken anatomy, contain unintended text, crop important subjects, lack required transparency, or do not read at in-game scale.
9. Integrate using the project pattern. Add imports, metadata, preload lists, CSS references, engine resource paths, or manifest references only as needed.

## Reference Map

Read only the reference needed for the current branch:

- `references/manifest.md`: manifest fields, `raw_path` handoff discipline, source traceability, and batch report shape.
- `references/transparency.md`: `alpha_strategy`, hard cutouts, soft UI transparency, key-color prompts, transparent-pixel RGB, and matte boundaries.
- `references/parallel-batches.md`: subagent batch planning, prompt template, and merge rules. Read only when the user asks for subagents or parallel asset work.
- `references/cli.md`: stable CLI copy, processing commands, manifest checks, spritesheets, and cache-path handling.

## Prompt Pattern

For each asset, build prompts with this shape:

```text
Draw [asset id and kind] for [usage].
Style anchor: [shared style anchor].
Composition: [camera/projection/framing/pose/tile rules].
Technical output: [dimensions/aspect], [background or transparency strategy], [file intent].
References: [attached reference images and what to preserve from each — character design, background continuity]; omit if none.
Constraints: no watermark, no accidental text, clean silhouette, readable at [target size].
```

Use direct verbs such as `draw`, `render`, or `edit`. For revisions, say exactly what to preserve and what to change.

## Character Portrait Variants

Keep one character consistent across all of their portraits — expressions, poses, angles, and outfit changes.

- Generate the front-facing standard portrait first: neutral expression, canonical outfit, full silhouette in frame. This is the character's reference sheet.
- Accept the standard portrait before generating any other variant of the same character.
- For every other variant, attach the accepted standard portrait as a reference image and instruct the tool to keep the same face, hairstyle, proportions, outfit, and colors; change only the expression, pose, angle, or stated wardrobe difference. Do not redraw the character from text alone.
- Declare the dependency in the manifest: each variant lists the standard portrait in `references` with `role: "character"` (see `references/manifest.md`).

## Reference-Driven Composite Art

Composite illustrations — event CGs, key art, cutscene and scene art — must stay consistent with the characters and backgrounds the project already uses. Generate them after their parts exist, and feed those parts back into the image tool as reference images instead of redrawing them from text.

- Order: generate shared backgrounds and character portraits first. A composite asset is blocked until every asset it references is `accepted`.
- Declare dependencies in the manifest with a `references` array (see `references/manifest.md`).
- Character in the CG: attach that character's accepted portrait as a reference image and instruct the tool to preserve the character's design — face, hairstyle, outfit, and colors. Do not regenerate the character from the text prompt alone.
- Background continuation: when a CG reuses or extends an existing location (same room, new camera angle, time of day, or weather), attach that background as a reference image and instruct the tool to keep the layout, architecture, and palette continuous.
- Attach the accepted `target_path` image, never a rejected draft. If a referenced asset is not accepted yet, finish it before generating the CG.
- Name each attached reference by role in the prompt, e.g. "reference 1 = character Aoi (keep her design); reference 2 = classroom background (continue this scene)".
- If the available image tool cannot accept reference images, fall back to image editing on the referenced assets, or state the limitation and pin identity with an explicit textual description copied from the referenced asset's prompt.

## Transparency

Do not assume a generated PNG has real transparency because the prompt says `transparent background`. Many generated files are RGB images or contain baked checkerboard previews.

Set `alpha_strategy` in the manifest:

- `opaque`: no transparency required.
- `hard-cutout`: characters, props, stickers, icons, sprites, and other hard or moderately antialiased subject edges.
- `soft-ui`: translucent panels, glass, glow, blurred edges, soft shadows, or UI textures whose edges depend on partial alpha.
- `native-ui`: build transparency, shadows, and glow in CSS/canvas/game-engine UI instead of baking them into a bitmap.
- `semantic-edit`: use the current image editing tool because simple keying is not sufficient.

Generated chroma backgrounds are rarely exactly `#00ff00`. Before keying a `hard-cutout`, detect the real background color with `artasset.mjs key-scan` (or `process --auto-key`) and record it as the manifest `key_color`; never assume `#00ff00`, or removal can silently key out nothing.

Read `references/transparency.md` before generating or repairing any transparent asset.

## Tool Boundary

Use the Node CLI for:

- Normalizing size, padding, and PNG/WebP output.
- Detecting the real chroma key color (`key-scan` / `--auto-key`) and removing flat key backgrounds, edge-connected by default or globally with `--key-global` when the subject contains no key color.
- Building spritesheets.
- Checking manifest paths, dimensions, formats, file size budgets, alpha presence, visible key-color remnants, and raw source traceability.

Do not rely on the Node CLI for hair, fur, smoke, glass, motion blur, translucent fabric, soft shadow matting, green spill repair, aesthetic judgment, anatomy repair, style repair, or malformed detail repair. If the boundary is reached, regenerate, switch key color, use image editing, or mark the asset for manual art review.

## Acceptance Checklist

- Every generated asset has a manifest entry, `raw_path`, and stable `target_path`.
- Every accepted source image is copied to `raw_path` immediately and can be traced from the batch report.
- Files exist at the paths used by the app or game.
- Dimensions match the manifest or consuming engine's expected size.
- Required transparent assets have real alpha and clean edges.
- Key-color cutouts record the real detected `key_color` (not an assumed `#00ff00`), have `visible_key_pixels: 0`, and raise no `key_color` drift warning in `check`; ignore non-zero `transparent_key_pixels` unless they appear in a composited screenshot.
- `soft-ui` assets are verified by composited screenshot or implemented as `native-ui` for translucency, blur, shadow, and glow.
- Sprites, tiles, UI, and backgrounds share the same style anchor.
- Every composite illustration (CG/key art) was generated with its referenced character portraits and backgrounds attached; characters stay on-model and reused backgrounds stay continuous.
- UI art remains readable at final screen scale and does not include unwanted text.
- The final response names any assets that still need manual art direction review.
