import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jwt import PyJWKClient
from jwt.exceptions import (
    InvalidTokenError,
    PyJWKClientConnectionError,
    PyJWKClientError,
)

from backend.core.config import SUPABASE_JWT_SECRET, SUPABASE_URL


_bearer_scheme = HTTPBearer(auto_error=False)
_jwks_client = (
    PyJWKClient(
        f"{SUPABASE_URL.rstrip('/')}/auth/v1/.well-known/jwks.json"
    )
    if SUPABASE_URL
    else None
)


async def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(_bearer_scheme),
) -> str:
    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Bearer token required",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if not SUPABASE_JWT_SECRET and _jwks_client is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Authentication is not configured",
        )

    try:
        algorithm = jwt.get_unverified_header(credentials.credentials).get("alg")
        if algorithm == "ES256":
            if _jwks_client is None:
                raise HTTPException(
                    status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                    detail="Supabase signing keys are not configured",
                )
            signing_key = _jwks_client.get_signing_key_from_jwt(
                credentials.credentials
            ).key
            algorithms = ["ES256"]
        elif algorithm == "HS256":
            if not SUPABASE_JWT_SECRET:
                raise HTTPException(
                    status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                    detail="Supabase JWT secret is not configured",
                )
            signing_key = SUPABASE_JWT_SECRET
            algorithms = ["HS256"]
        else:
            raise InvalidTokenError("Unsupported signing algorithm")

        payload = jwt.decode(
            credentials.credentials,
            signing_key,
            algorithms=algorithms,
            audience="authenticated",
            options={"require": ["sub", "exp", "aud"]},
        )
    except HTTPException:
        raise
    except PyJWKClientConnectionError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Unable to retrieve Supabase signing keys",
        ) from exc
    except PyJWKClientError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired bearer token",
            headers={"WWW-Authenticate": "Bearer"},
        ) from None
    except InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired bearer token",
            headers={"WWW-Authenticate": "Bearer"},
        ) from None

    user_id = payload.get("sub")
    if not isinstance(user_id, str) or not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Bearer token does not identify a user",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return user_id
