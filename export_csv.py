# export_csv.py
import csv
from pathlib import Path

from insurance import estimate_insurance_cost


def main() -> None:
    people = [
        {"age": 25, "sex": 0, "bmi": 22.1, "children": 1, "smoker": 0},
        {"age": 40, "sex": 1, "bmi": 29.3, "children": 2, "smoker": 1},
        {"age": 31, "sex": 0, "bmi": 27.4, "children": 0, "smoker": 0},
    ]

    out_path = Path("outputs") / "insurance_results.csv"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Age", "Sex", "BMI", "Children", "Smoker", "EstimatedCost"])
        for p in people:
            cost = estimate_insurance_cost(**p)
            writer.writerow([p["age"], p["sex"], p["bmi"], p["children"], p["smoker"], round(cost, 2)])

    print(f"Saved: {out_path}")


if __name__ == "__main__":
    main()