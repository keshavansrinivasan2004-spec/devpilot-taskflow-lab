import hashlib
import hmac


def hash_api_token(token: str) -> str:
    """Compute SHA-256 hex digest of an API token."""
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def verify_api_token(token: str, expected_digest: str) -> bool:
    """Verify token against stored hex digest in constant time."""
    actual = hash_api_token(token)
    return hmac.compare_digest(actual, expected_digest)
