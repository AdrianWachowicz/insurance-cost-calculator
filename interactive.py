# interactive.py
from insurance import estimate_insurance_cost


def ask_int(prompt: str) -> int:
    return int(input(prompt).strip())


def ask_float(prompt: str) -> float:
    return float(input(prompt).strip())


def main() -> None:
    print("=== Insurance Cost Calculator (Interactive) ===")

    age = ask_int("Age: ")
    sex = ask_int("Sex (0=female, 1=male): ")
    bmi = ask_float("BMI: ")
    children = ask_int("Number of children: ")
    smoker = ask_int("Smoker (0=no, 1=yes): ")

    cost = estimate_insurance_cost(age=age, sex=sex, bmi=bmi, children=children, smoker=smoker)
    print(f"\nEstimated insurance cost: ${cost:,.2f}")


if __name__ == "__main__":
    main()