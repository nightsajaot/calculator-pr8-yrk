"""Расчёт гипотенузы прямоугольного треугольника."""

from math import hypot


def get_hypotenuse(a: float, b: float) -> float:
    return hypot(a, b)

if __name__ == "__main__":
    a = float(input("Катет a: "))
    b = float(input("Катет b: "))
    print(f"Гипотенуза: {get_hypotenuse(a, b):g}")
