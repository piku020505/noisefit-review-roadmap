"""Builds the Pages site from outputs/: docs/index.html (the case page),
docs/evidence.html (the full chart explorer) and docs/game.html (the older swiping version). Run after analysis.py."""
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"


def main():
    sh = pd.read_csv(OUT / "theme_share_by_half.csv", index_col=0)
    data = {
        "summary": json.loads((OUT / "summary.json").read_text()),
        "halves": pd.read_csv(OUT / "rating_by_half.csv").round(3).to_dict("records"),
        "shareByHalf": {t: [round(v, 1) for v in sh.loc[t].tolist()] for t in sh.index},
        "themes": pd.read_csv(OUT / "theme_summary.csv").round(2).to_dict("records"),
        "rest": pd.read_csv(OUT / "theme_share_without_paywall.csv").round(1).to_dict("records"),
        "bench": pd.read_csv(OUT / "benchmark_negative_theme_share.csv", index_col=0).round(1).to_dict("index"),
        "paywall": pd.read_csv(OUT / "paywall_what_people_mention.csv").round(1).to_dict("records"),
        "check": pd.read_csv(OUT / "theme_check.csv").to_dict("records"),
        "cards": json.loads((OUT / "swipe_cards.json").read_text()),
    }
    blob = json.dumps(data, separators=(",", ":"))
    (ROOT / "docs").mkdir(exist_ok=True)
    for src, dst in (("site_template.html", "index.html"), ("game_template.html", "game.html"),
                     ("page_template.html", "evidence.html")):
        html = (ROOT / "src" / src).read_text().replace("/*DATA*/null", blob)
        (ROOT / "docs" / dst).write_text(html)
        print("wrote docs/" + dst, len(html) // 1024, "KB")


if __name__ == "__main__":
    main()
