from pathlib import Path

FORMULA = """MILO RAIN-LANTERN FORMULA
Character: In SDXL create and approve a sheet (front/3-4/profile) for “small orange tabby, big green eyes, blue knitted scarf” plus one reference PNG. Runway Gen-3 image-to-video always receives it and fixed seed 271828: 9:16, 1080x1920, 24fps, 5s, motion 3/10, locked camera. Template: [same sheet+reference+seed] + [action] + [place/light] + “Pixar-style 3D, soft warm lighting, smooth motion, no redesign”.
Workflow: make sheet; lock reference; generate shots; reject drift; extend from last frame; assemble in DaVinci Resolve; mix Audacity; export H.264, 1080x1920, 24fps.
Sound: ElevenLabs “Milo-Warm-01”, stability .65, similarity .80, and one recorded meow. Preserve named RainLantern-SFX (soft rain -24dB, sparkle chimes -30dB) and RainLantern-Piano -28dB stems at -14 LUFS.
Apply template: S1 “Milo walks alone through gentle rain, lantern unlit”; S2 “same Milo lights the lantern; gold glow turns rain to sparkles”; S3 “same Milo shares light with friends under one umbrella”. Carry sheet, reference, seed, last frame, voice, beds, palette and settings forward; check silhouette, scarf, eyes, ambience and mix."""

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(FORMULA, encoding="utf-8")
