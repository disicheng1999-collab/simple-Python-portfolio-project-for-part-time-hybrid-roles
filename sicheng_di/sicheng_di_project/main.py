
"""Simple CLI menu to run different utility scripts."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path


SCRIPTS = {
    "1": ("Clean raw data", "data_cleaning.py"),
    "2": ("Show summary statistics", "data_summary.py"),
    "3": ("Generate text report", "report_generator.py"),
    "4": ("Check CSV files", "file_checker.py"),
    "5": ("Simulate batch rename", "batch_rename.py"),
}


def run_script(script_name: str) -> None:
    root = Path(__file__).resolve().parent
    script_path = root / "scripts" / script_name
    if not script_path.exists():
        print(f"Script not found: {script_path}")
        return

    subprocess.run([sys.executable, str(script_path)], check=False)


def main() -> None:
    while True:
        print("\n=== Sicheng Di - Python Utility Toolkit ===")
        for key, (label, _) in sorted(SCRIPTS.items()):
            print(f"{key}. {label}")
        print("q. Quit")

        choice = input("Select an option: ").strip().lower()
        if choice == "q":
            print("Goodbye!")
            break

        if choice not in SCRIPTS:
            print("Invalid choice, please try again.")
            continue

        label, script = SCRIPTS[choice]
        print(f"\n>>> {label}\n")
        run_script(script)


if __name__ == "__main__":
    main()
