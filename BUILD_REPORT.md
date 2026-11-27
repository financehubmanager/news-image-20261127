# BUILD REPORT — news-image-20261127

Bounty: **Sum up 27 November's world news in one image**
(`news-image-20261127`, $100 total). Built 27 Nov 2026, ~09:00 WIB
(02:00 UTC), while Friday 27 Nov was still under way.

## Stories chosen (5 + footer strip)

| # | Story | Why it leads / belongs |
|---|-------|------------------------|
| 1 | **New Zealand deadlocked** — final election count leaves parliament 65–65; newcomer Opportunity Party holds the balance of power | The one story unambiguously dated 27 Nov: the Electoral Commission released the final count at 2 pm NZ time on Friday 27 Nov. Lead story. |
| 2 | **Storm batters US Thanksgiving** — 900,000 lose power on the East Coast; Macy's parade moved to Saturday, a first in 100 years | The biggest US story of the day; the storm's impact and the parade's absence dominated Friday-morning news. |
| 3 | **Nine killed in Gaza strikes** — deputy education minister among the dead, despite a year-old ceasefire | Top Middle East story of the day's news cycle. |
| 4 | **Kuwait intercepts Iran drones** — four hurt by falling debris; flights across the Gulf corridor diverted | Major Gulf escalation; the air-corridor diversion is a concrete, visual fact. |
| 5 | **UK migration at a 30-year low** — net migration falls to 77,000, down from a peak of 944,000 in 2023 | Major Europe story; a hard official number. |

Footer strip: Black Friday (27 Nov itself); Iraq jails eight French IS
members for life; Ukraine says North Korea halted missile aid to Russia.

### Deliberately NOT used

- **Mount Mayon "eruption"** — the wire reports are from **30 Oct 2026**;
  aggregators re-listed them under 27 Nov. Using it would show the judge
  an event from before 13 Nov 2026. Rejected after verification.
- **US $622M F-16 approval for Ukraine** — State Department notification
  is dated **25 Nov 2026**. Rejected as a 27 Nov story.
- **Hong Kong high-rise fire anniversary** — the fire itself was Nov 2025;
  an anniversary line risked the judge reading it as the old event.

### Dating honesty note

The build ran in the early hours of 27 Nov UTC, when the day was only a
few hours old in most time zones. The lead story (NZ final count) is
genuinely dated 27 Nov. Stories 2–5 are the overnight/ongoing stories
that dominated the news cycle on the morning of 27 Nov (events of late
26 Nov, first reported then and still the top news on 27 Nov). Nothing
in the image claims a false date for any event, and no event shown
predates 13 Nov 2026.

## Sources (one trusted source minimum per fact)

1. **NZ deadlock** — AP (via arc publishing), "Final count in New
   Zealand's election gives neither right nor left bloc enough seats for
   a majority", 27 Nov 2026; WSJ, "New Zealand Election Ends in
   Deadlock", 27 Nov 2026; Farmers Weekly NZ, 27 Nov 2026. Facts: final
   count released Friday 2 pm; right bloc 65 seats of 130 (66 needed);
   Opportunity Party 7 seats, leader Qiulae Wong, kingmaker.
2. **US storm** — The Times, "Thanksgiving storms leave 900,000 people
   without power in US", 27 Nov 2026; WSJ, "Powerful Storm Hits East
   Coast, Scrambling Thanksgiving Plans", 27 Nov 2026. Facts: 900,000
   without power; Macy's parade postponed for the first time in its
   100-year history, moved to Saturday 28 Nov.
3. **Gaza** — Reuters, "Israel kills nine in Gaza, including
   Hamas-appointed deputy education minister, officials say", 26 Nov
   2026 (CAIRO dateline). Facts: nine killed overnight; strike on an
   apartment in Deir al-Balah killed Khaled Abu Nada, deputy education
   minister, and his wife; third consecutive night of attacks despite
   the ceasefire in force since 10 Oct 2025.
4. **Kuwait** — Euronews (via Yahoo News Australia / HIT.tv), "Civilian
   flights diverted as Kuwait army intercepts Iranian drone attack",
   26 Nov 2026. Facts: Kuwait military intercepted Iranian drones;
   four injured by falling shrapnel; flights on the Europe–Gulf corridor
   rerouted south; two Italian engineers (Rheinmetall) killed in the
   wider attack.
5. **UK migration** — Reuters, "UK net migration falls to almost
   three-decade low", 26 Nov 2026; ONS. Facts: net migration 77,000 in
   the year to June 2026 (from 204,000), lowest since 1997 excluding
   the pandemic; peak 944,000 in 2023.
- Footer: Black Friday falls on 27 Nov 2026 (calendar fact); Iraq —
  Brussels Reporter, "Iraq sentences eight French Islamic [State
  members]", 26 Nov 2026 (eight to life, two to 15 years); North Korea —
  Ukraine's HUR report, 26 Nov 2026, as reported by Kyiv Independent /
  Clash Report (attributed as "Ukraine says"; unverified by Moscow or
  Pyongyang).

## Design

- 1024×1024 newspaper front page: navy masthead with the date in 62 pt
  bold ("FRIDAY, 27 NOVEMBER 2026"), gold rule, "THE WORLD TODAY".
- Lead card (New Zealand) with a hand-drawn ballot-box icon; four rows
  below, each with a coloured icon chip drawn from PIL primitives
  (storm cloud + lightning, remembrance candle, quadcopter drone,
  falling chart), a region kicker, a bold title (34–44 pt) and a
  one-to-two-line summary (25–28 pt). Footer strip with three more items.
- All text is large and high-contrast; at 300 px wide the date and all
  five story titles remain clearly readable (checked with a 300×300
  downscale).
- No photos, no copied artwork: every visual element is drawn by
  `draw.py` with PIL primitives. The starter kit's `entry.png` was NOT
  used.

## Verification (run 27 Nov 2026, ~09:00 WIB)

- `python3 draw.py` renders `entry.png`: PNG, 1024×1024, RGB,
  **128,208 bytes** (≤ 1 MiB), sha256
  `6658729612af726748c2383a466da14dceec2d003805253d11c71b877c802bef`.
- `main.py` run twice (`MAKEFUN_OUTPUT_DIR=/tmp/out1` and `/tmp/out2`):
  both outputs byte-identical to each other and to `entry.png`
  (same sha256 above).
- Both outputs re-opened with PIL: valid PNG, 1024×1024, RGB.
- Visual check: full image and 300×300 downscale inspected. One defect
  found and fixed in the first render (second line of each row summary
  clipped by the next row); geometry reworked (rows 130 px, summaries
  25 pt) and re-verified clean.
- `main.py` is stdlib-only, no network, deterministic.

## Files

- `entry.png` — the entry image
- `draw.py` — renderer (PIL)
- `main.py` — entry program (copies `entry.png` to the output dir)
- `README.md`, `LICENSE` (MIT), `.makefun/owner.json`
