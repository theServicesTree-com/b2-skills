---
name: short-form-reel
description: Builds a short vertical reel (presenter plus animated UI cards, word-by-word captions, voiceover, music and sound effects) in Remotion, gated step by step - intake, optional reference-video analysis, scene plan, still-frame variations, a pick, then the build and render. Use when someone asks for a reel, a short, "a video like this one", hook variations, storyboard stills, or wants to recreate a reference video's format.
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Short-Form Reel

A 30-second reel lives or dies in its first two seconds and in whether the picture performs every sentence. Exploring that by rendering videos is slow and expensive, so this skill explores with still frames: three visual directions for the hook, judged side by side as storyboard sheets, before a single full render. Timing comes from the voice, not the other way round, and captions come from the script, not from a speech-to-text guess. Nothing gets built until each previous step has the user's yes.

## When to use

- A reel or short for Reels, Shorts or TikTok.
- Recreating the format of a reference video with your own message.
- Producing hook variations to choose between.

For a longer, horizontal or purely typographic piece, use [markdown-to-motion-video](../markdown-to-motion-video/SKILL.md).

## Inputs

Collected in step 1; do not start building until the required items exist.

- Topic, offer and one-line promise; target audience.
- Platform and length (default 9:16, 1080x1920, 30fps, 30s or less).
- Script (supplied, or permission to draft); CTA keyword and how it is fulfilled.
- Reference video (optional).
- Collateral: logos (SVG preferred), brand colors, fonts, mascot or icon, product screenshots or UI to mimic, presenter photo or footage, voice (recorded, TTS or cloned), music preference.
- Output folder and approver.

## Outputs

Each gated by the user's OK, in order:
1. Confirmed intake brief.
2. `<name>_video-breakdown.md` (only with a reference video).
3. Scene plan and script.
4. Still-frame variations (PNGs and storyboard sheets) with a comparison table.
5. Remotion project, `Reel` composition, `mix.wav` and the final MP4.
6. README listing placeholders, compliance flags and re-render commands.

## Steps

