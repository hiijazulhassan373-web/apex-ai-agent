#!/usr/bin/env python3
"""
Consistency validator for the YouTube growth system.

Checks that all 30 Shorts line up across every file: ideas table, scripts,
SEO pack, thumbnails and the upload schedule. Run it after any edit.

    python3 youtube-growth/validate.py

Exits 0 if everything is consistent, 1 otherwise.
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).parent
N = 30

IDEAS = ROOT / "03-thirty-viral-ideas.md"
SEO = ROOT / "04-seo-titles-descriptions-hashtags.md"
THUMBS = ROOT / "05-thumbnail-ideas.md"
SCHED = ROOT / "06-30-day-upload-schedule.md"
SCRIPTS = [ROOT / "scripts" / f for f in
           ("shorts-01-10.md", "shorts-11-20.md", "shorts-21-30.md")]

# Style blocks rotate every 8 uploads; long-form anchors land on days 7/14/21/28
# and serve the shorts up to the next anchor.
expected_block = lambda n: "A" if n <= 8 else "B" if n <= 16 else "C" if n <= 24 else "D"
expected_lf = lambda n: 1 if n <= 9 else 2 if n <= 15 else 3 if n <= 21 else 4


def load():
    ideas = {}
    for line in IDEAS.read_text().splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|\s*(.+?)\s*\|\s*(P\d)\s*\|\s*(H\d)\s*\|\s*(\d+)s\s*\|", line)
        if m:
            ideas[int(m[1])] = dict(title=m[2], pillar=m[3], hook=m[4], length=int(m[5]))

    script_text = "".join(p.read_text() for p in SCRIPTS)
    scripts = {
        int(m[1]): dict(title=m[2], pillar=m[3], hook=m[4], length=int(m[5]), day=int(m[6]))
        for m in re.finditer(
            r"^## Short (\d+) — (.+?)\n\*\*(P\d) · (H\d) · (\d+)s · Day (\d+)\*\*",
            script_text, re.M)
    }

    seo_text = SEO.read_text()
    seo = {int(m[1]): m[2] for m in re.finditer(r"^## (\d\d) — (.+?)$", seo_text, re.M)}
    seo_blocks = {int(m[1]): m[0] for m in
                  re.finditer(r"^## (\d\d) — .+?(?=^## |\Z)", seo_text, re.M | re.S)}

    thumbs = {int(m[1]): dict(title=m[2], block=m[3]) for m in
              re.finditer(r"^### (\d\d) — (.+?) · Block ([A-D])$", THUMBS.read_text(), re.M)}

    sched = {int(m[3]): dict(day=int(m[1]), date=m[2], title=m[4], pillar=m[5], slot=m[6])
             for m in re.finditer(
                 r"^\| (\d+) \| (\w{3} \d+ \w{3}) \| (\d\d) \| (.+?) \| (P\d) \| (\d\d:\d\d) \|",
                 SCHED.read_text(), re.M)}

    return ideas, scripts, seo, seo_blocks, thumbs, sched, script_text


def main() -> int:
    ideas, scripts, seo, seo_blocks, thumbs, sched, script_text = load()
    errors: list[str] = []

    for label, coll in (("ideas", ideas), ("scripts", scripts), ("seo", seo),
                        ("thumbnails", thumbs), ("schedule", sched)):
        if len(coll) != N:
            errors.append(f"{label}: found {len(coll)} entries, expected {N}")
        missing = [i for i in range(1, N + 1) if i not in coll]
        if missing:
            errors.append(f"{label}: missing entries {missing}")

    if errors:
        print("\n".join(f"  - {e}" for e in errors))
        return 1

    for n in range(1, N + 1):
        idea, scr, thumb, row = ideas[n], scripts[n], thumbs[n], sched[n]
        block = seo_blocks[n]

        titles = {idea["title"], scr["title"], seo[n], thumb["title"], row["title"]}
        if len(titles) != 1:
            errors.append(f"{n:02d} title mismatch across files: {sorted(titles)}")
        if len({idea["pillar"], scr["pillar"], row["pillar"]}) != 1:
            errors.append(f"{n:02d} pillar mismatch")
        if idea["hook"] != scr["hook"]:
            errors.append(f"{n:02d} hook mismatch: {idea['hook']} vs {scr['hook']}")
        if idea["length"] != scr["length"]:
            errors.append(f"{n:02d} length mismatch: {idea['length']} vs {scr['length']}")
        if not 22 <= scr["length"] <= 45:
            errors.append(f"{n:02d} length {scr['length']}s outside the 22-45s band")
        if scr["day"] != n or row["day"] != n:
            errors.append(f"{n:02d} day numbering mismatch")
        if thumb["block"] != expected_block(n):
            errors.append(f"{n:02d} style block {thumb['block']} != {expected_block(n)}")

        lfs = {int(x) for x in re.findall(r"\[LF(\d)\]", block)}
        if lfs and lfs != {expected_lf(n)}:
            errors.append(f"{n:02d} links to LF{sorted(lfs)}, expected LF{expected_lf(n)}")

        if "**Title:**" not in block:
            errors.append(f"{n:02d} SEO entry has no Title field")
        if len(re.findall(r"\*\*Alt [AB]:\*\*", block)) != 2:
            errors.append(f"{n:02d} SEO entry needs exactly 2 A/B alternates")
        if "**Pinned:**" not in block:
            errors.append(f"{n:02d} SEO entry has no pinned comment")

        tags_m = re.search(r"\*\*Hashtags:\*\* `(.+?)`", block)
        if not tags_m:
            errors.append(f"{n:02d} SEO entry has no hashtags")
        else:
            tags = tags_m[1].split()
            if not 3 <= len(tags) <= 5:
                errors.append(f"{n:02d} has {len(tags)} hashtags, expected 3-5")
            if "#Shorts" not in tags:
                errors.append(f"{n:02d} hashtags missing #Shorts")

        backend = re.search(r"\*\*Tags:\*\* (.+)", block)
        if not backend:
            errors.append(f"{n:02d} SEO entry has no backend tags")
        elif not 8 <= len(backend[1].split(",")) <= 12:
            errors.append(f"{n:02d} has {len(backend[1].split(','))} backend tags, expected 8-12")

        body = re.search(r"^## Short %02d — .+?(?=^## Short |\Z)" % n,
                         script_text, re.M | re.S)[0]
        if "⏱0:00 — FRAME ONE" not in body:
            errors.append(f"{n:02d} script has no FRAME ONE beat")
        if body.count("**VO:**") < 4:
            errors.append(f"{n:02d} script has only {body.count('**VO:**')} VO beats")

    seq = [scripts[i]["pillar"] for i in range(1, N + 1)]
    repeats = [(i + 1, i + 2) for i in range(N - 1) if seq[i] == seq[i + 1]]
    if repeats:
        errors.append(f"consecutive uploads share a pillar: {repeats}")

    if errors:
        print(f"❌ {len(errors)} problem(s) found:\n")
        print("\n".join(f"  - {e}" for e in errors))
        return 1

    lengths = [scripts[i]["length"] for i in range(1, N + 1)]
    print(f"✅ All {N} Shorts consistent across ideas, scripts, SEO, thumbnails and schedule.\n")
    print(f"   Pillars : {dict(sorted(Counter(seq).items()))}")
    print(f"   Hooks   : {dict(sorted(Counter(scripts[i]['hook'] for i in range(1, N + 1)).items()))}")
    print(f"   Length  : avg {sum(lengths) / N:.1f}s (min {min(lengths)}s, max {max(lengths)}s)")
    print(f"   Slots   : {dict(Counter(sched[i]['slot'] for i in range(1, N + 1)))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
