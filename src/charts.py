"""Static charts for the README and memo. Run after analysis.py."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT, CH = ROOT / "outputs", ROOT / "charts"
INK, INK2, GRID, MUTED = "#191919", "#666666", "#e6e6e6", "#b8b8b8"
VIOLET, RED = "#6a4ce2", "#ec4647"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": MUTED,
                     "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2})


def clean(ax, grid="y"):
    ax.grid(axis=grid, color=GRID, lw=0.8); ax.set_axisbelow(True); ax.tick_params(length=0)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)


def timeline():
    h = pd.read_csv(OUT / "rating_by_half.csv")
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(9, 6), dpi=200, sharex=True, gridspec_kw={"height_ratios": [3, 2]})
    x = range(len(h))
    a1.plot(x, h["avg_rating"], color=VIOLET, lw=2, marker="o", ms=5)
    for i, v in enumerate(h["avg_rating"]):
        a1.text(i, v + 0.12, f"{v:.1f}", ha="center", fontsize=9, color=INK)
    a1.set_ylim(1, 4); a1.set_ylabel("Average stars in the sample"); clean(a1)
    a2.bar(x, h["paywall_mentions"], color=[RED if v >= 20 else MUTED for v in h["paywall_mentions"]], width=0.6)
    for i, v in enumerate(h["paywall_mentions"]):
        a2.text(i, v + 4, str(int(v)), ha="center", fontsize=9, color=INK)
    a2.set_ylabel("Reviews mentioning\nGold / subscription"); a2.set_ylim(0, 185); clean(a2)
    a2.set_xticks(list(x), h["half"], fontsize=9)
    i = h.index[h["half"] == "2024 H2"][0]
    a1.axvspan(i - 0.5, len(h) - 0.5, color="#fdeeee", zorder=0); a2.axvspan(i - 0.5, len(h) - 0.5, color="#fdeeee", zorder=0)
    a1.text(i - 0.35, 3.7, "Gold subscription complaints begin", fontsize=9.5, color=RED, weight="bold")
    fig.suptitle("NoiseFit's reviews recovered in 2022, then fell again once features went behind Gold",
                 x=0.02, ha="left", fontsize=12, color=INK, weight="bold")
    a1.set_title("7,581 Google Play reviews, 2021-2025, by half-year. The sample skews negative, so compare periods, not levels.",
                 loc="left", fontsize=8.5, color=INK2)
    fig.tight_layout()
    fig.savefig(CH / "1-rating-and-paywall.png")


def shift():
    t = pd.read_csv(OUT / "theme_summary.csv").sort_values("share_of_negative_since_jul_2024_pct")
    fig, ax = plt.subplots(figsize=(9, 5.4), dpi=200)
    y = range(len(t))
    for i, (a, b) in enumerate(zip(t["share_of_negative_2021_22_pct"], t["share_of_negative_since_jul_2024_pct"])):
        ax.plot([a, b], [i, i], color=MUTED, lw=2, zorder=1)
    ax.scatter(t["share_of_negative_2021_22_pct"], y, color="white", edgecolor=INK2, s=55, zorder=2, label="2021-2022")
    ax.scatter(t["share_of_negative_since_jul_2024_pct"], y, color=VIOLET, s=60, zorder=3, label="Jul 2024 - Dec 2025")
    for i, b in enumerate(t["share_of_negative_since_jul_2024_pct"]):
        ax.text(max(b, t["share_of_negative_2021_22_pct"].iloc[i]) + 1.5, i, f"{b:.0f}%", va="center", fontsize=9, color=INK)
    ax.set_yticks(list(y), t["theme"], fontsize=9.5)
    ax.set_xlim(0, 68); ax.set_xlabel("Share of 1-2 star reviews that mention the theme, %"); clean(ax, "x")
    ax.legend(frameon=False, loc="lower right", fontsize=9)
    fig.suptitle("Watch-face and paywall complaints rose 41 points and squeezed the share of everything else",
                 x=0.02, ha="left", fontsize=12, color=INK, weight="bold")
    ax.set_title("NoiseFit 1-2 star reviews. With watch-face and paywall reviews set aside, pairing is flat (48% to 50%) and sync still falls (30% to 16%).",
                 loc="left", fontsize=8.5, color=INK2)
    fig.tight_layout()
    fig.savefig(CH / "2-theme-shift.png")


def bench():
    b = pd.read_csv(OUT / "benchmark_negative_theme_share.csv", index_col=0)
    keep = ["Pairing & connection", "Watch faces & paywall", "Customer support", "Notifications", "Data not syncing"]
    b = b.loc[keep[::-1]]
    fig, ax = plt.subplots(figsize=(9, 4.4), dpi=200)
    for i, (theme, r) in enumerate(b.iterrows()):
        peers = r.drop("NoiseFit")
        ax.plot([peers.min(), peers.max()], [i, i], color="#e3e3e3", lw=8, solid_capstyle="round", zorder=1)
        ax.scatter(peers, [i] * len(peers), color=MUTED, s=40, zorder=2)
        ax.scatter([r["NoiseFit"]], [i], color=VIOLET, s=80, zorder=3)
        ax.text(r["NoiseFit"] + 1.5, i + 0.22, f"NoiseFit {r['NoiseFit']:.0f}%", fontsize=9, color=INK, weight="bold")
    ax.set_yticks(range(len(b)), b.index, fontsize=9.5); ax.set_xlim(0, 58)
    ax.set_xlabel("Share of 1-2 star reviews that mention the theme, %"); clean(ax, "x")
    fig.suptitle("NoiseFit draws more pairing, paywall and support complaints than the big health apps",
                 x=0.02, ha="left", fontsize=12, color=INK, weight="bold")
    ax.set_title("Grey: Samsung Health, Google Fit and Fitbit, same theme rules, 2021-2025.", loc="left", fontsize=8.5, color=INK2)
    fig.tight_layout()
    fig.savefig(CH / "3-benchmark.png")


if __name__ == "__main__":
    CH.mkdir(exist_ok=True)
    timeline(); shift(); bench()
