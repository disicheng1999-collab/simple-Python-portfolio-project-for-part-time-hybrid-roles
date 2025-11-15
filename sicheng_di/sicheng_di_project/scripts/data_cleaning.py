
"""Clean the raw CSV data and save a cleaned version."""
from __future__ import annotations

import pandas as pd

from config import RAW_FILE, CLEANED_FILE
from scripts.utils import ensure_dir


def main() -> None:
    print(f"Loading raw data from: {RAW_FILE}")
    df = pd.read_csv(RAW_FILE)

    # Drop rows without a name
    df = df.dropna(subset=["name"])

    # Fill numeric columns with their mean
    for col in ["age", "score"]:
        if col in df.columns:
            df[col] = df[col].fillna(df[col].mean())

    # Standardise city names
    if "city" in df.columns:
        df["city"] = df["city"].astype(str).str.strip().str.title()

    ensure_dir(CLEANED_FILE.parent)
    df.to_csv(CLEANED_FILE, index=False)
    print(f"Cleaned data saved to: {CLEANED_FILE}")


if __name__ == "__main__":
    main()
