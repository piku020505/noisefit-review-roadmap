"""Builds docs/index.html from outputs/. Run after analysis.py."""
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
        "bench": pd.read_csv(OUT / "benchmark_negative_theme_share.csv", index_col=0).round(1).to_dict("index"),
        "paywall": pd.read_csv(OUT / "paywall_what_people_mention.csv").round(1).to_dict("records"),
        "check": pd.read_csv(OUT / "theme_check.csv").to_dict("records"),
    }
    html = (ROOT / "src" / "page_template.html").read_text().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "index.html").write_text(html)
    print("wrote docs/index.html", len(html) // 1024, "KB")


if __name__ == "__main__":
    main()
