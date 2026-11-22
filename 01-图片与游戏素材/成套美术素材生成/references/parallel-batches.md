# Parallel Asset Batches

Read this reference only when the user explicitly asks for subagents, parallel asset work, or faster parallel generation.

## Before Spawning

1. Create the full asset manifest with stable `id`, `target_path`, `raw_path`, `dimensions`, `format`, `transparent`, `alpha_strategy`, and optional `key_color` fields.
2. Split assets into independent batches with no overlapping output paths. Good batches are `backgrounds`, `characters`, `ui`, `items`, `tiles`, and `effects`.
   - Composite illustrations (event CGs, key art) that declare `references` are not independent. Run the `backgrounds` and `characters` batches first and accept them, then run the CG batch with the accepted portrait and background images attached as references. Never parallelize a CG batch with the assets it references.
   - Within the `characters` batch, generate each character's front-facing standard portrait first and accept it before that character's other variants; each variant references the standard portrait, so it is not independent of it.
3. Freeze the shared `style_anchor`, transparency strategy, and key-color rules. Subagents may not invent a new global style or change `alpha_strategy`.
4. Create one batch report path per subagent, such as `assets/generated-art/reports/backgrounds.json`.

## Subagent Rules

- Spawn 2-4 subagents for typical game prototypes. Do not spawn more subagents than independent batches.
- Give each subagent only its assigned asset IDs, prompts, dimensions, `raw_path`, and `target_path`.
- Instruct subagents not to edit app/game code and not to rewrite the master manifest.
- Allow each subagent to generate, inspect, post-process, and write only its assigned image files plus its batch report.
- Require each subagent to return accepted assets, rejected/regenerated assets, exact output paths, commands run, and remaining issues.
- Wait for all subagents, then run one main-thread `artasset.mjs check` against the master manifest.

## Prompt Shape

```text
Use $assetelier for this isolated asset batch only.

Batch: [backgrounds|characters|ui|tiles|effects]
Shared style anchor: [copy exact style_anchor]
Assigned assets:
- [id], raw: [raw_path], target: [target_path], dimensions: [WxH], format: png, transparent: [true|false], alpha_strategy: [opaque|hard-cutout|soft-ui|native-ui|semantic-edit], key_color: [#00ff00|#ff00ff|none], prompt: [exact prompt]

Rules:
- Only create or modify files for the assigned raw paths, target paths, and this batch report: [report path].
- Do not edit the master manifest or application code.
- For `hard-cutout` assets, generate on the specified flat key-color background, not real transparency, and forbid checkerboard previews.
- For `soft-ui` assets, do not render glows or semi-transparent edges on a key-color background unless no better option exists; prefer code-native opacity/glow, hard-alpha UI plates, or semantic image editing, then verify by compositing in-game.
- Generate each character's front-facing standard portrait before its other variants, and reference that accepted standard portrait when generating the variants; change only expression, pose, angle, or stated wardrobe.
- For composite assets with `references`, attach each referenced asset's accepted image to the image tool: keep characters on-model (face, hair, outfit, colors) and keep reused backgrounds continuous (layout, architecture, palette). Do not redraw a referenced character or background from text alone.
- After each accepted generation, immediately copy the returned image file to its assigned raw path before generating the next image. Do not map files later by newest filename order.
- Use `node [path-to-artasset.mjs] process ...` for resize, trim, simple key-color removal, and PNG output.
- Inspect results visually when possible.
- Write [report path] with accepted assets, failed assets, image-tool source paths, raw paths, target paths, processing commands, composited screenshot paths when used, and notes.
- Return a concise summary only after the batch is complete.
```

After all subagents finish:

```bash
node [path-to-artasset.mjs] check assets/generated-art/asset-manifest.json --root . --report-md assets/generated-art/asset-report.md
```

Regenerate or repair only assets that fail manifest or visual QA. Integrate assets into the app in the main thread. Do not let subagents create one-off cleanup scripts for visual matte issues; require them to report the issue and either regenerate with a better prompt or leave it for the main agent.
