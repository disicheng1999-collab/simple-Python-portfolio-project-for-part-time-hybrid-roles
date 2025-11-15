
"""Generate a plain-text report that combines high-level info."""
from __future__ import annotations

import pandas as pd

from config import CLEANED_FILE, REPORT_FILE
from scripts.utils import ensure_dir


def main() -> None:
    print(f"Loading cleaned data from: {CLEANED_FILE}")
    df = pd.read_csv(CLEANED_FILE)

    lines: list[str] = []
    lines.append("Data Report")
    lines.append("===========\n")

    lines.append(f"Number of rows: {len(df)}")
    lines.append("Columns: " + ", ".join(df.columns))
    lines.append("")

    # Example: value counts for city
    if "city" in df.columns:
        lines.append("City distribution:")
        lines.append(str(df["city"].value_counts()))
        lines.append("")

    # Example: average score by city
    if {"city", "score"}.issubset(df.columns):
        lines.append("Average score by city:")
        lines.append(str(df.groupby("city")["score"].mean()))
        lines.append("")

    ensure_dir(REPORT_FILE.parent)
    REPORT_FILE.write_text("\n".join(lines), encoding="utf-8")
    print(f"Report written to: {REPORT_FILE}")


if __name__ == "__main__":
    main()
