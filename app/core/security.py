from fastapi import status
from datetime import datetime, timezone, timedelta
from app.core.config import settings
from app.core.exceptions import ApiException


import jwt

ALGORITHM = "HS256"
SECURITY_JWT_KEY = settings.SECURITY_JWT_KEY
ACCESS_TOKEN_EXPIRE_DAYS = 30

if not SECURITY_JWT_KEY:
    raise ApiException("Secrete Key not found in system")


def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(days=ACCESS_TOKEN_EXPIRE_DAYS)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECURITY_JWT_KEY, algorithm=ALGORITHM)


def decode_access_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, SECURITY_JWT_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise ApiException(
            "Token has Expired", status_code=status.HTTP_401_UNAUTHORIZED
        )
    except jwt.InvalidTokenError:
        raise ApiException("Invalid Token", status.HTTP_401_UNAUTHORIZED)
