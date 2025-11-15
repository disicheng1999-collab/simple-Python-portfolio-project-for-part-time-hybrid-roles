
"""Central configuration for paths and filenames."""
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"

RAW_FILE = DATA_DIR / "raw.csv"
CLEANED_FILE = DATA_DIR / "cleaned.csv"
SUMMARY_FILE = DATA_DIR / "summary.txt"
REPORT_FILE = DATA_DIR / "report.txt"
