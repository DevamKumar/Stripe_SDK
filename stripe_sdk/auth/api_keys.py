class APIKeyManager:
    def __init__(self, secret_key: str):
        if not secret_key:
            raise ValueError("Missing Stripe Secret Key.")
        self.secret_key = secret_key
