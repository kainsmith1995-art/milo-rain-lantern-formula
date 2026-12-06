from pathlib import Path

FORMULA = """RAIN-LANTERN SHOT-LEDGER FORMULA
Lock: SDXL creates a character sheet for “small orange tabby, green eyes, blue knitted scarf”; save reference PNG M1. Runway Gen-3 image-to-video uses M1 and seed 271828 on every shot: 9:16, 1080x1920, 24fps, 5s, motion 3/10, fixed camera. Prompt = “Milo sheet M1, seed 271828” + [beat] + [location/light] + “Pixar-style 3D, warm light, smooth motion, no redesign”.
Pipeline: approve M1; generate S1; freeze its final frame; use that frame plus M1 for S2; repeat for S3; reject any changed scarf/eyes/silhouette; edit in Resolve and export H.264 1080x1920/24fps.
Audio lock: ElevenLabs Milo-Warm-01 (stability .65, similarity .80); one meow. Reuse RainLantern-SFX (rain -24dB, chimes -30dB) and RainLantern-Piano -28dB; stems master -14 LUFS.
Ledger prompts: S1 “Milo walks in rain, lantern dark”; S2 “Milo lights lantern, gold sparkles replace raindrops”; S3 “Milo shares light with friends beneath one umbrella”. Before delivery tick M1, seed, frame handoff, voice, beds, palette, smooth motion and mix on every scene."""

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(FORMULA, encoding="utf-8")
