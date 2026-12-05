---
name: markdown-to-motion-video
description: Turns a Markdown document, script or outline into a rendered motion-graphics MP4 with Remotion, in a fixed "Kinetic Editorial" house style (masked type reveals, staggered springs, living backgrounds, match-cut transitions), with the scene breakdown approved before anything is built. Use when someone says "turn this markdown into a video", "make a Remotion video", "animated explainer from these notes", "md to video", "social reel from this copy" or "animated slides video".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Markdown to Motion Video

Text-to-video tools usually produce slideshow text fading in and out. This skill produces a designed film: big confident type revealed through masks, elements entering on a shared physics spring, backgrounds that never sit flat, and cuts that carry an element across the scene boundary. The style is locked, so every video looks deliberate without anyone inventing a look per project. Brand colors, fonts and logo change; the motion rules do not. Because rendering is slow, nothing is built until you have approved the scene breakdown.

## When to use

- Converting a written brief, blog post, outline or script into an explainer or social reel.
- Producing 16:9, 9:16 and 1:1 cuts of the same message.
- Rendering the script produced by [client-explainer-video](../client-explainer-video/SKILL.md).

Not for slide decks (use [client-deck-builder](../client-deck-builder/SKILL.md)), single images, or editing live-action footage.

## Inputs

- **Source:** a Markdown file or pasted Markdown.
- **Aspect ratio:** 16:9 (1920x1080, web and YouTube), 9:16 (1080x1920, Reels, Shorts, TikTok), 1:1 (1080x1080, feed).
- **Pace or duration:** snappy (about 3s per scene), standard (about 5s), relaxed (about 8s), or a target total length.
- **Brand styling:** logo, colors, fonts, a brand guide, or "neutral professional". Look for a brand folder before asking.
- **Audio:** none, a background music file, a narration file, or captions only.
- **Output path and filename.**
- **Environment:** Node.js 18+ and npm.

## Outputs

- The rendered `.mp4` at the chosen path (for example `videos/YYYY-MM-DD_<slug>.mp4`).
- The reusable Remotion project folder, kept so copy edits re-render without rebuilding.

## Steps

1. **Read and pre-split.** Read the whole document. One scene per `#`/`##` heading or per `---` break, whichever the document uses. For each scene: a short headline, an on-screen line of 12 words or fewer, and a supporting note (the rest of the body; it becomes voiceover or speaker note, never on-screen text). Add a cover scene and a closing CTA scene if missing. Done when every section maps to a scene.
2. **Gather inputs** in batches of 2 to 4 questions. Done when ratio, pace, styling, audio and output are confirmed.
3. **Propose the breakdown and stop.**

   | # | Scene | On-screen text | Duration | Animation |
   |---|---|---|---|---|
   | 1 | Cover | Title + brand | 3s | Logo spring-in, title mask-reveal |
   | ... | | | | |
   | n | CTA | One next step | 4s | End-card lock-up |

   Total runtime is the sum. Done when the user explicitly approves.
4. **Scaffold manually.** `npx create-video@latest` is interactive and hangs in non-interactive and agent shells. Create:
   - `package.json`: deps `remotion`, `@remotion/cli`, `@remotion/transitions`, `react`, `react-dom`; devDeps `@types/react`, `typescript`; scripts `"dev": "remotion studio"`, `"render": "remotion render <CompID> out/video.mp4"`.
   - `tsconfig.json`: `"jsx": "react-jsx"`, `"moduleResolution": "Bundler"`, `lib` including `DOM`.
   - `remotion.config.ts`: `Config.setVideoImageFormat("jpeg")`, `Config.setOverwriteOutput(true)`.
   - `src/index.ts` with `registerRoot(RemotionRoot)`; `src/Root.tsx` with one `<Composition>` (`id`, `component`, `durationInFrames` = seconds x fps, `fps` 30, width and height per ratio).
   Run `npm install`. Done when `npm run dev` starts.
5. **Build the primitives once** in `src/lib`, then the scenes (see the house style below). Done when every scene imports tokens from `theme.ts` and hard-codes no numbers.
6. **Preview** with `npm run dev` (Studio at `http://localhost:3000` by default). Iterate on timing and legibility. Done when the user is happy with the preview.
7. **Render.** `npx remotion render <CompositionId> out/<slug>.mp4`. The first render downloads a headless Chromium. If that download fails verification (errors such as `No browser found for rendering frames!`, common behind proxies or antivirus), point Remotion at an installed Chrome with `Config.setBrowserExecutable("<path to chrome>")` or `--browser-executable=<path>`. Default codec h264; use `--scale` for higher resolution. Done when the file plays end to end with audio in sync.
8. **Deliver** the MP4 and the project folder. Offer a revision pass and alternate aspect-ratio cuts (same project, different composition dimensions).

