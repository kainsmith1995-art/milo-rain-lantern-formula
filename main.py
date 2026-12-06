from pathlib import Path

FORMULA = """MILO RAIN-LANTERN FORMULA (repeatable)
1) Character lock: in Midjourney/SDXL make a sheet (front, 3/4, profile, expressions) for “small orange tabby, big green eyes, blue knitted scarf”; approve one reference PNG. Use Runway Gen-3 image-to-video with that PNG, seed 271828, 9:16, 1080x1920, 24fps, 5s, motion 3/10, camera locked; never rewrite the description or seed. Prompt template: [same Milo sheet + reference + seed] + [action] + [place/light] + “Pixar-style 3D, soft warm lighting, smooth natural motion, no redesign”.
2) Workflow: generate the sheet; lock the reference; generate each shot; reject drift; extend only from the last frame; assemble in DaVinci Resolve; mix in Audacity; export H.264, 1080x1920, 24fps.
3) Sound lock: ElevenLabs voice “Milo-Warm-01” (same model, voice, stability 0.65, similarity 0.80); one consistent meow recording. Build a named “RainLantern-SFX” bed (soft rain -24dB, sparkle chimes -30dB), and “RainLantern-Piano” at -28dB; keep stems and loudness -14 LUFS.
Scenes: S1 use the template + “Milo walks alone through gentle rain, lantern unlit”; S2 + “same Milo lights the paper lantern; warm gold glow turns rain to sparkles”; S3 + “same Milo shares the light with friends under one big umbrella”. Carry the approved last frame, sheet, reference, seed, voice, SFX bed, piano stem, palette and settings into the next scene; continuity-check silhouette, scarf, eye color, ambience and mix before export."""

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(FORMULA, encoding="utf-8")
