import os
from datetime import datetime, timedelta, timezone
import jwt


def create_access_token(user_id: int) -> str:
    secret = os.getenv("JWT_SECRET_KEY")
    if not secret:
        raise RuntimeError("JWT_SECRET_KEY is not configured")

    expiration = datetime.now(timezone.utc) + timedelta(minutes=60)
    payload = {"sub": str(user_id), "exp": expiration}
    return jwt.encode(payload, secret, algorithm="HS256")
