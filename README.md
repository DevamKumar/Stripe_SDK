# Stripe SDK by Devam Kumar

A fully modular, layered-architecture Stripe SDK for creating sessions, products, and validating webhooks.

## Installation

Build:

pip3 install build
python3 -m build

Install:

pip3 install dist/stripe_sdk-0.1.0-py3-none-any.whl

## Usage Example

```python
from stripe_sdk.config import StripeConfig
from stripe_sdk.services.checkout_service import CheckoutService

config = StripeConfig("sk_test_xxx")
checkout = CheckoutService(config.client)

session = checkout.create_checkout_session(
    email="devam@example.com",
    amount=2000,
    success_url="http://localhost:4242/success",
    cancel_url="http://localhost:4242/fail"
)

print(session.url)











create the Demo Flask app using your SDK