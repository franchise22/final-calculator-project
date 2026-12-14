import pytest
from app.calculations import calculate


@pytest.mark.parametrize(
    "a,b,operation,expected",
    [
        (5, 3, "add", 8),
        (10, 4, "subtract", 6),
        (4, 5, "multiply", 20),
        (10, 2, "divide", 5),
        (2, 3, "power", 8),
        (5, 2, "power", 25),
        (5, 0, "power", 1),
        (2, -2, "power", 0.25),
        (10, 3, "modulus", 1),
        (20, 6, "modulus", 2),
        (10, 5, "modulus", 0)
    ]
)
def test_calculations(a, b, operation, expected):

    assert calculate(a, b, operation) == expected


@pytest.mark.parametrize(
    "a,b,operation",
    [
        (10, 0, "divide"),
        (10, 0, "modulus"),
        (-2, 0.5, "power"),
        (0, -1, "power"),
        (10, 1000, "power"),
        (1e308, 1e308, "multiply"),
        (10, 2, "invalid")
    ]
)
def test_invalid_calculations(a, b, operation):

    with pytest.raises(ValueError):
        calculate(a, b, operation)