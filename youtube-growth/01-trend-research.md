# 01 — Trend Research (July 2026)

Research snapshot behind every decision in this plan. Refresh monthly; algorithm behaviour is moving fast.

---

## 1. How the Shorts algorithm behaves right now

Shorts ranking is now a **separate recommendation system** from long-form, evaluated in a swipe feed rather than a browse feed. Consistent reporting across 2026 creator analyses points to the same pipeline:

**Stage 1 — Seed test (first ~15–30 min).**
A new Short is shown to a small cohort (commonly reported at roughly 50–500 impressions) picked for topic affinity. The dominant signal is *early retention*: how many people don't reflexively swipe in the first second or two.

**Stage 2 — Velocity gate (first ~2 hours).**
If the seed cohort holds, the system escalates. What matters here is **rate**, not total: views accumulating fast beat the same views collected slowly. Completion rate and re-watches drive the escalation decision.

**Stage 3 — Cross-surface fan-out.**
High-retention Shorts get planted on the home feed and beside long-form watch pages. This is where the big numbers come from.

**Practical consequence:** most of the outcome is decided within two hours of publishing. Publishing at the right hour and having the right first frame matters more than anything you do after upload.

### Ranking signals, heaviest first (2026 consensus)

| Signal | Weight | Note |
|---|---|---|
| Early retention (0–2s hold) | ★★★★★ | The gate everything else sits behind |
| Completion / avg % viewed | ★★★★★ | >50 % is strong, <30 % kills distribution |
| Re-watches / loops | ★★★★☆ | Replays count as views and as satisfaction |
| Shares | ★★★★☆ | Now outweighs likes; a low-like/high-share Short beats the reverse |
| Genuine comments | ★★★☆☆ | One-word comments ("🔥", "real") are discounted |
| Likes | ★★☆☆☆ | Devalued after years of engagement botting |
| Shorts → long-form bridge | ★★★★☆ | Channels whose Shorts viewers never bridge get throttled |
| Keyword relevance (title/desc/spoken audio) | ★★★☆☆ | Feeds topic classification and Shorts search |
| Subscriber count | ★☆☆☆☆ | Barely a factor — good news for a new channel |

### Length
The reported 2026 sweet spot is **22–45 seconds**, with 15–30s giving the highest raw completion. Sub-15s Shorts struggle to accumulate enough watch time to signal anything; 60s+ Shorts bleed completion. The 3-minute ceiling exists but is a trap for a growth phase.
→ **This plan targets 22–40s per Short**, with a couple of 45s outliers where the story needs it.

### The first frame
The old "3-second hook" rule is now generous. The swipe decision is reflexive and lands at or before the 1-second mark. The winning pattern is **multimodal stacking**: visual pattern interrupt + bold on-screen text + spoken keyword all firing on frame one, so the promise lands before the first sentence finishes.

### Duplicate-pattern risk
Faceless channels report two suppression patterns: avatar-face detection and duplicate-pattern clustering. Channels that use one voice, one palette and one hook structure on every upload get bucketed. **Mitigation baked into this plan:** rotate 4 voice profiles, 3 visual style blocks, and 6 hook archetypes across the 30 uploads.

### Watermarks
Re-uploaded watermarked TikTok/Reels content loses a large share of reach. Always export clean masters and post natively per platform.

---

## 2. Format trends that are working on Shorts

| Format | Why it's hot | Best length | Fit for us |
|---|---|---|---|
| **Curiosity-gap explainer** ("Why your brain does X") | Universal hook, infinite topic supply | 25–35s | ★★★★★ core format |
| **"I tested / I gave it 24 hours"** | Built-in open loop + proof | 30–45s | ★★★★★ |
| **Myth-bust / correction** | Comment-bait, high share rate | 20–30s | ★★★★☆ |
| **Numbered micro-list (3 things)** | High completion, easy to loop | 25–35s | ★★★★☆ |
| **Screen-record demo with big captions** | Native to tech, credible | 30–45s | ★★★★☆ |
| **News reaction within 24h of a story** | Rides freshness boost | 20–30s | ★★★☆☆ (2–3/month) |
| **"Did you know" facts** | Easiest to make, most saturated | 20–35s | ★★☆☆☆ (avoid as staple) |

**Niche demand read:** faceless AI/tech explainers, "why your brain does X" psychology hooks, and finance/tech-adjacent content sit at the top of both demand and RPM. Entertainment carries the largest raw view share, but tech/finance carries multiples of the RPM (finance short-form CPM is reported around $4.50/1k vs. general entertainment far below). AI-narrated edutainment is one of the fastest-growing categories on the platform.

**Trending search topics with real momentum (July 2026):** agentic orchestration, AI personal assistants, AI observability, responsible AI / AI ethics, answer engine optimization, small language models, context engineering, browser agents, AI governance, CLI coding agents, MCP. Several of these are showing multi-thousand-percent search growth — meaning the *audience is already searching and the supply of good 30-second explanations is thin*.

---

## 3. The strategic read for this channel

The repo this channel supports — a multilingual AI agent for automation, coding, research and productivity — sits exactly on top of the highest-momentum, thinnest-supply topic cluster on the platform right now.

**The gap we're attacking:** almost all agentic-AI content is either (a) 20-minute talking-head podcasts, or (b) hype Shorts with no substance. Nobody is reliably shipping *30-second, technically correct, genuinely useful* agent explainers. That's the opening.

**Three bets:**

1. **Edutainment over hype.** Every Short teaches one true, checkable thing. This is what earns shares and real comments — the two signals still worth anything.
2. **Shorts as the top of a funnel, not the whole business.** Shorts RPM is roughly a tenth to a twentieth of long-form. The money and the durable audience are in long-form; Shorts are the acquisition channel. Hence four long-form anchors in the 30-day plan and a bridge line in every script.
3. **Multilingual repurposing as unfair advantage.** The same 30 scripts, re-voiced into Spanish/Hindi/Arabic/Portuguese, are 120 more Shorts against far less competition. Phase 2 — noted in the schedule, not executed in month 1.

**What we are deliberately not doing:** trending-audio dance formats, reaction bait, clickbait that the video doesn't pay off (satisfaction surveys punish it), daily news chasing (unsustainable solo), and buying views (cold non-watching views tank the completion signal the algorithm reads).

---

## 4. Sources consulted

- Shopify — *How the YouTube Algorithm Works in 2026* (ranking-signal comparison across long-form / Shorts / search)
- ReelForge AI — *How the YouTube Shorts Algorithm Works in 2026* (three-stage distribution, signal weighting, duplicate clustering)
- Likes.io — *YouTube Shorts Algorithm 2026* (cold-start cohort size, bridge-to-long-form metric, watermark penalty)
- quso.ai — *The YouTube Shorts Algorithm: 2026 Guide* (sequential gates, swipe-away rate)
- Metricool, Riverside, Epidemic Sound — Shorts algorithm explainers (metadata, consistency, cross-posting)
- vidIQ — *Viral Hooks for YouTube Shorts 2026* (1-second hook reality, multimodal stacking)
- Virvid / OutlierKit / r/ReelFarmer 2026 niche tier lists (format table, faceless niche demand and RPM)
- Exploding Topics — *Top Trending Topics, July 2026* (search-growth data for AI subtopics)
- Firecrawl — *Top 13 Agentic AI Trends to Watch in 2026* (topic supply for the AI pillar)
