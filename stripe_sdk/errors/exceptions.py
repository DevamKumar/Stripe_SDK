class StripeSDKException(Exception):
    pass


class InvalidRequestError(StripeSDKException):
    pass


class SignatureVerificationError(StripeSDKException):
    pass