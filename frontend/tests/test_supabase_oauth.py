import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from frontend.services import supabase_client


class SupabaseOAuthTests(unittest.TestCase):
    def test_oauth_url_and_verifier_are_reused_for_streamlit_session(self):
        state = {}
        storage = Mock()
        storage.get_item.return_value = "session-code-verifier"
        auth = SimpleNamespace(
            _storage_key="auth-key",
            _storage=storage,
            sign_in_with_oauth=Mock(
                return_value=SimpleNamespace(url="https://example.test/oauth")
            ),
        )
        client = SimpleNamespace(auth=auth)

        with (
            patch.object(supabase_client, "_missing_config", return_value=None),
            patch.object(supabase_client, "get_client", return_value=client) as get_client,
            patch.object(supabase_client.st, "session_state", state),
        ):
            first = supabase_client.google_oauth_url()
            second = supabase_client.google_oauth_url()

        self.assertEqual(first, {"url": "https://example.test/oauth"})
        self.assertEqual(second, first)
        self.assertEqual(state["google_oauth_code_verifier"], "session-code-verifier")
        get_client.assert_called_once()
        auth.sign_in_with_oauth.assert_called_once()

    def test_exchange_uses_session_verifier(self):
        auth = SimpleNamespace(
            exchange_code_for_session=Mock(
                return_value=SimpleNamespace(
                    session=SimpleNamespace(
                        access_token="access",
                        refresh_token="refresh",
                    ),
                    user=SimpleNamespace(id="user-id", email="user@example.test"),
                )
            )
        )
        client = SimpleNamespace(auth=auth)

        with (
            patch.object(supabase_client, "_missing_config", return_value=None),
            patch.object(supabase_client, "get_client", return_value=client),
        ):
            result = supabase_client.exchange_code_for_session(
                "oauth-code",
                "session-code-verifier",
            )

        self.assertEqual(result["user_id"], "user-id")
        self.assertEqual(
            auth.exchange_code_for_session.call_args.args[0]["code_verifier"],
            "session-code-verifier",
        )

    def test_exchange_falls_back_to_cached_client_verifier(self):
        storage = Mock()
        storage.get_item.return_value = "cached-code-verifier"
        auth = SimpleNamespace(
            _storage_key="auth-key",
            _storage=storage,
            exchange_code_for_session=Mock(
                return_value=SimpleNamespace(
                    session=SimpleNamespace(
                        access_token="access",
                        refresh_token="refresh",
                    ),
                    user=SimpleNamespace(id="user-id", email="user@example.test"),
                )
            ),
        )
        client = SimpleNamespace(auth=auth)

        with (
            patch.object(supabase_client, "_missing_config", return_value=None),
            patch.object(supabase_client, "get_client", return_value=client),
        ):
            result = supabase_client.exchange_code_for_session("oauth-code")

        self.assertEqual(result["user_id"], "user-id")
        self.assertEqual(
            auth.exchange_code_for_session.call_args.args[0]["code_verifier"],
            "cached-code-verifier",
        )

    def test_exchange_requires_a_verifier(self):
        storage = Mock()
        storage.get_item.return_value = None
        auth = SimpleNamespace(
            _storage_key="auth-key",
            _storage=storage,
            exchange_code_for_session=Mock(),
        )
        client = SimpleNamespace(auth=auth)

        with (
            patch.object(supabase_client, "_missing_config", return_value=None),
            patch.object(supabase_client, "get_client", return_value=client),
        ):
            result = supabase_client.exchange_code_for_session(
                "oauth-code",
                None,
            )

        self.assertIn("error", result)
        auth.exchange_code_for_session.assert_not_called()


if __name__ == "__main__":
    unittest.main()
