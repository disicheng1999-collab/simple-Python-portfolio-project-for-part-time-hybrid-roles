
"""List CSV files and perform basic validation checks."""
from __future__ import annotations

from config import DATA_DIR, RAW_FILE, CLEANED_FILE
from scripts.utils import list_csv_files, pretty_print_files


def main() -> None:
    print(f"Looking for CSV files in: {DATA_DIR}")
    files = list_csv_files(DATA_DIR)
    if not files:
        print("No CSV files found.")
        return

    print("\nFound CSV files:")
    pretty_print_files(files)

    print("\nBasic checks:")
    for path in files:
        size = path.stat().st_size
        marker = "OK" if size > 0 else "EMPTY"
        print(f"- {path.name}: {marker}, {size} bytes")

    # Optional: check if important files exist
    print("\nImportant files:")
    for label, path in [("RAW_FILE", RAW_FILE), ("CLEANED_FILE", CLEANED_FILE)]:
        status = "present" if path.exists() else "missing"
        print(f"- {label}: {status} ({path})")


if __name__ == "__main__":
    main()
