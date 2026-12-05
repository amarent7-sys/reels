# Legal-series video kit (Supreme Court Shorts)

Shared look for all Supreme Court Shorts, so they don't copy the tech Shorts.

- Background: navy with a soft glow, faint ruled lines, two pillars at the edges, and slowly rising gold dust. No starfield or warp.
- Palette (in engine.py): ivory text, gold accents, maroon for rejected/struck-down items, teal for allowed/upheld. Old names still work: CYAN/GOLD are gold, MAG is maroon, RED is stamp red, GREEN is teal, WHITE is ivory.
- Fonts: each folder needs fonts/Display.ttf, Black.ttf, Bold.ttf, Semi.ttf, Caption.ttf, Mono.ttf. Use fonts-en/ or fonts-hi/ as given. Hindi uses Noto Serif Devanagari Black for headings and Noto Sans Devanagari for small text and captions; both include Latin glyphs.
- Captions: sentence case. The spoken word gets a gold box with navy text.
- Header: series pill with a scales icon. Set `engine.CITE = "2026 INSC 1306"` in scenes.py for the citation chip.
- Transition: a 0.25 s gold wipe.
- Build: put scripts.py (LANG, V1), scenes.py (V1S, V2S), v1_segs.json and v1_voice.wav in a folder with these files, then run `python3 mk.py <folder> <out.mp4>`. tts.py makes the segs and wav with Kokoro.
- example_scenes_tet.py is the TET video's scenes. Its L()/T label dict shows how one scenes file serves both languages.

## Updates (DDA thread, 5 Dec 2026)
- Series name is now pure Hindi: "सर्वोच्च न्यायालय के फ़ैसले" (header pill and end card).
- Every Short opens with the series intro scene (intro.py): about 1.5 s of scales + "सर्वोच्च न्यायालय के फ़ैसले", spoken by the voice. It sets this series apart from Ankit's other series (e.g. the Constitution series).
- Hindi voice rule: pure Hindi with no English words or Latin letters; numbers spoken as Hindi words. tts.py in ../dda-source/ applies phoneme fixes (PHFIX), e.g. पेंशन → pˈɛnʃən (Kokoro otherwise says "peasant").
