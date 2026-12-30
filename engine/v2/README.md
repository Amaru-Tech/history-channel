# Format v2 (Dec 2026): 50-90 s explainer shorts

Approved by Jorge on 19 Dec 2026 with the remake of episode 1. Replaces the pixel-art / first-person format for new posts.

Rules
- 50 to 90 seconds (Jorge, 25 Dec 2026: the range for every channel; 60 s is not a limit). Hook on screen from frame 0, one story, the most surprising verified facts, no title card, never "Episode X of 60".
- End with a question that invites comments ("Who deserved the reward?") plus "Tell us in the comments".
- Then a like and follow call (Jorge, 28 Dec 2026, every video from ep05): a last narrated line "Like and follow, for more stories like this." with on-screen "Like and follow" / "for more history", a heart and a plus that pop when each word is said, after a pause of about 1.6 s so "Tell us in the comments" stays readable (see ep05_render.py scene_outro).
- Narration (Jorge, 27 Dec 2026): Kokoro am_liam for every video (tts_kokoro.py), replacing piper Ryan. No {Name} IPA: respell hard Spanish and Native names in the spoken line only (e.g. Bobadeeya, Tah-eeno), never on screen. PAUSE dict = extra seconds before a cue, '|' = short pause inside a line, PIPE dict = per-cue length of that pause. PH dict (ep06): name -> phonemes; write [name] in the spoken line and tts_kokoro.py splices those phonemes in (e.g. Taíno, canoa, huracán), never shown on screen. Diction (Jorge, 30 Dec 2026): set MARKS_ONLY=True so each line is one take with natural commas; '|' then only marks a timing point and adds no silence. Separate takes per '|' break the flow, above all in lists. SPD dict = per-cue speed (a list at 0.9). Put pauses between lines (PAUSE), not inside them. Check every line with whisper tiny.en (asr_check.py hepNN).
- 1080x1920, 30 fps, Inter font, minimalist moving graphics with recognisable period details (caravels with red-cross sails, the nao, banner of Castile, Portuguese shield, 15th-century figures, old maps, coins). Reusable drawings live in hist_art.py; add new ones there.
- Fixed history palette: Night #16130F background, Parchment #F3EBDD text, Dust #8C8274 secondary, Gold #D9A441 main accent, Crimson #B3412F conflict/loss, Sea #3E6E7E water/maps, Panel #2A251E cards. Use no other colours.
- Music: music.py (soft marimba loop), ducked under the voice with mixdown.py, loudnorm -14 LUFS.

Layout to restore in a workspace: copy these files to /home/claude (scripts import from there), put kokoro-v1.0.onnx and voices-v1.0.bin in /home/claude/kokoro/ and sherpa-onnx-whisper-tiny.en in /home/claude/whisper/, then per episode:
  mkdir /home/claude/hepNN; write hepNN/script.py (IPA dict + list L of (cue_id, line); the first letter of cue_id is the scene)
  python3 tts_kokoro.py /home/claude/hepNN       -> voice.wav + cues.json (aim 50-90 s total); python3 asr_check.py /home/claude/hepNN
  copy ep01_render.py to hepNN/render.py, change EP and the scenes; python3 hepNN/render.py stills t1 t2 ...  (check frames)
  python3 music.py <dur+2> hepNN/music.wav; add pops/dings to the voice (see ep01 notes), python3 mixdown.py voice_sfx.wav mix.wav music.wav <dur>
  python3 hepNN/render.py hepNN/v.mp4; mux with loudnorm I=-14 TP=-1.5, aac 192k 48 kHz.
Finished videos go to videos/v2/epNN_slug_EN.mp4.

Covers (Dec 21 2026): platforms take frame 0 as the cover, and a fade-in made every cover black.
- Frame 0 must be fully drawn: no fade-in on the hook (a = out, not clamp(t/0.12)).
- Export a cover: python3 hepNN/render.py stills <t>, at a moment with the hook text and the main drawing, save as videos/v2/epNN_slug_cover.jpg, and pass its raw GitHub URL as videoThumbnailUrl in createScheduledPost (or videoCoverMilliseconds).
