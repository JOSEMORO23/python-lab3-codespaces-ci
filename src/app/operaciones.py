# src/app/operaciones.py
from __future__ import annotations


def suma(a: int | float, b: int | float) -> float:
    return float(a) + float(b)


def division(a: float, b: float) -> float:
    if b == 0.0:
        raise ZeroDivisionError("División por cero no permitida")
    return a / b
