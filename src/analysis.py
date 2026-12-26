"""From app reviews to a roadmap: what is dragging NoiseFit's Play Store rating, and what to fix first.

Data: public Google Play reviews (Hugging Face: lara-popovic/google_play_store_reviews, all_reviews.csv),
2021-2025. NoiseFit is the companion app for Noise smartwatches. Samsung Health, Google Fit and Fitbit
are used as a benchmark with the same theme rules.
Run:  python src/analysis.py data/all_reviews.csv
"""
import json
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from themes import THEMES  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
APPS = {"com.noisefit": "NoiseFit", "com.sec.android.app.shealth": "Samsung Health",
        "com.google.android.apps.fitness": "Google Fit", "com.fitbit.FitbitMobile": "Fitbit"}
RECENT = "2024-07-01"   # first half-year in which "Gold" subscription complaints appear
EARLY_END = "2023-01-01"
PAYWALL_WORDS = r"\bgold\b|subscri\w*|membership|premium|unlock\w*|additional payment|pay(?:ing)? for"
LOCKED_FEATURES = {
    "Watch faces, custom photo or wallpaper": r"watch ?faces?|dials?\b|wallpaper|photo|picture|image|custom",
    "Sleep and health data": r"sleep|heart|spo2|health|stress",
    "Calling and contacts": r"contact|calling|\bcalls?\b",
    "Ads in the app": r"\bads?\b|advert",
    "Workouts and sports modes": r"workout|sport|exercise",
    'Says "I already paid for the watch"': r"(?:bought|purchased|paid for|buy(?:ing)?) (?:the |a |this |my )?(?:watch|product|device)|already (?:paid|bought|purchased)",
}


def load(path):
    d = pd.read_csv(path, usecols=["content", "score", "thumbsUpCount", "at", "replyContent", "appId"])
    d = d[d["appId"].isin(APPS)].copy()
    d["app"] = d["appId"].map(APPS)
    d["at"] = pd.to_datetime(d["at"])
    d["half"] = d["at"].dt.year.astype(str) + " H" + ((d["at"].dt.month > 6) + 1).astype(str)
    low = d["content"].fillna("").str.lower()
    for t, p in THEMES.items():
        d[t] = low.str.contains(p, regex=True)
    d["mentions_paywall"] = low.str.contains(PAYWALL_WORDS, regex=True)
    d["negative"] = d["score"] <= 2
    return d


def main(path):
    OUT.mkdir(exist_ok=True)
    d = load(path)
    themes = list(THEMES)
    nf = d[d["app"] == "NoiseFit"]
    neg = nf[nf["negative"]]

    by_half = (nf.groupby("half").agg(reviews=("score", "size"), avg_rating=("score", "mean"),
                                      one_star_pct=("score", lambda s: 100 * (s == 1).mean()),
                                      paywall_mentions=("mentions_paywall", "sum")).reset_index())
    by_half.to_csv(OUT / "rating_by_half.csv", index=False, float_format="%.3f")

    share_half = (neg.groupby("half")[themes].mean() * 100).T
    share_half.to_csv(OUT / "theme_share_by_half.csv", float_format="%.2f")

    early, recent = neg[neg["at"] < EARLY_END], neg[neg["at"] >= RECENT]
    rows = []
    for t in themes:
        m = nf[nf[t]]
        rows.append({
            "theme": t,
            "share_of_negative_all_pct": 100 * neg[t].mean(),
            "share_of_negative_2021_22_pct": 100 * early[t].mean(),
            "share_of_negative_since_jul_2024_pct": 100 * recent[t].mean(),
            "change_pts": 100 * (recent[t].mean() - early[t].mean()),
            "one_star_reviews_since_jul_2024": int(((nf["at"] >= RECENT) & nf[t] & (nf["score"] == 1)).sum()),
            "avg_rating_when_mentioned": m["score"].mean(),
            "helpful_votes_on_negative": int(neg.loc[neg[t], "thumbsUpCount"].sum()),
        })
    summary_t = pd.DataFrame(rows).sort_values("one_star_reviews_since_jul_2024", ascending=False)
    summary_t.to_csv(OUT / "theme_summary.csv", index=False, float_format="%.2f")

    # Shares move when a new topic floods in, so repeat them on reviews that mention neither watch faces nor the paywall.
    other = ~(neg["Watch faces & paywall"] | neg["mentions_paywall"])
    e_o, r_o = early[other.loc[early.index]], recent[other.loc[recent.index]]
    rest = pd.DataFrame([{"theme": t, "share_2021_22_pct": 100 * e_o[t].mean(), "share_since_jul_2024_pct": 100 * r_o[t].mean(),
                          "reviews_2021_22": len(e_o), "reviews_since_jul_2024": len(r_o)}
                         for t in themes if t != "Watch faces & paywall"])
    rest.to_csv(OUT / "theme_share_without_paywall.csv", index=False, float_format="%.2f")

    bench = (d[d["negative"]].groupby("app")[themes].mean() * 100).T
    bench.to_csv(OUT / "benchmark_negative_theme_share.csv", float_format="%.2f")
    totals = d.groupby("app").agg(reviews=("score", "size"), avg_rating=("score", "mean"),
                                  negative_pct=("negative", lambda s: 100 * s.mean()))
    totals.to_csv(OUT / "benchmark_totals.csv", float_format="%.3f")

    pay = nf[(nf["at"] >= RECENT) & nf["mentions_paywall"]]
    low = pay["content"].str.lower()
    feats = pd.DataFrame([{"what_people_mention": k, "share_pct": 100 * low.str.contains(p, regex=True).mean()}
                          for k, p in LOCKED_FEATURES.items()]).sort_values("share_pct", ascending=False)
    feats["paywall_reviews"] = len(pay)
    feats.to_csv(OUT / "paywall_what_people_mention.csv", index=False, float_format="%.2f")

    replied = nf[nf["replyContent"].notna()]
    first = by_half[by_half["paywall_mentions"] >= 20]["half"].iloc[0]
    summary = {
        "noisefit_reviews": int(len(nf)), "noisefit_negative": int(len(neg)),
        "period": f"{nf['at'].min().date()} to {nf['at'].max().date()}",
        "first_half_with_20plus_paywall_mentions": first,
        "paywall_reviews_since_jul_2024": int(len(pay)),
        "paywall_reviews_avg_rating": round(pay["score"].mean(), 2),
        "paywall_share_of_negative_2021_22_pct": round(100 * early["mentions_paywall"].mean(), 1),
        "paywall_share_of_negative_since_jul_2024_pct": round(100 * recent["mentions_paywall"].mean(), 1),
        "reviews_since_jul_2024": int((nf["at"] >= RECENT).sum()),
        "negative_since_jul_2024": int(len(recent)),
        "reply_rate_pct": round(100 * len(replied) / len(nf), 1),
        "distinct_reply_texts": int(replied["replyContent"].nunique()),
        "replied_reviews": int(len(replied)),
        "top5_reply_texts_cover": int(replied["replyContent"].value_counts().head(5).sum()),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2))
    pd.set_option("display.width", 220)
    print(json.dumps(summary, indent=2))
    print(by_half.round(2).to_string(index=False))
    print(summary_t.round(1).to_string(index=False))
    print(rest.round(1).to_string(index=False))
    print(bench.round(1).to_string())
    print(totals.round(2).to_string())
    print(feats.round(1).to_string(index=False))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ROOT / "data" / "all_reviews.csv")
