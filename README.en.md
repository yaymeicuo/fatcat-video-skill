# FatCat Video Skill

A production workflow for mass-audience AI explainer videos: first show viewers what they can do with a tool today, then let FatCat, a cat character with real intent, walk them through trying it.

## Core principles

1. **FatCat acts, not decorates.** The cat always pursues a goal on screen — chasing, batting and intercepting its yarn ball until the next shot takes over. Sliding a still image in, breathing-scale loops and blinking do not count as performance.
2. **Explain use, cost and access for ordinary people.** Open with a familiar problem or a visible result. Answer who it helps, whether there is a free tier, where to use it, how to connect, and how to verify the output. If something is not public or cannot be verified, say so; never invent entry points, prices or eligibility.
3. **Voiceover runs at 1.2× pitch-preserved speed, processed exactly once.** Keep the original read-only, derive a working master, and re-time storyboard, subtitles and pauses against the measured audio.

Visual style may change every episode; the FatCat IP itself stays locked. Every generation batch is confirmed item by item before submission; nothing is assembled or published without approval.

## Quick start

```bash
git clone https://github.com/yaymeicuo/fatcat-video-skill.git
cp -r fatcat-video-skill/skills/fatcat-video <your-skills-directory>/
```

Then ask your agent to continue a FatCat video with the `fatcat-video` skill. Without installing, copy any stage prompt from `prompts/` and fill in the bracketed placeholders. The 9-step flow: environment check → visual profile → script → voice processing → segment table → per-segment production → image/video generation → assembly, QA and cover → retrospective. See `docs/02_制作SOP.md` (Chinese).

## Layout

`docs/` workflow documents · `experience/` craft notes · `prompts/` copy-ready agent prompts · `templates/` blank forms · `skills/fatcat-video/` installable skill · `assets/` asset-library notes · `AGENTS.md` agent routing table.

## License

Docs: [CC BY 4.0](LICENSE). Code: [MIT](LICENSE-CODE). Character artwork and personal assets are not licensed.

