import stripe

class StripeConfig:
    def __init__(self, secret_key: str):
        if not secret_key:
            raise ValueError("Stripe secret key is required.")
        stripe.api_key = secret_key
        self.client = stripe
