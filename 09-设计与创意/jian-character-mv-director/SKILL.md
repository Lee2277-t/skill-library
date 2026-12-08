---
name: jian-character-mv-director
description: Plan and critique original character-song MVs for the Jian desktop-pet project, including high-concept story validation, melody and songwriting systems, shot grammar, camera movement, local production, and QA. Use when developing or revising a Jian or 小缄 original song, treatment, storyboard, visual concept, or MV production plan. Do not use for generic video editing, paid generation, or licensing advice.
when-not-to-use: 不用于通用视频剪辑、付费生成或版权授权咨询；不复制参考作品
---

# Jian Character MV Director

Design a character MV that can survive as a song, a story, and a film. A beautiful image or a clever interaction rule is not enough. The work must have a clear dramatic change, a memorable musical identity, and a visual system that can be executed.

## Non-negotiables

- Preserve the character contract: 缄 and 小缄 are the established white-haired nun and Q-version forms. Keep the black veil, white coif, forehead belt and silver buckle, indigo five-petal flower, silver chain with black diamond pendant, and folded or neck-covering hand gesture.
- Lock one main visual engine, one sonic signature, one emotional turn, and one final image before expanding to shots.
- A high-concept rule must pass the causal contract in `references/story-and-treatment.md`. If the story still works after removing the rule, the rule is decoration.
- A camera move needs a viewing purpose. Do not use an orbit, whip pan, zoom, flash, or slow motion as a substitute for a story decision.
- A repeated motif must change meaning. Do not repeat a chorus, image, or gesture without a new consequence, relationship, or decision.
- Do not copy a reference melody, lyric, shot sequence, character design, palette, or scene. Extract mechanisms only.
- Default to local production. Do not introduce a paid API, external renderer, or account-gated service unless the user explicitly authorizes it.
- Do not make the user the antagonist or use the character to guilt-trip the user. The user and the character must face a shared problem or an internal conflict; the user's presence must not be framed as what suppresses the character.

## Workflow

1. Lock the creative contract: audience, platform, duration, aspect ratio, language, release status, and whether the two forms are one character or two independent roles.
2. Run the story engine and high-concept rule test before writing shots. Read `references/story-and-treatment.md`.
3. Build the song engine: voice ranges, harmonic motion, motif, section jobs, prosody, hook, and final payoff. Read `references/music-and-melody.md`.
4. Build the visual engine: one world rule, one recurring object, one color accent, one transformation, and one final image. Read `references/shot-and-camera.md`.
5. Convert the treatment into shot cards. Every shot records its audience task, lyric or sound event, visual action, lens, camera path, focus, continuity, transition, and ending state.
6. Validate a 15-second motif, a 30-second scene, a 30-second animatic, and a 10-shot art/continuity pilot before full production. Read `references/production-and-qa.md`.
7. Produce locally with Blender, ComfyUI, Real-ESRGAN, Python, and ffmpeg only within the user's authorized scope.

## High-Concept Rule Contract

Before accepting a rule such as "the world freezes when the mouse moves," answer all of these:

1. Cause: why does the rule exist in this world?
2. Control: who or what can trigger it?
3. Scope: what freezes, what keeps moving, and why?
4. Cost: what is lost or risked when the rule fires?
5. Exception: why can the second voice or another object act inside the frozen state?
6. Stakes: what changes if the rule is never broken?
7. Choice: what decision does the rule force the character or user to make?
8. Payoff: how does the ending change or complete the rule?

If any answer is missing, do not write the full treatment. Repair the rule or discard it. A visual trick that only creates spectacle is not a story.

## Output Contract

For a full project, produce these artifacts in order:

- `DIRECTOR_PLAN`: audience experience, story engine, rule contract, emotional turn, and final image.
- `MV_STRUCTURE`: song sections, vocal assignment, sound-image relation, and recurring motif.
- `SHOT_CARDS`: one row per shot with time, lyric or sound event, audience task, visual, lens, camera path, focus, continuity, transition, and ending state.
- `STYLE_BIBLE`: character invariants, palette, materials, lighting, optical character, and prohibited drift.
- `CONTINUITY_LOCK`: space, light direction, object state, character state, and screen direction.
- `PRODUCTION_PLAN`: local tools, render units, audio plan, QA gates, and deliverables.

For a critique, lead with the earliest failed layer: story rule, character motivation, song structure, visual system, shot grammar, production, or QA. Do not polish downstream symptoms while the premise is broken.

## Reference Routing

- Story, character, rule validity, and anti-cliché checks: `references/story-and-treatment.md`.
- Melody, harmony, prosody, song form, hooks, and vocal staging: `references/music-and-melody.md`.
- Viewing order, lenses, camera movement, match cuts, and shot cards: `references/shot-and-camera.md`.
- Local production, file contracts, render pipeline, and QA gates: `references/production-and-qa.md`.
- Books, interviews, skill repositories, licenses, and source boundaries: `references/reference-notes.md`.

## Stop Conditions

- Stop before shot expansion if the high-concept rule has no cause, scope, stakes, exception, or payoff.
- Stop before full song production if the 30-second chorus does not create a memorable hook and a clear emotional turn.
- Stop before full art production if the 10-shot pilot drifts on face, hairline, veil, fingers, flower, buckle, pendant, or palette.
- Stop before public release if the voice model, song rights, or character-use scope is not approved.

## 验收

- [ ] The high-concept rule answers all eight contract questions (cause, control, scope, cost, exception, stakes, choice, payoff); if any is missing, no treatment is delivered.
- [ ] The 30-second motif/chorus has one memorable hook and one clear emotional turn, with a timestamped audio or animatic reference.
- [ ] The 10-shot pilot holds face, hairline, veil, fingers, flower, buckle, pendant, and palette; drift is listed per shot.
- [ ] Every shot card carries time, lyric/sound event, audience task, visual action, lens, camera path, focus, continuity, transition, and ending state.
- [ ] All six artifacts (DIRECTOR_PLAN, MV_STRUCTURE, SHOT_CARDS, STYLE_BIBLE, CONTINUITY_LOCK, PRODUCTION_PLAN) exist as named deliverables, and no paid API or external renderer was used without explicit authorization.

