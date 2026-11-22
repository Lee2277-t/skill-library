# CLI Reference

Read this reference when using or debugging `artasset.mjs`.

## Stable Project Copy

Prefer a project-local copy for any workflow that will run more than one command:

```bash
mkdir -p scripts
cp [skill-dir]/scripts/artasset.mjs scripts/artasset.mjs
chmod +x scripts/artasset.mjs
node scripts/artasset.mjs --help
```

Resolve `[skill-dir]` from the loaded skill path. Do not hard-code a plugin cache version such as `0.1.0`, because local plugin reinstalls add cachebuster versions.

If a cached path fails, locate the current CLI:

```bash
ARTASSET_CLI="$(find "$HOME/.codex/plugins/cache" -path '*/assetelier/*/skills/assetelier/scripts/artasset.mjs' -print | sort | tail -1)"
node "$ARTASSET_CLI" --help
```

## Process

Use `process` to trim, resize, pad, and remove flat backgrounds:

```bash
node scripts/artasset.mjs process input.png output.png --size 512x512 --fit contain --trim-alpha
node scripts/artasset.mjs process input.png output.png --remove-bg-color "#00ff00" --bg-threshold 36 --trim-alpha
node scripts/artasset.mjs process input.png output.png --auto-key --size 900x1400 --fit contain
node scripts/artasset.mjs process input.png output.png --auto-key --key-global
node scripts/artasset.mjs process input.png output.webp --size 1024x576 --fit cover --format webp --webp-quality 86
```

Background removal options:

- `--remove-bg-color "#rrggbb" [--bg-threshold N]`: key out a specific color. Default `--bg-threshold` is `32`. Generated greens are often not exactly `#00ff00`, so confirm the real color first (see Key Color Detection).
- `--auto-key [--key-border N] [--bg-threshold N]`: sample the image border, detect the actual background color, and key it with an auto-derived tolerance (override with `--bg-threshold`). Use this instead of assuming `#00ff00`.
- `--remove-corner-bg`: infer the background from the image corners (legacy single-corner sampler).
- `--key-global`: remove every matching pixel, including key-color pockets enclosed by the subject (for example green trapped between hair strands). Edge-connected flood fill is the default; only add `--key-global` when the background is flat and the subject contains no key color, because it also deletes matching pixels inside the subject.

Supported built-in image IO is PNG. WebP output requires `cwebp` on `PATH`.

## Key Color Detection

Generated chroma backgrounds are frequently a non-standard green (for example `#6af337`), not exactly `#00ff00`. Keying with the wrong color silently removes nothing. Detect the real color before keying:

```bash
node scripts/artasset.mjs key-scan input.png
```

`key-scan` samples the border ring and reports:

- `key_color`: the detected background color; record this as the manifest `key_color`.
- `suggested_tolerance`: a tolerance derived from the background's color spread; record this as `key_tolerance`.
- `background_spread`: how much the background varies (higher means a noisier or gradient background).
- `coverage`: fraction of the image within tolerance of the detected color. Low coverage adds a `note` and means no flat chroma background was found.

Then either run `process --auto-key` (one step) or `process --remove-bg-color <detected> --bg-threshold <suggested>`.

## Check

Use `check` to validate a manifest:

```bash
node scripts/artasset.mjs check assets/generated-art/asset-manifest.json --root . --report-md assets/generated-art/asset-report.md
```

Checks include:

- file existence
- dimensions
- extension/format
- `max_bytes`
- alpha presence for transparent PNGs
- `raw_path` source traceability
- `alpha_strategy` validity
- visible key-color remnants when `key_color` is present
- `key_color` drift: when an asset has `key_color` and a readable PNG `raw_path`, `check` samples the raw background and warns if the recorded `key_color` is far from it. This catches a wrong key color that silently removed nothing (the target then has no visible key pixels and would otherwise pass).

When a transparent manifest entry includes `key_color`, `check` reports:

- `visible_key_pixels`: must be `0` for accepted key-color cutouts.
- `transparent_key_pixels`: may be non-zero because alpha-zero pixels can retain arbitrary RGB values without appearing in game.
- `detected_raw_key_color`: the background color sampled from `raw_path`, for comparison against the recorded `key_color`.

When `alpha_strategy` is `soft-ui` and `key_color` is also present, `check` warns because green-screen removal is not enough proof for soft transparency quality.

## Spritesheet

Use `spritesheet` for repeated frames or tiles:

```bash
node scripts/artasset.mjs spritesheet frames/*.png --output assets/generated-art/hero_sheet.png --metadata assets/generated-art/hero_sheet.json --tile-size 256x256 --columns 4
```

## Boundary

The CLI is deterministic post-processing, not an art-quality matte engine. `--key-global` clears enclosed key-color pockets, but green spill and antialias halos on hair or fabric edges are mixed intermediate colors, not flat key pixels: raising tolerance to chase them eats the subject. Treat spill and halos as a regenerate-on-flat-key or `semantic-edit` problem, not a tolerance problem. Do not expand local scripts ad hoc for green spill, antialias halos, semantic cleanup, anatomy repair, style repair, or aesthetic decisions unless the user explicitly asks for tool development.
