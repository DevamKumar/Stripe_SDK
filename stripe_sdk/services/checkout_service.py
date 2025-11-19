import stripe
from stripe_sdk.errors.exceptions import InvalidRequestError

class CheckoutService:
    def __init__(self, client):
        self.client = client

    def create_checkout_session(self, email: str, amount: int, success_url: str, cancel_url: str):
        try:
            session = self.client.checkout.Session.create(
                customer_email=email,
                billing_address_collection='auto',
                line_items=[
                    {
                        'price_data': {
                            'currency': 'usd',
                            'product_data': {'name': 'Sample Product'},
                            'unit_amount': amount
                        },
                        'quantity': 1,
                    }
                ],
                mode='payment',
                success_url=success_url,
                cancel_url=cancel_url
            )
            return session
        except stripe.error.StripeError as e:
            raise InvalidRequestError(str(e))