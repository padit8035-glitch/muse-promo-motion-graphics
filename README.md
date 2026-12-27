# Muse — Concept Promo (Motion Graphics Study)

![Preview](preview/preview.gif)

A 37.5-second, 1920×1080, **60fps** motion-graphics promo for Muse, Meta's
personal AI agent — built entirely as **HTML/CSS + GSAP** and rendered to MP4
with [HyperFrames](https://github.com/heygen-com/hyperframes). No After
Effects, no video-editor timeline: every frame is code.

> **Unofficial concept work.** This is a fan-made motion-graphics study, not
> affiliated with or endorsed by Meta. "Muse" and the Muse logo are trademarks
> of Meta; the logo asset in this repo was sourced via Wikimedia Commons from
> muse.ai for this study (see [Disclaimer](#disclaimer)).

▶️ **Watch:** [`preview/muse-promo-preview-720p.mp4`](preview/muse-promo-preview-720p.mp4)
(720p preview — the 1080p master belongs in a GitHub Release, not git)

## Preview

| Good morning, already handled | Errands? Just ask |
|---|---|
| ![Morning](preview/01-morning.jpg) | ![Errands](preview/02-errands.jpg) |
| **Little apps, built for you** | **A feed written just for you** |
| ![Space](preview/03-space.jpg) | ![Feed and Ideas](preview/04-feed-ideas.jpg) |
| **Goals that keep moving** | **Your day, handled** |
| ![Goals](preview/05-goals.jpg) | ![Closing](preview/06-closing.jpg) |

## What it is

An original concept spot — *"Your day, handled."* — structured as a day with
your Muse rather than a product-launch deck: 7:02 AM morning briefing in chat
→ errands settled through tappable dotted option buttons → a Space (little
app) built for you → a Feed post and an Ideas card → Goals with live progress
→ voice, and two Muses coordinating a calendar → evening recap → closing
lockup. The chat bubbles, dotted option buttons, Space window, Feed/Ideas/
Goals cards and voice waveform are faithful recreations of Muse's UI built in
HTML/CSS, not screenshots.

## Techniques

- **Deterministic code-rendered video** — one paused GSAP timeline drives the
  whole composition; HyperFrames seeks it frame-by-frame in headless Chrome
  and encodes with ffmpeg. Re-rendering produces the same video every time.
- **60fps + motion blur** — the single biggest smoothness win over a 30fps
  frame renderer.
- **Beat-grid timing** — music synthesized at 112bpm; scene cuts land on the
  beat, message-send blips sync to chat events.
- **Easing vocabulary, never linear** — `expo.out` arrivals, `back.out`
  overshoot pops, `elastic.out` badges, whip/zoom/drop transitions; exits
  overlap the next entrance (no hard cuts).
- **Chat-native motion** — message-send pops, typing dots, tap rings on
  dotted option buttons, cards stacking/swiping, a map-pin drop bounce, a
  goals progress-bar fill, a pulsing voice waveform.
- **Computed alignment, not eyeballed offsets** — tap targets and layout are
  measured from the actual element layout (`offsetParent` chain); text boxes
  are chat bubbles and UI-native cards with generous padding, never cramped.
- **Snapshot QC gate** — before the final render, every scene is snapshotted
  at start/middle/end plus transition midpoints, inspected as contact sheets,
  and fixed over multiple rounds. This caught clipped cards, covered options
  and undersized panels in earlier drafts.
- **Synthesized audio** — `music3.py` generates the full bed with numpy
  (bright 112bpm pop groove, plucky marimba-like lead, soft kick/shaker/clap,
  message blips, whooshes). No audio assets.

## How it was made (AI workflow)

Directed by [Arya Ardytia Putra](https://github.com/padit8035-glitch) and
built with **Muse by Meta** — Arya's personal AI agent. Arya set the brief
and gave the creative feedback that drove this version: an earlier cut was
rejected for being a reskin of a previous product video and for using a
hand-drawn logo ("preserve the quality bar, not the skeleton"), so the
concept, structure, rhythm and music were rebuilt from Muse's real UI
surfaces, and the official logo asset was sourced and swapped in. Muse
researched the product surfaces, wrote the composition and music synth, ran
the snapshot QC loop, and rendered with HyperFrames. Copy, layout, animation
and music are original.

## Render it yourself

Requirements: Node ≥ 22.19, ffmpeg, Python 3 + numpy (music only).

```bash
npm install            # hyperframes + gsap (project-local)
npx hyperframes browser ensure   # downloads chrome-headless-shell (~290MB)
npm run lint           # composition lint — fix everything before rendering
npm run snapshot       # QC stills at each scene's settle moment
npm run render         # 1920×1080, 60fps, motion blur → render.mp4
python3 music3.py      # regenerate app/assets/music.wav (only if music changes)
```

Render takes several minutes on a small VM (2,250 frames, software GPU);
motion blur is the expensive part. Pitfalls hit on the original machine, in
case your render refuses to start:

- A small tmpfs `/tmp` → point `TMPDIR` at a project folder.
- A group-writable `~/.cache` made HyperFrames refuse its Chrome install →
  set `HYPERFRAMES_CACHE_DIR` (and its parents) to a private directory.
- Fonts must be local `@font-face` files; GSAP is shipped locally for
  determinism instead of a CDN.

## Project structure

```
app/
  index.html          # the whole composition: layout, copy, GSAP timeline
  hyperframes.json    # HyperFrames project config
  assets/
    brand/            # official Muse icon (see Disclaimer) + avatar
    fonts/            # Inter (Google Fonts, OFL)
    gsap.min.js       # GSAP 3.14.2, local copy
    music.wav         # synthesized score (regenerate with music3.py)
music3.py             # numpy music/SFX synth, 112bpm beat grid
preview/              # GIF, 720p preview MP4, selected stills, social preview
package.json          # hyperframes 0.10.75, gsap 3.14.2
```

## Credits & tools

- [HyperFrames](https://github.com/heygen-com/hyperframes) (HeyGen) — HTML→MP4 renderer
- [GSAP](https://gsap.com) — animation timeline
- [Muse by Meta](https://muse.ai) — the personal AI agent that built it
- Fonts: [Inter](https://rsms.me/inter/) via Google Fonts (SIL OFL)
- Motion references studied: motion-content-shorts, a Remotion agent-skill
  reference, stickman-story

## License

Original code, copy and music in this repo: [MIT](LICENSE).
**Exclusions:** the Muse name and logo (`app/assets/brand/`) are Meta
trademarks and are **not** covered by the MIT license; the bundled font
remains under the SIL Open Font License; GSAP remains under its own license.

## Disclaimer

Unofficial fan/concept work for portfolio and study purposes. Not affiliated
with, sponsored, or endorsed by Meta. Muse is a trademark of Meta Platforms,
Inc. The logo asset (`app/assets/brand/muse-icon-official.svg`) was sourced
via Wikimedia Commons (File:Muse icon.svg, originally from muse.ai) and is
included only so the study renders as designed — do not reuse it
commercially. Product surfaces shown reflect Muse as of December 2026 and
may change.
