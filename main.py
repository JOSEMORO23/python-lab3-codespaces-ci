# main.py
import os
import sys

sys.path.insert(0, os.path.abspath("src"))

from app.operaciones import division, suma


def run() -> None:
    print("suma(5000, 2003) =", suma(5000, 2003))
    print("division(100000, 230) =", division(100000, 230))
    try:
        print("division(1, 0) =", division(1.0, 0.0))
    except ZeroDivisionError as exc:
        print("Error controlado:", exc)


if __name__ == "__main__":
    run()
