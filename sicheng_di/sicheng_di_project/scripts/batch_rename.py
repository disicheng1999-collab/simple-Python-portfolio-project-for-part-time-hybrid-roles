
"""Batch rename CSV files inside the data folder (simulation)."""
from __future__ import annotations

from config import DATA_DIR
from scripts.utils import list_csv_files


def main() -> None:
    print(f"Scanning folder: {DATA_DIR}")
    files = list_csv_files(DATA_DIR)
    if not files:
        print("No CSV files to rename.")
        return

    print("This is a SAFE demo: showing the new names but not renaming.")
    for idx, path in enumerate(files, start=1):
        new_name = f"file_{idx}.csv"
        print(f"Would rename {path.name} -> {new_name}")

    print("\nIf you want to actually rename files, you could modify this script.")


if __name__ == "__main__":
    main()
