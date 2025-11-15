
"""Shared utility functions used by multiple scripts."""
from __future__ import annotations

from pathlib import Path
from typing import Iterable


def ensure_dir(path: Path) -> None:
    """Create the directory if it does not exist."""
    path.mkdir(parents=True, exist_ok=True)


def list_csv_files(folder: Path) -> list[Path]:
    """Return all CSV files inside a folder, sorted by name."""
    return sorted(p for p in folder.glob("*.csv"))


def pretty_print_files(files: Iterable[Path]) -> None:
    """Print a simple list of files with indices."""
    for idx, f in enumerate(files, start=1):
        print(f"{idx:2d}. {f.name}")
