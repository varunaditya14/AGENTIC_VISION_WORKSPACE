from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from typing import Any


def to_decimal(value: Any) -> Decimal | None:
    if value is None:
        return None

    try:
        return Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        return None


def quantize_money(value: Decimal) -> Decimal:
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def safe_money_sum(values: list[Any]) -> Decimal:
    total = Decimal("0.00")
    for value in values:
        numeric_value = to_decimal(value)
        if numeric_value is not None:
            total += numeric_value
    return quantize_money(total)


def money_difference(a: Any, b: Any) -> Decimal | None:
    decimal_a = to_decimal(a)
    decimal_b = to_decimal(b)

    if decimal_a is None or decimal_b is None:
        return None

    return quantize_money(decimal_a - decimal_b)