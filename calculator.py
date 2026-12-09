"""Калькулятор гипотенузы и площади по двум катетам."""

from math import hypot


def get_hypotenuse(a: float, b: float) -> float:
    # math.hypot вычисляет длину гипотенузы.
    return hypot(a, b)

def get_area(a: float, b: float) -> float:
    # Катеты задают основание и высоту.
    return a * b / 2

if __name__ == "__main__":
    a = float(input("Катет a: "))
    b = float(input("Катет b: "))
    print(f"Гипотенуза: {get_hypotenuse(a, b):g}")
    print(f"Площадь: {get_area(a, b):g}")
