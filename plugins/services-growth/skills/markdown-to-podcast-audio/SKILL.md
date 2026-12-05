---
name: markdown-to-podcast-audio
description: Converts an interview transcript, podcast script, AMA recap or founder story in markdown into a podcast-ready audio file with a text-to-speech service - a distinct consistent voice per speaker, optional intro and outro music, chapter markers from headings, show notes and an SRT subtitle file. Use when someone says "turn this interview into a podcast", "TTS audio from this markdown", "audio version of this article" or "podcast MP3 from this script".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Markdown to Podcast Audio

A written interview or long-form article reaches a different audience as audio: people on a commute, at the gym, or who simply never read long posts. Modern text-to-speech makes that conversion cheap, but it goes wrong in predictable ways: voices change between episodes, long scripts time out, and listeners are not told the voices are synthetic. This skill handles those: one fixed voice per speaker, chunked rendering for long episodes, chapters and show notes, and an honest disclosure line.

## When to use

- Turning an expert interview, AMA recap or founder story into an episode.
- Producing an audio version of a long blog post or report.

## Inputs

- **Source markdown:** speaker-tagged transcript (for example `**Host:**`, `**Guest:**`) or a single-narrator script. H2 headings become chapters.
- **TTS service and credentials:** any provider with an API (ElevenLabs, OpenAI, Azure, Google, Amazon Polly and others). Credentials come from an environment variable or secrets store, never from a file in the repo.
- **Voice map:** speaker name to voice ID, defined once per brand so the same speaker always sounds the same.
- **Music (optional):** intro and outro files.
- **Format:** MP3 128 kbps (default), MP3 256 kbps, or WAV.

## Outputs

- `<name>.mp3` (or `.wav`).
- `<name>_show-notes.md`: summary (about 150 words), guest bio, chapter timestamps, links mentioned.
- `<name>.srt`: subtitles, also useful for a video version.

## Steps

1. **Check consent and disclosure.** If any voice is a clone of a real person, confirm that person's written consent. Plan a disclosure line in the intro or show notes ("Voices in this episode are AI-generated from the written interview"). Done when consent is confirmed or only stock voices are used.
2. **Parse the script.** Split into utterances by speaker tag; strip markdown formatting; expand abbreviations, numbers and symbols the TTS may mispronounce (write "twenty twenty-six", "per cent", the spelled-out acronym). Keep a pronunciation list for names and jargon. Done when every utterance has a speaker and clean text.
3. **Render per utterance** with the speaker's voice. Chunk long passages (a few hundred words each) and use the provider's streaming or long-form endpoint; never send a 60-minute script in one call. Retry failed chunks individually. Done when every chunk has audio.
4. **Assemble.** Concatenate chunks with short natural gaps (about 0.3 to 0.6s between speakers). Normalize loudness to a podcast target (about -16 LUFS for stereo). Add intro and outro music with a 3s fade in and 5s fade out under the voice. Done when the file plays end to end at an even level.
5. **Chapters and subtitles.** Use the start time of each H2 section as a chapter and embed chapters in the file's metadata (ID3 chapter frames for MP3). Build the SRT from the chunk timings. Done when chapter times match the audio.
6. **Show notes.** Summary, guest bio (from the source or supplied by the user, never invented), chapters with timestamps, links mentioned, and the AI-voice disclosure.
7. **Report:** paths, duration, number of voices, any words added to the pronunciation list, and a request that someone listens to the whole episode before publishing.

## Quality checks

- [ ] Each speaker has one consistent voice; the same voice IDs are reused across episodes.
- [ ] No mispronounced names (spot-check every name and acronym).
- [ ] Loudness even across speakers and music.
- [ ] Chapters and subtitles line up with the audio.
- [ ] Disclosure present; consent recorded for any cloned voice.
- [ ] A person has listened to the full episode before it is published.

## Pitfalls

- Rendering a long script synchronously. It times out or truncates silently.
- Cloning a guest's voice because a sample exists. Without consent, do not.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
