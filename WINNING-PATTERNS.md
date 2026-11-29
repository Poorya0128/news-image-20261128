# Winning Patterns Analysis — `make.fun` Daily World News (25–27 Nov 2026)

Empirical analysis of all **30 final-judged winning entries** (top 10 across `2026-11-25`, `2026-11-26`, and `2026-11-27`) in `~/workspace/makefun-news28/winners/`. Every metric below is measured across the 30 `1024×1024` images.

---

## 1. Story Count & Geographic / Topical Breadth

- **Total story count**: **31–50 stories** across all 30 winners (mean **39.3**, median **38.5**).
  - Podium sweet spot (`#1–#3`): **31–41 stories** on 26–27 Nov (`26-01`: 31, `26-02`: 38, `26-03`: 41, `27-01`: 40, `27-02`: 41, `27-03`: 35). Above ~43 items, wire text shrinks and density hurts readability at 300 px.
- **Explicit breadth metadata**: **30/30** declare story count, region count (`9–11`), and beat/field count (`16–24`) in the top folio bar.
- **Regional count bar**: **28/30** render a full-width horizontal color-coded bar (`14–20px` tall) near the top showing exact story counts per region.

## 2. Three-Tier Visual Hierarchy & Lead Sizing

- **29/30** enforce a strict **3-tier editorial hierarchy** (never 4 leads + 31 plain lines):
  - **Tier 1 (Hero Leads)**: **3–4** dominant top cards (`240–320px` wide × `230–280px` tall, occupying ~24–27% of canvas height).
    - Illustration height: `90–135px` (width `240–320px`).
    - Bold serif headline: `15–22px` (2–3 lines).
    - Body summary + named sources: `10.5–12.5px` (2–4 lines).
    - **`WHY IT MATTERS` synthesis line**: present in **20/30** winners overall and **100% of 26–27 Nov top-3 podium finishers** (`9.5–10.5px` bold label + concise takeaway).
  - **Tier 2 (Illustrated Briefs)**: **8–12** secondary illustrated cards arranged in `2×4`, `2×5`, or `3×3` grids (`~185–220px` total band height).
    - Scene size: `55–85px` top banner or `80–100px` side thumbnail.
    - Headline `12–14.5px` bold serif + 1–2 line fact summary (`9.5–11px`).
  - **Tier 3 (Compact Wire Index)**: **18–35** single-line dispatches in 2 columns alongside the world map (`9.5–11px` sans/semi-condensed: colored number badge + bold city/country + fact + source).

## 3. Illustration Count & Visual Craft

- **Illustrated story count**: **100% (30/30)** illustrate **11–15 stories** (mean **12.6**): typically 3–4 Tier-1 hero scenes + 8–12 Tier-2 brief scenes.
- **Art style**: **100%** crisp, bespoke layered flat-vector scenes (zero photographs, zero external bitmaps).
  - Atmospheric sky/backdrop contrast: midnight navy (`#0C2340`–`#1F3B5F`) for night strikes, cyber, space, or financial charts; warm daylight/slate for summits, courts, and architecture.
  - **In-scene stat pills / data overlays**: **27/30** embed high-contrast numeric badges inside the vector scene (`€556bn`, `123 GUILTY`, `+4.2%`, `114.81`, `65 OF 130`), making key figures legible even at `300×300px` preview size.

## 4. Map Size, Placement & Pin Discipline

- **Placement**: **100% (30/30)** place the map in the **bottom band** (26/30 bottom-left, 4/30 bottom-right — never above the hero leads).
- **Dimensions & Canvas Share**: **`250–345px × 125–175px`**, occupying **`3.5%–5.5%`** of the `1024×1024` canvas (mean **~4.6%**).
- **Pin Discipline**: Top winners (`25-03`, `26-01`, `26-03`, `27-01`, `27-02`, `27-03`, `27-06`, `27-07`) draw numbered circular pins **only for the 11–13 illustrated stories** (using tiny `2–3px` unnumbered dots or omitting pins for wire items), preventing Europe/Middle East pin pileups.

## 5. Typography System

