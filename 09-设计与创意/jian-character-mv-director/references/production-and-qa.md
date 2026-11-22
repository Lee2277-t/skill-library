# Production And QA

## Local Stack

- Blender: set construction, Cycles background plates, 2.5D compositing, camera moves, light, depth, and final render.
- ComfyUI: local character missing angles, expressions, mouth states, and key plates.
- Real-ESRGAN Anime: upscale existing character art and approved plates.
- Python: MIDI, score parsing, audio analysis, timeline, subtitles, and asset validation.
- ffmpeg/ffprobe: encode, mux, loudness, frame checks, and platform deliverables.

Do not use a paid API, external renderer, or account-gated service unless the user explicitly authorizes it.

## Visual Production

- Character: 2D soft-cel layers; do not rebuild the character as a 3D model.
- Environment: 3D cathedral or desktop-space geometry with Cycles CPU plates.
- Render backgrounds at 5K or 6K, with depth, mist, emission, shadow, and normal passes when needed.
- Composite character layers at 4K with contact shadow, rim light, reflection, depth of field, bloom, and grain.
- 24fps final; 4K 16:9 master; 1080p B站 version; 9:16 cutdowns.

## Vocal Production

- Use approved GPT-SoVITS profiles.
- Generate TTS per syllable or short phrase.
- Use WORLD or an equivalent vocoder to set target pitch, duration, legato, vibrato, and breath.
- Preserve consonants; stretch vowels, not consonant clusters.
- Render adult and child voices separately; do not rely on constant octave doubling.
- If timbre drifts, use the approved RVC model as a controlled fallback.
- Mix to -14 LUFS and true peak <= -1 dBTP; export stems.

## Gates

1. 15-second motif: the hook is memorable and the two voices are distinguishable.
2. 30-second scene: the story rule is understandable without exposition and has an emotional turn.
3. 30-second animatic: camera paths, continuity, and rule state are readable.
4. 10-shot pilot: character identity, palette, veil, flower, buckle, pendant, fingers, and transparent edges pass.
5. Full film: no black frames, no missing layers, no subtitle occlusion, no unexplained continuity breaks.

## File Contracts

- `DIRECTOR_PLAN.md`: audience, story engine, rule contract, turn, final image.
- `MV_STRUCTURE.json`: song sections, lyric timing, vocal assignment, sound events.
- `SHOT_CARDS.json`: one object per shot with the fields from `shot-and-camera.md`.
- `STYLE_BIBLE.md`: character invariants, palette, materials, lighting, optics.
- `CONTINUITY_LOCK.json`: space, light, cursor, window, character, and object states.
- `shot-plan.json`: render-ready timeline with layers, camera, effects, subtitles, and transitions.

## Stop Conditions

- Stop if the high-concept rule fails the causal contract.
- Stop if the 30-second scene does not create a clear emotional turn.
- Stop if the pilot fails identity or motif consistency.
- Stop if the voice model is not approved.
- Stop before public release if the song, voice, or character-use scope is unresolved.
