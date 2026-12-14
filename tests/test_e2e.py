import os
import pytest

from playwright.sync_api import Page, expect


BASE_URL = os.getenv(
    "TEST_BASE_URL",
    "http://127.0.0.1:8000"
)


@pytest.mark.parametrize(
    "a,b,operation,expected",
    [
        ("2", "3", "power", "8"),
        ("10", "3", "modulus", "1")
    ]
)
def test_advanced_calculations(
    page: Page, a, b, operation, expected
):

    page.goto(BASE_URL)

    page.locator("#operand1").fill(a)

    page.locator("#operation").select_option(operation)

    page.locator("#operand2").fill(b)

    page.get_by_role(
        "button", name="Calculate"
    ).click()

    expect(
        page.locator("#result")
    ).to_have_text(f"Result: {expected}")

    expect(
        page.locator("#history tr").first
    ).to_contain_text(operation)


def test_modulus_by_zero(page: Page):

    page.goto(BASE_URL)

    page.locator("#operand1").fill("10")

    page.locator("#operation").select_option("modulus")

    page.locator("#operand2").fill("0")

    page.get_by_role(
        "button", name="Calculate"
    ).click()

    expect(
        page.locator("#error")
    ).to_have_text("Cannot perform modulus by zero.")


def test_invalid_exponentiation(page: Page):

    page.goto(BASE_URL)

    page.locator("#operand1").fill("-2")

    page.locator("#operation").select_option("power")

    page.locator("#operand2").fill("0.5")

    page.get_by_role(
        "button", name="Calculate"
    ).click()

    expect(
        page.locator("#error")
    ).to_have_text("Invalid exponentiation.")