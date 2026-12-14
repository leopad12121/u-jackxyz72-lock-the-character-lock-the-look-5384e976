"""Lock the Character, Lock the Look — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = 'LOCK THE CHARACTER, LOCK THE LOOK — a reusable short-animation formula\n1) CHARACTER SHEET (make once, reuse forever): generate one reference sheet — front, three-quarter, side, back; three expressions (neutral, smile, surprised); full outfit. Write the ANCHOR SENTENCE and paste it verbatim into every prompt: "[Name], [age/build], [face: one identifying feature], [hair: colour, length, style], [outfit: exact garments and colours], [palette: 3 hex colours], [proportions: head-to-body ratio]." Identity = reference sheet; never re-describe from memory.\n2) SHOT TEMPLATE (one action + one camera move per 5-8s shot): "[ANCHOR SENTENCE] + [action] in [location, time of day], [camera: static / slow push-in / pan left], [lighting], [style tag, same every shot]. Negative: no outfit change, no hair change, no extra fingers, no text, no watermark." Lock each shot\'s first frame as a still from the reference sheet, approve it, then animate.\n3) CONTINUITY RULES: same seed family and same reference images for every shot; wardrobe, props and background palette never change mid-story; chain shots by using clip N\'s last frame as clip N+1\'s first frame; end each take held on its final frame to prevent drift; if the tool supports it, train one LoRA/adapter from the sheet and keep its weight fixed.\n4) VOICE LOCK: one voice profile for the whole story — record or clone once: "[age, accent, pitch, pace, one verbal habit]"; generate all dialogue in one session with that profile, one line per shot, timed to the action; never re-cast between scenes.\nRun order: sheet -> anchor sentence -> stills -> animate -> chain -> voice -> assemble. Change the story, never the locks.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
