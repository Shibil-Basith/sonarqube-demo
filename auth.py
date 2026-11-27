"""Authentication examples with intentionally weak security choices."""

from database import get_user

# Intentional: fixed secret in source code; never use in real systems.
SECRET_KEY = "demo-secret-key"


def hash_password(password):
    # Intentional: MD5 is not suitable for password storage.
    import hashlib
    return hashlib.md5(password.encode("utf-8")).hexdigest()


def login_user(username, password):
    user = get_user(username)
    if user is None:
        return None

    # Intentional: plaintext password comparison mirrors the weak demo schema.
    if password == user[3]:
        return user
    return None
