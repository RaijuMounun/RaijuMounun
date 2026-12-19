# Spec: GitHub profile README redesign

Repo: `RaijuMounun/RaijuMounun` · Status: **approved 2026-12-20**

## 1. Goal

A visitor (recruiter, another developer, a game-dev studio) should learn in ~10 seconds:
who Eren is, what he builds, and where to click to see it. Evidence over claims.

Tone: calm, specific, first person, no buzzwords. Elegant rather than flashy.

## 2. Problems with the current version

| # | Problem | Fix |
|---|---|---|
| 1 | No projects shown | "Selected work" section, 5–6 repos |
| 2 | Everything is an image: no links, no selectable or searchable text, poor accessibility | Only the header is an image; the rest is real Markdown |
| 3 | Google Fonts `@import` never loads inside an `<img>` SVG, so the font silently falls back | Embedded font subset (or a system font stack, see D2) |
| 4 | Cliché copy ("I don't just write code; I design systems") | Plain, specific intro |
| 5 | Skill list does not match the repos (Unity first, Django/Node/React with no public work) | Stack line drawn from what the repos actually show |
| 6 | Fixed dark backgrounds look like black boxes in light mode | `<picture>` with dark and light header variants |
| 7 | Bio is "I am a developer." | New bio (section 6) |

## 3. Page structure

```
[ animated header SVG: name, role, stack — dark/light variant ]

Short intro (2–3 sentences)

## Selected work
  table: project · one line · stack

## Stack
  one compact line, text only

## Contact
  LinkedIn and email badges
```

Removed: `philosophy.svg`, `bento-arsenal.svg`, `metrics.svg` (see D3).

## 4. Header design

- Size 800×220, rounded corners, Dracula palette kept (it is already Eren's identity, and it matches WinRice), but restrained: one accent (purple `#bd93f9`), pink only for the prompt, everything else foreground or comment grey.
- Content, left aligned:
  - `~/raijumounun` prompt line, muted, with a caret
  - **Eren Keskinoğlu** (large)
  - *Software Developer*
  - `Rust · Python · C# · Flutter · C++` (muted)
- Right side: the existing node graph idea, redrawn quieter: thin edges, small nodes, faint blueprint grid.
- Light variant: same layout, light background `#fafafa`, darker accent `#7c4dff` for contrast.

### Animation (play once, ~2 s, then still)

1. Prompt line fades in; caret blinks three times, then stays solid.
2. Name and role rise 6 px and fade in, staggered 120 ms.
3. A thin accent line draws under the name (stroke-dashoffset).
4. Graph edges draw one after another, nodes scale in at their ends.
5. Idle: one tiny dot travels along a graph edge every ~7 s. This is the only looping motion.
- `prefers-reduced-motion: reduce` turns every animation off and shows the final frame.
- Pure CSS inside the SVG (no JS, which GitHub strips anyway). The animation replays on each page load.

## 5. README copy

The approved copy is `README.md` itself. Game development moves to the background: it shows through the mod projects and the stack line, not the title.

## 6. Outside the README

- **Bio:** `Software developer · Rust, Python, Flutter · Computer engineering student · İzmir`
- **Pinned repos:** the same six as "Selected work" (today only intqual and WinRice are pinned).

## 7. Decisions (approved 2026-12-20)

- **D1. Title:** "Software Developer". Eren is job hunting in Türkiye and has no released game, so game development is not in the title.
- **D2. Font:** JetBrains Mono (the Nerd Font build already installed locally, same Latin glyphs, OFL 1.1), subset and embedded as WOFF2 by `scripts/build_header.py`.
- **D3. Metrics:** card and workflow removed.
- **D4. Contact:** LinkedIn and email.
- **D5. Studies:** named in the intro (Ege University, associate degree in computer programming; Malatya Turgut Özal University, computer engineering), since Turkish employers look for it.
- **D6. Thin READMEs** in SteamSift, WinRice and adventurers-kit: later, separate tasks.

## 8. Delivery

- Branch `feat/profile-redesign`, one PR: new `header-dark.svg` and `header-light.svg`, new `README.md`, remove the old SVGs (and the workflow, if D3 = remove).
- Check: render on github.com in dark and light themes, mobile width, and with reduced motion.
- Bio and pinned repos are changed by Eren in the GitHub UI (account settings, not repo content).
