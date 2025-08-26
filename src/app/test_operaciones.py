# tests/test_operaciones.py
import os, sys
sys.path.insert(0, os.path.abspath("src"))

from app.operaciones import suma, division
import pytest

def test_suma():
    assert suma(2, 3) == 5.0
    assert suma(2.5, 0.5) == 3.0

def test_division_ok():
    assert division(10.0, 2.0) == 5.0

def test_division_cero():
    with pytest.raises(ZeroDivisionError):
        division(1.0, 0.0)
