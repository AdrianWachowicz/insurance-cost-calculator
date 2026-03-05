# insurance.py
from __future__ import annotations


def estimate_insurance_cost(
    age: int,
    sex: int,           # 0 = female, 1 = male
    bmi: float,
    children: int,
    smoker: int         # 0 = non-smoker, 1 = smoker
) -> float:
    """
    Estimates health insurance cost using a simple linear formula.

    Parameters
    ----------
    age : int
    sex : int
        0=female, 1=male
    bmi : float
    children : int
    smoker : int
        0=non-smoker, 1=smoker

    Returns
    -------
    float
        Estimated insurance cost.
    """
    if age <= 0:
        raise ValueError("age must be > 0")
    if sex not in (0, 1):
        raise ValueError("sex must be 0 or 1")
    if bmi <= 0:
        raise ValueError("bmi must be > 0")
    if children < 0:
        raise ValueError("children must be >= 0")
    if smoker not in (0, 1):
        raise ValueError("smoker must be 0 or 1")

    return 250 * age - 128 * sex + 370 * bmi + 425 * children + 24000 * smoker - 12500