## House style: Kinetic Editorial

Editorial typography, cinematic restraint, physics-based motion: big confident type on living backgrounds, revealed through masks, moving on one shared grid, cut to a beat. The brand overrides tokens (palette, type family, logo), never the motion principles. The bar: paused on any frame, it reads as a designed poster; in motion, it reads as choreographed.

**1. Motion is choreography.**
- Stagger everything: no two elements enter on the same frame. Supporting elements follow the lead by 3 to 6 frames; list children stagger by `index * 4` frames.
- Signature spring, defined once: `spring({ frame, fps, config: { damping: 200, mass: 0.8, stiffness: 120 } })`. Fast, confident, near-zero overshoot.
- One element per scene (headline or logo) may overshoot (`damping: 12`); everything else settles clean.
- Entrances ease out, exits ease in, never linear except ambient motion. With `interpolate`, use `Easing.out(Easing.cubic)`.
- Hold: once a scene assembles, keep it still for at least 30% of its duration before exiting.

**2. Type is the hero.**
- Reveal type with masks, not opacity: lines slide up from an `overflow: hidden` clip or wipe in via animated `clip-path`. Opacity-only fades are banned for headlines.
- One type scale (about 1.5 ratio): Display 120, Headline 80, Title 54, Body 36, Caption 24 (px at 1080p; scale to the composition). At most two sizes on screen.
- One heavy weight (700 to 900) against one light or regular (300 to 400), same family.
- Tighten display tracking by about 2%; open caps and labels by 8 to 12%.
- Prefer left-aligned editorial blocks; keep display lines to about 18 characters.

**3. One spatial system.**
- 8px grid, 12 columns, margins of 8% of the short edge.
- A persistent anchor runs the whole video: a thin accent rule, a corner index (`01 / 06`), or a progress line.
- Compose off-centre; full-bleed only with intent.

**4. Backgrounds are never dead.**
- No flat fills: at minimum a slow two-tone gradient drift (20 to 30s loop) or a breathing soft radial.
- Always overlay film grain at 3 to 5% opacity.
- Parallax: background drifts slower than foreground through transitions; 2 to 3 layers; optional 8% edge vignette.

**5. Transitions are match-cuts.**
- Carry an element across the cut (accent rule, index or logo) while the rest swaps.
- Default: fast masked wipe in reading direction, 8 to 12 frames, via `<TransitionSeries>`. Crossfade only for deliberate tone shifts.
- With music, align scene boundaries to beats.

**6. Color and finish.**
- 60/30/10: dominant neutral, secondary tone, accent. The accent appears once or twice per scene (a rule, a key word, the CTA).
- Tonal depth over many colors; one consistent soft-shadow direction.
- End on a designed end-card: locked logo and one next step, held 1.5 to 2s. Never fade to black.

**Primitives to build in `src/lib`:**
- `springIn(frame, fps, delay?)`: the signature spring with optional delay.
- `<MaskReveal>`: the default headline reveal.
- `<Stagger>`: applies `springIn` with `index * 4` delay to children.
- `<DriftGradient>` and `<GrainOverlay>`: the living background pair.
- `<SceneFrame>`: enforces the safe margin, grid and persistent anchor.
- `theme.ts`: every token above (spring configs, type scale, grid unit, palette, durations).

**Structural floor (always):** one `<Sequence>` or transition-series entry per scene; an entrance on every element; logo on cover and CTA; text inside safe margins (about 10% on 9:16); audio via `<Audio src={staticFile("...")} />`; timed caption components if captions were requested.

**Neutral fallback palette:** deep navy `#0F2A44`, warm gray `#6B6B6B`, one accent (gold `#C9A24B` or blue `#1F8FFF`); font Inter.

## Quality checks

- [ ] Breakdown approved before scaffolding.
- [ ] On-screen text is 12 words or fewer per scene.
- [ ] Composition dimensions match the ratio; nothing clips on mobile.
- [ ] Runtime matches the target; audio in sync.
- [ ] Headlines reveal by mask or wipe, never opacity alone.
- [ ] Entrances are staggered and use the signature spring.
- [ ] No flat backgrounds; grain present.
- [ ] A persistent anchor runs through; transitions carry an element.
- [ ] Accent follows 60/30/10.
- [ ] Ends on a designed end-card.
- [ ] Screenshot test passes on random frames.
- [ ] No names, contact details or pricing beyond what the source or user supplied.

## Pitfalls

- Pasting paragraphs onto frames. Summarize to a headline and one line; the rest is voiceover.
- Re-scaffolding for every edit. Keep the project; re-render.
- Waiting on `create-video` in an agent shell. It never returns; scaffold by hand.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
