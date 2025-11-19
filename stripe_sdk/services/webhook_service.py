import stripe
from stripe_sdk.errors.exceptions import SignatureVerificationError

class WebhookService:
    def __init__(self, client):
        self.client = client

    def validate_webhook(self, payload, sig_header, secret):
        try:
            return stripe.Webhook.construct_event(
                payload, sig_header, secret
            )
        except stripe.error.SignatureVerificationError:
            raise SignatureVerificationError("Invalid webhook signature.")
