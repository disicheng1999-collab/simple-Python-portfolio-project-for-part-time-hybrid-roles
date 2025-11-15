
"""Compute basic statistics for the cleaned dataset."""
from __future__ import annotations

import pandas as pd

from config import CLEANED_FILE, SUMMARY_FILE
from scripts.utils import ensure_dir


def main() -> None:
    print(f"Loading cleaned data from: {CLEANED_FILE}")
    df = pd.read_csv(CLEANED_FILE)

    summary = df.describe(include="all")
    print("\n=== Summary Statistics ===")
    print(summary)

    ensure_dir(SUMMARY_FILE.parent)
    SUMMARY_FILE.write_text(str(summary), encoding="utf-8")
    print(f"\nSummary written to: {SUMMARY_FILE}")


if __name__ == "__main__":
    main()
