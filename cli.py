# cli.py
import argparse
from insurance import estimate_insurance_cost


def main() -> None:
    parser = argparse.ArgumentParser(description="Insurance Cost Calculator (CLI)")
    parser.add_argument("--age", type=int, required=True, help="Age in years (int > 0)")
    parser.add_argument("--sex", type=int, choices=[0, 1], required=True, help="0=female, 1=male")
    parser.add_argument("--bmi", type=float, required=True, help="BMI (float > 0)")
    parser.add_argument("--children", type=int, default=0, help="Number of children (int >= 0)")
    parser.add_argument("--smoker", type=int, choices=[0, 1], required=True, help="0=non-smoker, 1=smoker")
    args = parser.parse_args()

    cost = estimate_insurance_cost(
        age=args.age,
        sex=args.sex,
        bmi=args.bmi,
        children=args.children,
        smoker=args.smoker,
    )
    print(f"Estimated insurance cost: ${cost:,.2f}")


if __name__ == "__main__":
    main()