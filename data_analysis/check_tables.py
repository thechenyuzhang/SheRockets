"""Count records in each stage without printing participant responses."""
import csv
from pathlib import Path

folder = Path(__file__).resolve().parent
for name in ("cleaned.csv", "conjoint_results_final.csv", "corrected_attribute_results.csv"):
    with (folder / name).open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        print(name, sum(1 for _ in rows), "data rows")
