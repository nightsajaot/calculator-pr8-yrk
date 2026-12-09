"""Расчёт гипотенузы прямоугольного треугольника."""

from math import hypot


def get_hypotenuse(a: float, b: float) -> float:
    return hypot(a, b)

if __name__ == "__main__":
    print(f"Гипотенуза: {get_hypotenuse(3, 4):g}")
