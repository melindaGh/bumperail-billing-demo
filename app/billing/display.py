from decimal import Decimal


def format_invoice_total(amount: Decimal, currency: str = "USD") -> str:
    """Return the invoice total shown in the billing UI."""
    return f"{currency} {amount:.2f}"
