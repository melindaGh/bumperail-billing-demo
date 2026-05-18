from decimal import Decimal

from app.payments.stripe_client import StripeClient


def test_invoice_preview_stays_in_stripe_boundary() -> None:
    preview = StripeClient().create_invoice_preview("cus_demo", Decimal("12.50"))

    assert preview == {
        "customer_id": "cus_demo",
        "amount": "12.50",
        "provider": "stripe",
    }

