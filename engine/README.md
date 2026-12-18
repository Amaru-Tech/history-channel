# History Channel video engine

Retro 16-bit pixel-art history Shorts (1080x1920, 30 fps, English narration, chiptune music, captions).

## Files
- build3.py: core engine (sprites for Incas/conquistadors, South America map, pixel font, text labels, backgrounds helpers).
- build4.py: episode 1 (Columbus). Adds Columbus, Isabella, Pope, Taino, Vespucci, diplomats, sailor, caravel sprites, Atlantic world map, sea/palm backgrounds, bubbles, caption overlay, compose(), Spanish-renaissance chiptune music(), piper tts(), wavdur().
- build5.py: episode 2 (La Navidad). TEMPLATE for new episodes: it execs build4.py up to the render marker, then defines SCENES, extra sprites, make_bg(i, li), draw_scene(...) and the render loop.
- ps2p.woff: Press Start 2P pixel font.

## Setup in a fresh container
    pip install --break-system-packages piper-tts
    mkdir -p voice_en && cd voice_en && curl -sL -o v.tgz https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-en-us-ryan-high.tar.gz && tar xzf v.tgz && rm v.tgz && cd ..
    export HC_DIR=$PWD
    # female narrator (episodes told by a woman):
    mkdir -p voice_f && cd voice_f && curl -sL -o v.tgz https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-en-us-lessac-medium.tar.gz && tar xzf v.tgz && rm v.tgz && cd ..

## New episode
1. Copy build5.py to buildN.py. Change OUT (outN) and FINAL (epNN_slug_EN.mp4).
2. Rewrite SCENES: 7-9 scenes. The FIRST line of scene 1 is always a title line that names the topic and its main figure, e.g. ("The first voyage around the world. Ferdinand Magellan.", "The First Voyage Around the World: Ferdinand Magellan"), drawn as a title card (topic in big yellow labels, main character with name label, a map or key prop). The hook and story start on the next line (Jorge's request, episode 10).
   Scenes, each (TITLE IN CAPS, [(spoken, caption), ...]). Spoken text spells numbers out (1492 -> fourteen ninety-two). Captions use digits and real spelling.
   Spanish and Native names: write them as {Name} in the spoken text and give their IPA in the IPA dict (see build_ep07.py). tts() turns them into piper raw phonemes [[ ... ]], so they sound Spanish instead of robotic. Never use hyphenated phonetic spellings (Mon-teh-see-nos).
   Names (Jorge's review of episode 12): clear first, Spanish-flavored second, never rushed. Use the tts() from build_ep12.py: names stay INLINE in the sentence (synthesizing them apart garbled them), set off by commas, narration at length_scale 0.92. Write the IPA only with phonemes the English voice knows (ɑ ɛ iː uː oʊ eɪ ɔː ɹ h); pure Spanish vowels (o, e, a) and Spanish ɾ come out garbled. Proven entries are in the IPA dict of build_ep12.py.
   Before rendering, run every narrated line through speech-to-text (sherpa-onnx + whisper small.en from https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.en.tar.bz2, pip install sherpa-onnx). Each name must come back recognizable; fix the IPA or rephrase if not.
   Voice: always piper en-us-ryan-high, length_scale 0.88. Jorge wants the same narrator in every episode (tested Kokoro voices in ep 7, rejected).
3. Write make_bg and draw_scene for the new story. Reuse sprites in SP; add new ones with the same 52x84 outline() style. Every character and place gets a name label. Use maps for geography.
4. python3 buildN.py check  -> out*/check*.png, inspect a contact sheet, fix overlaps.
5. python3 buildN.py        -> final mp4. Keep total 70-115 s. Audio peak must stay below -1 dB.

## Visual quality checklist (from Jorge's review of episode 5)
- Fill every frame: background life (town, dock, clouds, gulls, torches, crowds, props) and some motion in each line. Avoid empty skies and lone characters.
- Ships float in water. Never put a hull on sand or grass; a grounded ship sits in shallow water (use shallow() and foam()).
- Voyage routes on maps start and end exactly on a coastline vertex or a city dot, never in open sea or inland. Use region_map() and AMER_D from build_ep05.py for Caribbean and Central America close-ups.
- Labels never overlap each other, map titles or sprites. Keep scale consistent: main characters sc=2.
- Safe margin (episode 12 review): nothing with a name, no character and no map within 44 px of the side edges of the 540 canvas (88 px in the final frame). build_ep12.py enforces it in label(), put() and bubble(); maps are 452 px wide at x=44.

## Format decision (Jorge, Dec 18 2026): back to the original format from episode 18
The first-person game format (episodes 14-17) did not perform well. From episode 18 on, use the ORIGINAL third-person format
of episodes 1-13: an off-screen narrator (piper en-us-ryan-high, LS 0.92), scenes with characters seen from the side, 540x960
canvas, no first-person hands, no Doom HUD, no objectives. Template: copy build_ep13.py (the latest third-person script) and
follow "New episode" and the checklists above. Keep the rules that are not tied to the format: title line and title card first,
pause after names (tts() logic from build_ep15.py), IPA names checked with whisper, 75-90 s, 44 px safe margin on the 540 canvas,
FOLLOW FOR MORE HISTORY on the last frame. Sprites drawn for episodes 14-17 (Aztecs, Tlaxcalans, Malintzin, temples) can be
reused by importing their functions; they are 52x84 like the rest. The section below is kept only as a record.

## First-person format (episodes 14-17 only, retired)
Shorts now use the long-form presentation, adapted to 9:16: the story is told in first person by the episode's main figure,
seen as a retro first-person game (fps.py from the long-form branch, patched for a 270x480 canvas by fpsv.py, scaled x4),
with a Doom-style HUD (health, the narrator's face, a counter, year, place), OBJECTIVE / OBJECTIVE COMPLETE boxes, MOBA-style
top-down maps for geography, 8-bit sound effects (sfx8.py) and the black caption box between the view and the HUD.
- Length 75-90 s. Narration: piper en-us-ryan-high (same channel voice), first person, IPA names checked with whisper ASR.
- Template: build_ep14.py (STORY with per-line HUD events, scene() per scene key, run/check/durs modes). load13.py loads all
  sprites, maps, music() and wavdur() from the earlier episodes. Title card: big yellow title, years, main figure sc=2 with name label.
- Keep the 22 px safe margin (88 px final) for labels, characters and captions; V.tag() and V.bubble() clamp to it.
- Pause after names (Jorge, ep 15 review, ALWAYS): every proper name or name group ({Hernán} {Cortés}) is followed by a clear
  pause (NAME_PAUSE = 0.3 s), otherwise the line sounds run-together and the name is lost. Use tts() from build_ep15.py: it cuts
  the line right after each name group (the name stays inline with the words before it) and inserts the silence.
  Never start a line with a lone name ("{Cortés} breaks the rules" garbled); put a few words before it.
- Female narrator (Jorge, ep 16 review): when the episode's first-person narrator is a woman, she must sound like one. Use piper
  en-us-lessac-medium (voice_f/, setup above) with VOICE and LS set in the episode script as in build_ep16.py. Lessac speaks slower
  than ryan: LS 0.9, keep lines short; at 0.85 names garbled in the whisper check. Spanish i in names: use short ɪ (Martín = mɑːɹtˈɪn).
