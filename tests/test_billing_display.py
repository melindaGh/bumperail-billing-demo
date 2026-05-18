from decimal import Decimal

from app.billing.display import format_invoice_total


def test_invoice_total_includes_two_decimal_places() -> None:
    assert format_invoice_total(Decimal("12.5")) == "USD 12.50"

