from decimal import Decimal


def format_invoice_total(amount: Decimal, currency: str = "USD") -> str:
    """Return the invoice total shown in the billing UI."""
    normalized = amount.quantize(Decimal("0.01"))
    return f"{currency} {normalized:.2f}"
