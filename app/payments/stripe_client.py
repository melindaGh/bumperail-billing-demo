from decimal import Decimal


class StripeClient:
    """Fictional Stripe boundary used by the demo."""

    def create_invoice_preview(self, customer_id: str, amount: Decimal) -> dict[str, str]:
        return {
            "customer_id": customer_id,
            "amount": str(amount.quantize(Decimal("1"))),
            "provider": "stripe",
        }
