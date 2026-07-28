# 07 — KPIs & Review Loop

You can't manage what you don't measure, and on Shorts most people measure the wrong thing. Views are an *output*. Retention and bridge rate are the *inputs* that produce them.

---

## The only four numbers that matter in Month 1

| # | Metric | Where | Floor | Target | Why |
|---|---|---|---|---|---|
| 1 | **Average % viewed** | Studio → Shorts → Engagement | 45 % | **60 %+** | The gate everything else sits behind. Below ~30 % distribution stops |
| 2 | **Viewed vs. swiped away** | Studio → Reach | 55 % | **70 %+** | Measures the first-second hook specifically |
| 3 | **Bridge rate** (Shorts viewers → long-form) | Traffic source: Shorts | 0.5 % | **1.5 %+** | Under 0.5 % and Shorts distribution gets de-prioritised |
| 4 | **Shares per 1k views** | Studio → Engagement | 3 | **8+** | Shares now outweigh likes as a satisfaction signal |

**North star:** average % viewed above 60 % *and* bridge rate above 1 %. Hit both and views take care of themselves.

### Secondary (watch, don't optimise for)

| Metric | Target |
|---|---|
| Comments per 1k views | 5+ (real sentences, not emoji) |
| Re-watch rate | 15 %+ |
| Subscribers per 1k views | 4+ |
| Cover CTR (grid/search only) | 3 %+ |
| Views in first 2 hours | 400+ by week 3 |

### Deliberately ignored in Month 1
Total subscriber count · likes · RPM/revenue · "viral" one-offs. All lagging, all noisy, all a distraction from the four inputs above.

---

## Realistic month-1 trajectory

A new channel with no existing audience. These are honest ranges, not motivational ones.

| Week | Views/Short (median) | Total views | Subs | What's happening |
|---|---|---|---|---|
| 1 | 150 – 800 | 2k – 8k | 10 – 60 | Classification phase. The algorithm doesn't know what you are yet |
| 2 | 400 – 2,500 | 6k – 25k | 40 – 200 | Topic signal firming up. Expect one clear outlier |
| 3 | 800 – 6,000 | 15k – 60k | 100 – 500 | Compounding starts. Old Shorts get re-surfaced |
| 4 | 1,500 – 15,000+ | 30k – 150k | 250 – 1,500 | One breakout is statistically likely by now |

**Reality check:** most Shorts channels see one video carry 60–80 % of total views. That's normal and it's the entire point — you're buying lottery tickets with a rising expected value. Median matters more than the max for judging whether the *system* works.

**If week 4 median is still under 400 views:** the problem is almost always the first second, not the topic. Go to the troubleshooting table.

---

## The Friday review (30 minutes, every week)

**1. Pull the numbers (10 min)** — log all four primary metrics for each of the week's 7 Shorts in a simple sheet.

**2. Rank and diagnose (10 min)**
- Sort by average % viewed, not views
- **Top 2:** what do they share? Hook archetype, pillar, length, style block? Name it explicitly
- **Bottom 2:** open the retention graph. Where's the cliff?

**Reading the retention curve:**

| Curve shape | Diagnosis | Fix |
|---|---|---|
| Cliff at 0–2s | Hook failed. First frame isn't landing | Rewrite frame one. Payoff first, no setup |
| Steady decline throughout | Pacing too slow | More visual changes — one every 2–3s |
| Cliff mid-video | You padded, or lost the thread there | Cut that section entirely, ship shorter |
| Flat then drop at end | Working. Ending is weak | Add a loop line |
| Rises at the end | Loop is working — replays | Do more of this exact structure |

**3. Decide (10 min)** — write down three things: what to repeat next week, what to stop, one variable to test.

---

## Kill / scale rules

Applied at the Friday review, so decisions are mechanical rather than emotional.

**SCALE** — if a Short clears 70 % avg viewed *and* 8 shares/1k:
- Make two more with the same hook archetype within 7 days
- Make it a long-form anchor next month
- Test the same idea with a different opening frame

**KILL** — if a *pillar* averages under 40 % avg viewed across 3+ videos:
- Drop it from Month 2 entirely
- Redistribute its slots to the top-performing pillar
- Swap remaining planned videos in that pillar for reserve ideas (`03`)

**FIX, DON'T KILL** — if avg % viewed is strong (60 %+) but views are low:
- The content works, distribution doesn't. It's a packaging/timing problem
- Test: different publish slot, different title, different cover
- Never kill a high-retention low-view video — re-cut and re-release it in Month 2

**One variable at a time.** Change the hook and the length and the slot in the same week and you've learned nothing.

---

## Troubleshooting table

| Symptom | Most likely cause | Fix |
|---|---|---|
| Stuck at 200–300 views on everything | Failing the seed test — first-second retention | Rewrite frame one on the next 5. Payoff before setup, always |
| Good views, no subscribers | No reason to come back | Name the channel promise in the outro; build a series |
| Good retention, low shares | Useful but not *transmittable* | Add one surprising, quotable line per Short |
| Views collapsed suddenly | Duplicate-pattern clustering, or off-topic drift | Rotate voice/palette/hook; check you haven't wandered from your topic cluster |
| Comments are all emoji | Ask closed questions, not "thoughts?" | "IDE or terminal?" beats "let me know what you think" |
| Bridge rate under 0.5 % | Shorts are *concluding* instead of *teasing* | Open a loop the Short doesn't close; name a specific long-form in the outro |
| CTR fine, retention bad | Title over-promised | Make the title a promise the video actually keeps |
| High retention, zero growth | Topic too narrow for the feed | Widen the entry point, keep the depth in the payoff |

---

## Monthly tracker template

```
Short # | Date | Pillar | Hook | Len | Views 2h | Views 7d | Avg % | Swipe% | Shares/1k | Comments/1k | Subs | Bridge %
--------|------|--------|------|-----|----------|----------|-------|--------|-----------|-------------|------|----------
01      | 3/8  | P1     | H4   | 32s |          |          |       |        |           |             |      |
02      | 4/8  | P3     | H1   | 30s |          |          |       |        |           |             |      |
...
```

**Roll-ups to compute at month end:**
- Median avg % viewed (this is your system's health — not the mean, medians resist one viral outlier)
- Best hook archetype by avg % viewed
- Best pillar by shares/1k
- Best publish slot by 2h views
- Bridge rate across all 30

---

## Month-1 exit criteria

Ask these on 1 September. Be honest.

- [ ] **Median avg % viewed ≥ 55 %?** → the content works. If no, fix hooks before scaling anything.
- [ ] **At least one Short over 10k views?** → the format can travel. If no, the topics are too narrow for the feed.
- [ ] **Bridge rate ≥ 1 %?** → the funnel works. If no, rewrite the outros before adding more long-form.
- [ ] **A clear winning pillar?** → Month 2 leans 50 % into it.
- [ ] **Did you publish all 30?** → if not, the bottleneck is production capacity, not strategy. Cut to 4/week and protect the streak.

**Three or more yes:** scale to 5 Shorts + 2 long-form per week, and start the multilingual channels.
**Two or fewer:** do not scale. Run another 30 days on the same cadence, fixing only the failed criterion. Adding volume to a broken system just produces more failures faster.
