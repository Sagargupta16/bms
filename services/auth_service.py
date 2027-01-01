import hashlib
import hmac
import os

HASH_PREFIX = "scrypt$"


def _scrypt(password: str, salt: bytes) -> bytes:
    return hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=5)


def hash_password(password: str) -> str:
    salt = os.urandom(16)
    return f"{HASH_PREFIX}{salt.hex()}${_scrypt(password, salt).hex()}"


def verify_password(password: str, stored) -> bool:
    if not isinstance(stored, str):
        return False
    if not stored.startswith(HASH_PREFIX):
        # Rows written before hashing hold the password itself
        return hmac.compare_digest(password.encode(), stored.encode())
    salt, digest = stored[len(HASH_PREFIX):].split("$")
    return hmac.compare_digest(_scrypt(password, bytes.fromhex(salt)), bytes.fromhex(digest))
