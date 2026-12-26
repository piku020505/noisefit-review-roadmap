# From app reviews to a roadmap: NoiseFit

[![From app reviews to a roadmap: NoiseFit](docs/cover.png)](https://piku020505.github.io/noisefit-review-roadmap/)

A product case built on 7,581 public Google Play reviews of NoiseFit, the companion app for Noise smartwatches (2021-2025), benchmarked against Samsung Health, Google Fit and Fitbit. It asks what's dragging the reviews down and what the next roadmap should fix first.

**Short answer:** The new problem is the Gold paywall. In 2021-22 only 0.4% of 1-2 star reviews mentioned it; since July 2024 it's 41%. Older bugs didn't all go away. Sync complaints did fall, but pairing is about where it was: 48% before and 50% now among reviews that don't mention watch faces or the paywall. 78% of the paywall reviews are about watch faces or setting your own photo. The top roadmap bet is to make basic watch-face customisation free again and keep Gold for premium extras. The memo includes the PRD and a test design.

[![Play](https://img.shields.io/badge/%E2%96%B6%20PLAY-Swipe_the_Complaints-ff4f7b?style=for-the-badge)](https://piku020505.github.io/noisefit-review-roadmap/) [![Memo](https://img.shields.io/badge/Read_the_memo_and_PRD-1d1530?style=for-the-badge)](memo.md) [![All cases](https://img.shields.io/badge/All_case_files-ffb300?style=for-the-badge)](https://case-files-pravin.vercel.app/)

**▶ [Play Swipe the Complaints](https://piku020505.github.io/noisefit-review-roadmap/)**: a phone where you swipe 12 real Play Store reviews into complaint piles, then build a 3-item roadmap. Every number in it comes from the analysis in this repo. The full chart explorer is [here](https://piku020505.github.io/noisefit-review-roadmap/evidence.html).

[![Swipe the Complaints gameplay](docs/preview.gif)](https://piku020505.github.io/noisefit-review-roadmap/)

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white) ![matplotlib](https://img.shields.io/badge/matplotlib-11557c) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black) ![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-222?logo=githubpages&logoColor=white)

![Rating and paywall mentions](charts/1-rating-and-paywall.png)

## Roadmap

| # | Bet | 1-star reviews since Jul 2024 | Trend vs 2021-22 |
|---|---|---|---|
| 1 | Make basic watch-face customisation free again | 426 | +41 pts |
| 2 | Pairing reliability: diagnostics and a guided re-pair flow | 209 | flat once paywall reviews are set aside, above peers |
| 3 | Support routing: in-app tickets with a visible status | 101 | flat |
| 4 | Watch hardware faults (for the hardware team) | 66 | +4 pts |

![Theme shift](charts/2-theme-shift.png)

![Benchmark](charts/3-benchmark.png)

## Method

1. **Themes.** I wrote a keyword dictionary of 11 complaint themes (`src/themes.py`) after reading samples of 1-2 star reviews.
2. **Check.** I hand-checked the tags on two random samples of 40 negative reviews: 88% and 86% were correct (`outputs/theme_check.csv`).
3. **Compare.** Theme shares by half-year, before and after the paywall, and against three peer apps tagged with the same rules.
4. **Rank.** The roadmap is ranked by one-star reviews since July 2024, with the trend alongside. Effort is my own estimate as a PM and is labelled as one.

| Path | What it does |
|---|---|
| `src/analysis.py` | Tags themes and builds every table in `outputs/` |
| `src/themes.py` | The theme dictionary |
| `src/charts.py` | The three charts above |
| `src/build_page.py`, `src/game_template.html`, `src/page_template.html` | The interactive page in `docs/` |

```bash
pip install -r requirements.txt
# download all_reviews.csv from Hugging Face (lara-popovic/google_play_store_reviews) into data/
python src/analysis.py data/all_reviews.csv
python src/charts.py
python src/build_page.py
```

## A correction

An earlier version of this case said pairing complaints had improved, because their share of 1-2 star reviews fell from 47% to 27%. That drop came from paywall reviews flooding in and shrinking every other share. `outputs/theme_share_without_paywall.csv` repeats the comparison without them, and pairing doesn't move. The top bet stays the same, and pairing at #2 now matters more.

## Limits

- The review sample skews negative for every app (66 to 80% are 1-2 stars), so the numbers here compare periods and apps. They aren't the store rating.
- Reviews show what people complain about, not how many users are affected or what a fix is worth in revenue. The PRD sets up a test to measure that.
- The Gold launch date is inferred from when complaints first appear, not taken from release notes.
- No raw reviews or reviewer names are committed. The repo has aggregates plus the 12 short review quotes used in the game (text only, no names).

## What I'd do next

1. **Run the test from the PRD.** Make basic watch faces free for a test group, keep a control, and track Gold revenue alongside the in-app rating prompt, so the revenue trade-off has a number before rollout.
2. **Check device support.** Confirm which older watches can show custom photo faces before promising the feature.
3. **Widen the sources.** Add App Store reviews and, if available, support tickets, to see whether the same themes lead outside Google Play.
4. **Re-run every quarter.** The pipeline is cheap to re-run. A quarterly refresh would show whether the paywall share falls after the change and catch the next theme early.

## Other cases in this series

All four, played as games: **[Case Files](https://case-files-pravin.vercel.app/)**

- [Where to open one delivery kitchen in Bangalore](https://github.com/piku020505/bangalore-kitchen-gap) (Founder's office)
- [What late deliveries cost a marketplace](https://github.com/piku020505/olist-late-deliveries) (Strategy & ops)
- [Turning early grocery orders into a weekly habit](https://github.com/piku020505/instacart-habits) (Growth & CRM)
