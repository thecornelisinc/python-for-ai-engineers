# Saves the sorted tickets as a CSV report.
import csv
from pathlib import Path


def save_report(rows):
    report = Path("report.csv")
    with report.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["id", "customer", "topic"])
        writer.writerows(rows)
    return report
