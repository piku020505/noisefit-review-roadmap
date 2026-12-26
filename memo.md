# From app reviews to a roadmap: NoiseFit

**To:** product lead, NoiseFit app
**Question:** What's dragging the app's reviews down right now, and what should the next quarter's roadmap fix first?
**Data:** 7,581 public Google Play reviews of NoiseFit, the companion app for Noise smartwatches, from January 2021 to December 2025. For benchmarking, I used reviews of Samsung Health (4,962), Google Fit (4,508) and Fitbit (738) from the same dataset. It's a sample that skews negative for every app (66 to 80% of reviews are 1 or 2 stars), so I compare periods and apps with each other, not with the store rating.

## What changed

NoiseFit's reviews improved through 2021 and peaked in the first half of 2022, then settled at about 2 stars. In the second half of 2024 something new appeared. Reviews mentioning "Gold", subscriptions or membership went from 2 in the first half of 2024 to 155 in the second half, then 151 and 94 in the two halves of 2025. Over the same period the average rating in the sample slipped from 2.0 to 1.6.

![Rating and paywall mentions](charts/1-rating-and-paywall.png)

The mix of complaints shifted with it:

| Share of 1-2 star reviews that mention... | 2021-2022 | Jul 2024 - Dec 2025 | Change |
|---|---|---|---|
| Watch faces & paywall | 17% | **57%** | +41 pts |
| Pairing & connection | 47% | 27% | −20 pts |
| Data not syncing | 29% | 10% | −19 pts |
| Notifications | 17% | 4% | −12 pts |
| Slow, crashes, blank screens | 15% | 5% | −10 pts |
| Customer support | 13% | 12% | about the same |

![Theme shift](charts/2-theme-shift.png)

The first row covers any mention of watch faces or the paywall. Counting only reviews that mention Gold, a subscription or paying to unlock something, the share went from 0.4% to 41%.

The other rows need care. When one topic floods in, every other share shrinks, even if nothing was fixed. So I repeated the comparison on the reviews that mention neither watch faces nor the paywall (2,684 before, 377 after):

| Share of the remaining 1-2 star reviews | 2021-2022 | Jul 2024 - Dec 2025 |
|---|---|---|
| Pairing & connection | 48% | 50% |
| Data not syncing | 30% | 16% |
| Notifications | 17% | 7% |
| Slow, crashes, blank screens | 13% | 7% |
| Customer support | 15% | 21% |

**Take-away:** sync, notifications and crashes did improve. Pairing didn't. The biggest new source of 1-star reviews is the decision to put watch-face customisation behind Gold. Of the 400 reviews since July 2024 that mention the paywall, 78% are about watch faces, a custom photo or the wallpaper, and 18% make the point that they already paid for the watch. These reviews average 1.35 stars.

## Benchmark against the big health apps

Over 2021-2025, NoiseFit draws far more pairing complaints than Samsung Health, Google Fit or Fitbit (43% of its 1-2 star reviews, against 7 to 23%). It also draws more watch-face and paywall complaints (24%, against 1 to 14%) and more support complaints (14%, against 2 to 7%). On sync it sits in the middle (24%, against 14 to 50%).

![Benchmark](charts/3-benchmark.png)

## Roadmap, ranked by 1-star reviews since July 2024

Reach and severity come from the data. The effort column is my own estimate as a PM, not a measured number.

| # | Bet | 1-star reviews since Jul 2024 | Trend | Effort (my estimate) |
|---|---|---|---|---|
| 1 | **Make basic watch-face customisation free again** (your own photo plus the standard library). Keep Gold for premium faces and extras | 426 | +41 pts | Small: a pricing and entitlement change |
| 2 | **Keep investing in pairing reliability**: in-app pairing diagnostics and a guided re-pair flow | 209 | flat once paywall reviews are set aside, above peers | Large |
| 3 | **Fix support routing**: in-app tickets with a visible status in place of "please WhatsApp us" | 101 | 15% to 21% once paywall reviews are set aside, 2 to 9× the peers | Medium |
| 4 | Watch: hardware fault complaints are creeping up (4.5% → 8.4%) | 66 | +4 pts | For the hardware team |

On #3: the team replies to 81% of reviews, but 5 reply templates cover 875 of the 6,133 replies. Replying isn't the gap. Fixing the issue is.

## PRD: free basics, paid extras

**Problem.** Since Gold launched, watch-face and paywall complaints went from 17% to 57% of 1-2 star reviews. Most of them are about customising the watch face with your own photo, a feature buyers see as part of the watch they already paid for.

**Goal.** Win back trust on the most visible feature without giving up the Gold revenue that pays for premium content.

**Users.** New and existing Noise watch owners who want to personalise their watch, which is the first thing many of them try after pairing.

**What changes**
- Free: setting your own photo as the watch face, and the standard face library for your model.
- Gold: premium and designer faces, animated faces, and any new extras.
- A clear "what's free / what's Gold" screen before any paywall appears. No paywall on the first-run setup path.

**How we'll know (metrics)**
- Primary: the share of new 1-2 star reviews that mention watch faces or the paywall (57% since July 2024).
- Secondary: the average rating of new reviews, and the in-app rating prompt score.
- Guardrails: Gold conversion and Gold revenue per active user. These aren't in public data, so the finance baseline is set before launch.

**Experiment.** Randomise by new watch activation: half see free basics, half see the current paywall, for 4 to 6 weeks. Compare the in-app rating prompt score, 30-day app retention and Gold conversion. Ship to everyone if ratings and retention improve and Gold revenue per user stays inside the agreed guardrail.

**Risks and open questions**
- Gold revenue could drop. The test is there to put a number on that before rollout.
- Some older watches may not support custom photo faces at all. Check the device list before promising the feature.
- Store reviews lag behind the change, so use the in-app prompt as the fast read.

## How the themes were tagged, and how far to trust them

I built a keyword dictionary for 11 themes by reading samples of 1-2 star reviews, then checked it by hand on two random samples of 40 negative reviews. 88% and 86% of the assigned tags were correct. Most errors came from words used in passing ("connect with customer care", an "update notification"). Some misses remain, like "data is gone". Treat the shares as a reliable ranking with a few points of noise, not exact counts. The patterns are in `src/themes.py` and the check results are in `outputs/theme_check.csv`.

## Limits

- This is a sample of reviews with an unknown sampling method, and it skews negative. The store's own rating is higher.
- Reviews show what people complain about, not how many users are affected or how much revenue a fix would bring in.
- The Gold launch date is inferred from when complaints first appear, not taken from release notes.