- **Masthead Date**: **`44–56px`** Black/Display Serif (`Day DD Month YYYY`), centered or left-anchored with strong horizontal weight so the date is unmistakable at `300px` width.
- **Top Sub-Deck**: `11–13px` italic serif or dark highlight ribbon summarizing the 3–4 lead stories.
- **Tier-1 Headlines**: `15–20px` Bold Serif; **Tier-2 Headlines**: `12–14.5px` Bold Serif.
- **Body & Wire Copy**: `9.8–11.5px` clean Sans / SemiCondensed (`10.2–11.5px` in leads, `9.5–10.5px` in wires).
- **Kickers / Pills / Badges**: `8.0–9.5px` uppercase Bold Sans.

## 6. Color System & Whitespace / Contrast Density

Measured across all 30 `1024×1024` images:
- **Canvas background**: warm newsprint cream `#F6F1E7`–`#FBF8F0` (**24/30** winners).
- **Structural anchor**: deep editorial navy `#0C2340`–`#1F3B5F` (**23/30** winners) for the top folio bar, UTC timeline, and/or mid-page KPI band, paired with crimson (`#A31E32` / `#B91C1C`), brass gold (`#D4A03C` / `#E8B84B`), and emerald/teal (`#0F766E` / `#15803D`).
- **Luminance balance**:
  - Top podium winners cluster tightly at **58%–70% light pixels (`lum > 225`)** and **10%–20% dark pixels (`lum < 60`)** (e.g., `25-02`: 64.4% light / 13.7% dark; `26-01`: 70.0% / 9.3%; `27-01`: 64.0% / 15.0%; `27-02`: 68.0% / 11.6%; `27-03`: 69.7% / 12.7%).
  - Lower-ranked washed-out light templates (`25-06`, `25-07`, `25-08`) drift to **76%–78% light** and **3.6%–4.5% dark**, losing 300 px thumbnail pop.

## 7. Section Structure, Numbers & UTC Timeline

- **Canonical top-to-bottom rhythm**:
  1. Folio Bar (`18–24px`)
  2. Date Masthead + Deck (`56–70px`)
  3. Regional Breadth Bar + UTC Timeline (`34–44px`)
  4. Tier-1 Hero Leads (`230–275px`)
  5. `THE DAY IN NUMBERS` KPI Strip (`40–55px`, either under the masthead or as a high-contrast dark navy + gold mid-page divider as in `25-01` #1 and `26-02` #2)
  6. Tier-2 Illustrated Grid (`185–215px`)
  7. Tier-3 Wire Columns + Compact Bottom Map (`240–295px`)
  8. `DATE CHECK` Box (`34–44px`) + Verification Footer (`18–24px`)
- **UTC Chronology Strip**: present in **26/30** winners (5–8 timestamped events in UTC).
- **KPI / Day-in-Numbers Strip**: present in **28/30** winners (5–7 headline figures with 1-line labels).

## 8. Verification & Date-Check Elements

- **Date Check Box**: **29/30** include an explicit crimson-bordered `DATE CHECK` strip at the bottom confirming all stories occurred or were first reported on the target UTC date AND naming specific **excluded earlier/upcoming stories** (directly satisfying Judge Criterion 1).
- **Epistemic Badges & Sources**: **29/30** mark unverified single-side claims (`CLAIM`/`CLAIMED`) and single-outlet reports (`REPORTED`), define the key in the footer, and cite named outlets on every story (Judge Criterion 4).

## 9. What `#1`s Do That `#10`s Don't

1. **Zero text defects**: No ellipses (`...`) truncating headlines/wires, no overlapping pins, no clipped borders. (`26-10` and `27-04` had visible wire truncation and cramped overlaps.)
2. **Editorial synthesis (`WHY IT MATTERS`)**: Top entries explain *why* each Tier-1 story matters in one crisp line rather than repeating headline facts.
3. **Rich multi-layer editorial scenes vs. generic icons**: `#1`s combine architectural silhouettes, data charts, and crisp stat badges (`27-01`, `27-02`, `26-01`, `25-01`), whereas `#6–#10` often rely on sparse geometric placeholders.
4. **300 px thumbnail contrast**: `#1`s anchor the page with a dark folio bar, dark hero/KPI band, and bold serif masthead so hierarchy reads immediately even shrunk to 300 px.
5. **Original architecture**: Cloned/identical templates cannibalized each other into lower ranks (`27-05`, `27-08`, `27-10` shared a near-identical layout and lost to original #1–#3 compositions).
