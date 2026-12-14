# Candidates — Lock the Character, Lock the Look

Gate: reusable AI video formula keeping one character recognisable and voice constant across scenes; reference sheet, shot template, continuity, sound.

1. Prompt-only formula with a long character description repeated per shot. (drifts without references) (100)
2. Reference-sheet-first formula: identity anchors, shot template, seed/continuity rules, voice profile. (complete) (112)
3. LoRA-training workflow only. (not runnable end-to-end by another creator today) (79)
4. Storyboard template with no voice section. (fails constant-voice requirement) (77)
5. Style-guide document, no per-shot template. (not a runnable formula) (68)

Winner: #2 — covers reference sheet, identity anchors, shot template, continuity and voice; matches still-first practice.

Revision (final): LOCK THE CHARACTER, LOCK THE LOOK — a reusable short-animation formula
1) CHARACTER SHEET (make once, reuse forever): generate one reference sheet — front, three-quarter, side, back; three expressions (neutral, smile, surprised); full outfit. Write the ANCHOR SENTENCE and paste it verbatim into every prompt: "[Name], [age/build], [face: one identifying feature], [hair: colour, length, style], [outfit: exact garments and colours], [palette: 3 hex colours], [proportions: head-to-body ratio]." Identity = reference sheet; never re-describe from memory.
2) SHOT TEMPLATE (one action + one camera move per 5-8s shot): "[ANCHOR SENTENCE] + [action] in [location, time of day], [camera: static / slow push-in / pan left], [lighting], [style tag, same every shot]. Negative: no outfit change, no hair change, no extra fingers, no text, no watermark." Lock each shot's first frame as a still from the reference sheet, approve it, then animate.
3) CONTINUITY RULES: same seed family and same reference images for every shot; wardrobe, props and background palette never change mid-story; chain shots by using clip N's last frame as clip N+1's first frame; end each take held on its final frame to prevent drift; if the tool supports it, train one LoRA/adapter from the sheet and keep its weight fixed.
4) VOICE LOCK: one voice profile for the whole story — record or clone once: "[age, accent, pitch, pace, one verbal habit]"; generate all dialogue in one session with that profile, one line per shot, timed to the action; never re-cast between scenes.
Run order: sheet -> anchor sentence -> stills -> animate -> chain -> voice -> assemble. Change the story, never the locks. (1670 chars, 266 words)