1. **Intake.** Ask in 1 or 2 batches of up to 4 questions, skipping anything already answered:
   - **Category (first; it drives everything):** product demo (the UI is the hero), founder or presenter-led (person to camera with UI cards), animated explainer (shapes, icons, kinetic type; people become illustrated avatars), cinematic or story-led (needs footage). Recommend one from the script.
   - Goal and audience (follow, comment a keyword, book).
   - Format: platform, aspect, length. At about 3.3 spoken words per second, 30s holds about 100 words; warn if the script is longer and offer to tighten it.
   - Script: supplied (use verbatim, never invent claims), draft for me, or adapt from the reference. CTA keyword and fulfilment path.
   - Reference video to analyse, if any.
   - Presenter: real footage, photo only (it will be a still with punch-ins; footage is better), AI avatar, or none.
   - Voice: recording, TTS placeholder, or clone; language and accent.
   - Collateral checklist, one line each: logos, colors and fonts, mascot, screenshots, real testimonials or numbers, music level, sound effects.
   - Style direction and anything to avoid.
   - Compliance: claims that need substantiating (detector-proof, income, trademarks, real people's likeness). Flag risky ones back.
   Restate the brief in 8 lines or fewer and get a yes. Missing assets become labelled placeholders ("PRESENTER PLACEHOLDER", "YOUR BRAND"); never silently invent logos, stats or people. Done when the brief is confirmed.
2. **Reference analysis (only with a reference).** Without ffmpeg, Python `av`, `opencv-python-headless` and `faster-whisper` cover it:
   - Probe size, fps and duration. Detect hard cuts by frame difference on a 64x112 grayscale (threshold about 18).
   - Sample a frame every 0.5s into contact sheets of 12, and look at them. Zoom key frames, sample colors, measure divider and caption positions.
   - Transcribe with word timestamps; check audio RMS and noise floor for music and effects. State what you cannot verify (you cannot hear the audio; fonts are best matches).
   - Write the breakdown: at-a-glance table, layout modes, direction, design tokens, scene-by-scene table (time, voiceover, visual, animation, captions, audio, transition), reusable script template, asset list, build plan, QA list, risks. Export the word-timing JSON.
   Done when the breakdown is saved.
3. **Scene plan and script.** A table of scene, mode, voiceover line, key animation beat and duration. Modes: SPLIT (visual top, presenter bottom, thin divider at 50%), GRAPHIC (full-screen UI card), PRESENTER-DOMINANT (divider at about 30%). Rules: alternate modes, never the same mode twice in a row, no scene over 4.5s, hard cuts only, the picture always performs the sentence. Captions: 1 to 3 word groups on a dark pill, positioned by mode (split near chest height, graphic about 72% down, presenter about 60%). Done when the user says yes.
4. **Still-frame variations, never video.** Make 3 variations of the scene being decided (usually the hook), each a different concept and motion language (for example cinematic, glitchy, clean-brand). Use the real presenter photo (crop stray overlays, upscale to fill the pane) or a labelled placeholder. Render 3 beats per variation (for example frames 12, 40 and 90) with `remotion still` and compose one storyboard sheet per variation with PIL, caption pill included. For a minimal look: warm paper, dark glass or soft mesh with a frosted card, one accent, lots of whitespace, a slimmer divider. Done when three sheets exist.
5. **Compare and pick.** A table of look, motion beats (frame numbers), mood, best for and risks. Give one recommendation and an optional hybrid. Do not build until the user picks. Repeat steps 4 and 5 for the next scene only if asked.
6. **Build in Remotion.** Project layout: `common.tsx` (shared pieces), `reel/ui.tsx` (UI kit), `reel/scenes.tsx`, `reel/Reel.tsx`; composition 1080x1920 at 30fps.
   1. **Voice first; timing from audio.** Generate one TTS clip per script line (for example with `edge-tts`), trim silence, stitch with about 0.07s gaps into `voice.wav` and write `timing.json` (scene from and to frames). Tune speaking rate until the total hits the target length. With a recording, measure each line's start instead.
   2. **Captions from the script text, not speech-to-text**, which mishears names and jargon. Spread each line's words across its measured window by character weight; chunk 1 to 3 words; digits for numbers.
   3. **Scenes keyed to local frames**; scene length comes from `timing.json`, so animations that must finish use fractions of the scene or fixed early frames. The first frame must already be strong.
   4. **Audio mix:** voice, a very low pad or pluck bed, and effects (pops, ticks, clicks, chimes, whooshes) on cue frames that mirror the animation constants, plus a tick on every cut. Target peak about -1 dB, RMS about -17 dBFS, into `public/mix.wav`, added once at the top level.
   5. **QA stills before the full render:** one script using `@remotion/bundler` and `renderStill` renders about 15 stills across all scenes from a single bundle; build contact sheets and inspect. Fix, then render.
   6. **Full render:** `npx remotion render <id> out.mp4 --codec=h264 --crf=18 --audio-codec=aac`, in the background with a log; pass `--browser-executable=<path to Chrome>` if the bundled headless browser fails. Expensive `backdrop-filter` slows rendering. Verify with `av`: 1080x1920, audio stream present, duration, RMS and peak.
   7. Open Remotion Studio for the user to review.
   Done when the MP4 verifies.
7. **Deliver.** MP4, `src/`, `public/`, scripts and README together. Keep `node_modules` and exploration renders out of synced cloud folders. The final message states what was verified (streams, duration), what was not (you cannot hear the audio), placeholders, compliance flags and the next step.

## Quality checks

- [ ] Every gate (brief, plan, pick) has an explicit yes.
- [ ] Script within the word budget for the length.
- [ ] No mode repeats back to back; no scene over 4.5s.
- [ ] Captions match the script word for word.
- [ ] Audio peak and RMS in range; voice audible over the bed.
- [ ] Placeholders labelled and listed in the README.
- [ ] No unsubstantiated claims, no real person's likeness and no other company's marks without permission.

## Pitfalls

- **Hooks inside conditional JSX.** Never call `useCurrentFrame` or custom animation hooks inside a conditional; put them in small child components. Otherwise the render crashes at the frame where the branch flips (React error 310).
- Presenter-full scenes from a small photo look soft; use the presenter-dominant split instead of full-bleed.
- A headline strip inside an `overflow: hidden` pane gets clipped; keep it outside.
- Depending on ffmpeg being installed. Use `av` and OpenCV.
- Writing many files through one multi-heredoc shell command; use your file-writing tool.
- Token cost: the variation step and the build step are each large. Tell the user before a very large build.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
