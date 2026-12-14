# Idea — lock-the-character-formula

Gate: entry.txt 1–1000 characters.
Judge weighs, in order: (1) reusable formula keeping character + voice +
quality, (2) character consistency (reference sheet, identity anchors,
seed/reference/LoRA, wardrobe/prop/background, transitions), (3) sound
(voice profile, dialogue timing, lip-sync, ambience/music/SFX cued to
action), (4) visual quality (upscale, interpolation, artifact/flicker fixes,
export settings), (5) reusability/clarity (shot template with negative
prompt, troubleshooting checklist, no guessing).

## Candidates

1. Draft (141 chars): "Make a character reference sheet, reuse the same seed
   and reference image every shot, keep the outfit and voice fixed, and
   upscale at export."
   On-topic but drops sound detail, shot template, QC and troubleshooting.
2. Alt (86 chars): "Keep one character sheet, reuse seed and outfit, same
   voice, upscale and export 1080p." Even thinner.
3. Long draft (1085 chars, then 1038): full five-step version; over the
   1000-char gate, trimmed by compressing phrasing (not dropping criteria)
   to the final.
4. Final (984 chars): numbered LOCK/SHOT/CONTINUITY/SOUND/FINISH + FIX
   checklist. Covers anchors (face/eyes, hair, outfit, palette hex,
   proportions, prop), sheet views/expressions, shot template with negative
   prompt, seed + reference/LoRA at fixed strength, wardrobe/prop/bg plates,
   end-frame=start-frame transitions, locked voice profile + TTS seed,
   dialogue-first lip-sync with ≤4s lines, ducked music/SFX on beats,
   denoise/deflicker/inpaint, 2x upscale, 24fps interpolation, 1080p H.264,
   -14 LUFS, and three symptom→fix rules. Single paragraph.

## Final text

1) LOCK: Sheet (front/side/back, 6 expressions, poses) for your original hero; anchors verbatim every prompt: face/eyes, hair, outfit, palette hex, proportions, prop. 2) SHOT: '[anchors], [action/expression], [setting], [camera: size+move], [lighting], [style: flat 2D, clean line] --neg extra fingers, morphing face, outfit/color change, text, watermark.' 3) CONTINUITY: same seed; attach sheet as reference (LoRA/adapter if supported, fixed strength); reuse wardrobe/prop/bg plates; end frame of shot N = start of N+1; match eyeline/screen direction. 4) SOUND: lock voice profile (age, timbre, accent, pace; same TTS voice+seed); dialogue first, animate to it, lip-sync visemes, lines ≤4s; low ambience, music ducked under speech, SFX on action beats. 5) FINISH: denoise, deflicker, inpaint drifting face/hands, upscale 2x, interpolate 24fps, export 1080p H.264, -14 LUFS. FIX: drift→raise reference strength/lower motion; flicker→deflicker+lock seed; bad lips→shorten/re-time line.
