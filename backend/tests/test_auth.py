import asyncio
import unittest
from datetime import datetime, timedelta, timezone
from unittest.mock import patch

import jwt
from cryptography.hazmat.primitives.asymmetric import ec
from fastapi import HTTPException
from fastapi.security import HTTPAuthorizationCredentials

from backend.api import auth


class _StaticJwksClient:
    def __init__(self, public_key):
        self.public_key = public_key

    def get_signing_key_from_jwt(self, token):
        return type("SigningKey", (), {"key": self.public_key})()


class GetCurrentUserTests(unittest.TestCase):
    def test_verifies_es256_token_with_supabase_jwks_key(self):
        private_key = ec.generate_private_key(ec.SECP256R1())
        token = jwt.encode(
            {
                "sub": "user-123",
                "aud": "authenticated",
                "exp": datetime.now(timezone.utc) + timedelta(minutes=5),
            },
            private_key,
            algorithm="ES256",
            headers={"kid": "test-key"},
        )
        credentials = HTTPAuthorizationCredentials(
            scheme="Bearer",
            credentials=token,
        )

        with patch.object(
            auth,
            "_jwks_client",
            _StaticJwksClient(private_key.public_key()),
        ):
            user_id = asyncio.run(auth.get_current_user(credentials))

        self.assertEqual(user_id, "user-123")

    def test_rejects_es256_token_with_wrong_audience(self):
        private_key = ec.generate_private_key(ec.SECP256R1())
        token = jwt.encode(
            {
                "sub": "user-123",
                "aud": "other",
                "exp": datetime.now(timezone.utc) + timedelta(minutes=5),
            },
            private_key,
            algorithm="ES256",
            headers={"kid": "test-key"},
        )
        credentials = HTTPAuthorizationCredentials(
            scheme="Bearer",
            credentials=token,
        )

        with patch.object(
            auth,
            "_jwks_client",
            _StaticJwksClient(private_key.public_key()),
        ):
            with self.assertRaises(HTTPException) as raised:
                asyncio.run(auth.get_current_user(credentials))

        self.assertEqual(raised.exception.status_code, 401)


if __name__ == "__main__":
    unittest.main()
