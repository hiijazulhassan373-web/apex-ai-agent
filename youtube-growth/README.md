# Apex AI — YouTube Growth System

**Role:** YouTube Growth Manager
**Channel niche:** AI agents, automation & practical AI workflows (faceless / hybrid, English-first with multilingual repurposing)
**Prepared:** 28 July 2026
**Cycle:** 30-day sprint — 30 Shorts + 4 long-form anchors

---

## What's in here

| File | What it gives you |
|---|---|
| [`01-trend-research.md`](01-trend-research.md) | Current Shorts algorithm mechanics, format trends, niche demand, and the strategic read for this channel |
| [`02-channel-strategy.md`](02-channel-strategy.md) | Positioning, content pillars, packaging rules, voice, retention playbook, monetization |
| [`03-thirty-viral-ideas.md`](03-thirty-viral-ideas.md) | The 30 Shorts ideas with pillar, format, hook angle, and why each one travels |
| [`scripts/shorts-01-10.md`](scripts/shorts-01-10.md) | Full production scripts 1–10 (VO, on-screen text, visuals, loop, CTA) |
| [`scripts/shorts-11-20.md`](scripts/shorts-11-20.md) | Full production scripts 11–20 |
| [`scripts/shorts-21-30.md`](scripts/shorts-21-30.md) | Full production scripts 21–30 |
| [`04-seo-titles-descriptions-hashtags.md`](04-seo-titles-descriptions-hashtags.md) | SEO title (+2 A/B alts), description, hashtags, tags and pinned comment for all 30 |
| [`05-thumbnail-ideas.md`](05-thumbnail-ideas.md) | Thumbnail/cover concept, text overlay, colour system and prompt for all 30 |
| [`06-30-day-upload-schedule.md`](06-30-day-upload-schedule.md) | Day-by-day calendar, publish times, batching plan, long-form anchors |
| [`07-kpis-and-review-loop.md`](07-kpis-and-review-loop.md) | Benchmarks, weekly review ritual, kill/scale rules, troubleshooting table |
| [`validate.py`](validate.py) | Consistency checker — run it after any edit to confirm all 30 Shorts still line up across every file |

---

## The 60-second version of the strategy

1. **Shorts win or lose in the first second.** Every script here opens on payoff or conflict — never a greeting, never a logo.
2. **22–40 seconds is the target band.** Long enough to teach one idea, short enough to hold 60 %+ completion.
3. **One idea per Short.** If it needs two, it's two Shorts.
4. **Every Short loops or ends on an open question** — replays and comments are the two signals that survive the algorithm's velocity gate.
5. **Every Short bridges to long-form.** The Shorts→long-form click-through is the metric that unlocks sustained distribution; each script has a bridge line and a pinned comment.
6. **Consistency of *slot*, not just frequency.** Same publish windows daily beats random daily posting.
7. **Rotate style.** Voice, palette, hook structure and motion rotate across uploads so the channel doesn't get clustered as duplicate-pattern content.

## How to use this repo folder

```
youtube-growth/
├── 01-trend-research.md          ← read once, refresh monthly
├── 02-channel-strategy.md        ← the rules every video obeys
├── 03-thirty-viral-ideas.md      ← the slate
├── scripts/                      ← what you hand to the editor
├── 04-seo-...                    ← copy/paste into YouTube Studio
├── 05-thumbnail-ideas.md         ← hand to designer or image model
├── 06-30-day-upload-schedule.md  ← the calendar
├── 07-kpis-and-review-loop.md    ← how you decide what's next
└── validate.py                   ← run after edits to check consistency
```

```bash
python3 youtube-growth/validate.py   # verifies all 30 line up across every file
```

**Production loop:** batch-record Sun → edit Mon/Tue → schedule the week → publish daily → Friday review against `07`.

---

## ⚠️ Before you publish anything

These placeholders appear throughout `04` and the script files. Find-and-replace them once, and nothing will ship with a dead link:

| Placeholder | Replace with |
|---|---|
| `[LF1]` | Long-form anchor #1 URL — *"How AI Agents Actually Work"* (Day 7) |
| `[LF2]` | Long-form anchor #2 URL — *"I Automated 6 Hours Of My Week"* (Day 14) |
| `[LF3]` | Long-form anchor #3 URL — *"I Gave An AI Agent My Credit Card"* (Day 21) |
| `[LF4]` | Long-form anchor #4 URL — *"Every AI Tool I Tested This Month"* (Day 28) |
| `[REPO]` | This repository's URL |
| `[NEWSLETTER]` | Your newsletter signup URL (or delete the line) |

```bash
# quick check that nothing unfilled remains
grep -rn '\[LF[0-9]\]\|\[REPO\]\|\[NEWSLETTER\]' youtube-growth/
```

Publish each long-form **unlisted at the start of its week** so the Shorts that precede it have a live link to point at — see the note in `06`.

**Two things to adapt to your own situation:** the publish times (07:30 / 18:30) should be checked against your actual audience-activity graph in YouTube Studio after week 1, and the four long-form anchors assume you can film them — if not, cut to two and extend the sprint.
