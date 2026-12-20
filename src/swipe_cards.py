"""Picks the review cards for the swipe game: real NoiseFit 1-2 star reviews that match exactly one theme.
Only the review text, star rating and month are kept (no reviewer names). Run after analysis.py:
    python src/swipe_cards.py data/all_reviews.csv"""
import json
import sys
from pathlib import Path

from analysis import load
from themes import THEMES

ROOT = Path(__file__).resolve().parents[1]
PILES = [  # (pile shown in the game, theme in themes.py, cards)
    ("paywall", "Watch faces & paywall", 4),
    ("pairing", "Pairing & connection", 3),
    ("sync", "Data not syncing", 2),
    ("other", "Slow, crashes, blank screens", 1),
    ("other", "Login & account errors", 1),
    ("other", "Health metrics (sleep, HR, steps)", 1),
]


def main(path):
    d = load(path)
    n = d[(d["app"] == "NoiseFit") & d["negative"]].copy()
    n["themes_hit"] = n[list(THEMES)].sum(axis=1)
    n["len"] = n["content"].str.len()
    ok = (n["themes_hit"] == 1) & n["len"].between(60, 230) & ~n["content"].str.contains(r"\d{6,}|@|http", regex=True)
    cards = []
    for pile, theme, k in PILES:
        c = n[ok & n[theme]].sort_values("at", ascending=False).head(k)
        for _, r in c.iterrows():
            cards.append({"pile": pile, "theme": theme, "text": r["content"].strip(), "stars": int(r["score"]), "month": r["at"].strftime("%b %Y")})
    order = [0, 4, 7, 1, 9, 5, 2, 10, 8, 3, 6, 11]  # fixed shuffle so piles are mixed
    cards = [cards[i] for i in order]
    (ROOT / "outputs" / "swipe_cards.json").write_text(json.dumps(cards, indent=1, ensure_ascii=False))
    print(len(cards), "cards")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ROOT / "data" / "all_reviews.csv")
