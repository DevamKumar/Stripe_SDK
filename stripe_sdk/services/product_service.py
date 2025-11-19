import stripe
from stripe_sdk.errors.exceptions import InvalidRequestError

class ProductService:
    def __init__(self, client):
        self.client = client

    def create_product(self, name: str, description: str = ""):
        try:
            return self.client.Product.create(
                name=name,
                description=description
            )
        except stripe.error.StripeError as e:
            raise InvalidRequestError(str(e))