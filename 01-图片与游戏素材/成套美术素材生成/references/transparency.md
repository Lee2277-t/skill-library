# Transparency Strategy

Read this reference before generating, repairing, or accepting transparent assets.

## Alpha Strategies

- `opaque`: no transparency required.
- `hard-cutout`: characters, props, stickers, icons, sprites, and other hard or moderately antialiased subject edges.
- `soft-ui`: translucent panels, glass, glow, blurred edges, soft shadows, or UI textures whose edges depend on partial alpha.
- `native-ui`: build transparency, blur, shadows, and glow in CSS/canvas/game-engine UI instead of baking them into a bitmap.
- `semantic-edit`: use the current image editing tool because simple keying is not sufficient.

## Hard Cutouts

For `hard-cutout` assets, prefer a deterministic key-color path:

1. Request a solid chroma-key background: `#00ff00` by default, or `#ff00ff` when the subject contains green.
2. Explicitly forbid checkerboard transparency previews, gradients, shadows cast on the key background, and any background pattern.
3. Avoid the key color in the subject design.
4. Detect the real key color before removing it. Generated backgrounds are rarely exactly `#00ff00`; run `artasset.mjs key-scan raw.png` and use the reported `key_color` and `suggested_tolerance`. Do not assume `#00ff00`, or removal can silently key out nothing.
5. Process with the detected color: `artasset.mjs process raw.png out.png --auto-key` (samples and keys in one step), or `--remove-bg-color <detected> --bg-threshold <suggested>`. Add `--key-global` only when the background is flat and the subject contains no key color, to also clear key-color pockets enclosed by the subject (for example green between hair strands).
6. Record the detected `key_color` and `key_tolerance` in the manifest and run `artasset.mjs check`.
7. Accept only when `visible_key_pixels` is `0`, the `key_color` drift warning is absent, and the composited result looks clean.

Prompt addendum for hard cutouts:

```text
Technical background requirement: place the isolated subject on a perfectly flat solid #00ff00 chroma key background. Do not render real transparency. Do not render a checkerboard transparency preview. Do not add gradients, texture, shadows, glow, reflections, props, scenery, or patterns on the green background. Keep the subject fully inside the frame and not touching the image edges. Avoid green in the subject design so the background can be removed cleanly.
```

Use `#ff00ff` instead of `#00ff00` when the subject must contain green.

## Transparent Pixel RGB

Some image viewers display the RGB values stored in fully transparent pixels. A transparent pixel whose RGB is still `#00ff00` or `#ff00ff` is not an in-game artifact when its alpha is zero.

Use `artasset.mjs check` with manifest `key_color` to distinguish:

- `visible_key_pixels`: key-color pixels with alpha above `key_alpha_threshold`; must be `0`.
- `transparent_key_pixels`: key-color pixels whose alpha is zero or below threshold; may be non-zero.

Do not keep cleaning alpha-zero RGB values unless they appear in a composited screenshot.

## Soft UI

Do not treat key-color removal as the default path for `soft-ui`. Chroma keying cannot recover a soft edge or glow that the image model already blended against a green or magenta background.

Prefer one of these approaches:

1. Build translucent rectangles, blur, shadows, and glow with CSS/canvas/game-engine UI. Use generated bitmap art only for opaque decoration or texture.
2. Generate a hard-alpha UI plate on a key-color background, remove the key, then apply opacity, shadow, and glow in code.
3. Generate an opaque full-rectangle texture designed for the exact in-game background if transparency is not required.
4. Use the current image editing tool for semantic transparency when a bitmap must contain soft alpha.

If a `soft-ui` asset still uses `key_color`, `artasset.mjs check` warns. Treat that warning as a required compositing QA reminder, not as proof that the asset is bad.

## Semantic Editing Boundary

Use the current image editing tool for semantic background removal when the subject needs complex edges such as hair, smoke, glass, motion blur, translucent fabric, or soft shadows. After editing, still verify alpha. If the edit returns RGB or a baked checkerboard, regenerate on a key-color background.

Do not use naive global color deletion unless the whole background is intentionally flat and the subject is guaranteed not to contain the key color. The CLI defaults to edge-connected flood removal so similar colors inside the subject are preserved. When the background is flat and the subject is verified key-color-free, `process --key-global` additionally clears enclosed key-color pockets (such as green between hair strands). Neither mode solves matte spill or antialias halos: those are mixed intermediate colors on partial-alpha edges, so regenerate on a clean flat key or use semantic editing instead of widening the tolerance.
