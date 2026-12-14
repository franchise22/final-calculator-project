import math


def calculate(a, b, operation):

    if operation == "add":
        result = a + b

    elif operation == "subtract":
        result = a - b

    elif operation == "multiply":
        result = a * b

    elif operation == "divide":
        if b == 0:
            raise ValueError("Cannot divide by zero.")

        result = a / b

    elif operation == "power":

        try:
            result = math.pow(a, b)

        except (ValueError, OverflowError):
            raise ValueError("Invalid exponentiation.")

    elif operation == "modulus":

        if b == 0:
            raise ValueError("Cannot perform modulus by zero.")

        result = a % b

    else:
        raise ValueError("Invalid operation.")

    if not math.isfinite(result):
        raise ValueError("Result is outside the supported range.")

    return result