# analysis.py
from pathlib import Path
import matplotlib.pyplot as plt

from insurance import estimate_insurance_cost


def main() -> None:
    out_dir = Path("outputs") / "figures"
    out_dir.mkdir(parents=True, exist_ok=True)

    ages = list(range(18, 66, 2))
    costs = [estimate_insurance_cost(age=age, sex=0, bmi=25.0, children=1, smoker=0) for age in ages]

    plt.figure()
    plt.plot(ages, costs, linewidth=2)
    plt.title("Impact of Age on Insurance Cost")
    plt.xlabel("Age (years)")
    plt.ylabel("Estimated cost ($)")
    plt.grid(True)
    plt.tight_layout()

    out_path = out_dir / "age_vs_insurance.png"
    plt.savefig(out_path, dpi=200)
    plt.show()

    print(f"Saved: {out_path}")


if __name__ == "__main__":
    main()