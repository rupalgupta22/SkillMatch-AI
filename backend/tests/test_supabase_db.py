import unittest
from unittest.mock import patch

from backend.database import supabase_db


class SupabaseHeaderTests(unittest.TestCase):
    def test_secret_api_key_is_sent_without_bearer_header(self):
        with (
            patch.object(supabase_db, "SUPABASE_URL", "https://example.supabase.co"),
            patch.object(supabase_db, "SUPABASE_SECRET_KEY", "sb_secret_example"),
            patch.object(supabase_db, "SUPABASE_KEY", "legacy-key"),
        ):
            headers = supabase_db._get_headers()

        self.assertEqual(headers["apikey"], "sb_secret_example")
        self.assertNotIn("Authorization", headers)

    def test_legacy_service_role_key_is_sent_as_bearer(self):
        legacy_key = "header.payload.signature"
        with (
            patch.object(supabase_db, "SUPABASE_URL", "https://example.supabase.co"),
            patch.object(supabase_db, "SUPABASE_SECRET_KEY", ""),
            patch.object(supabase_db, "SUPABASE_KEY", legacy_key),
        ):
            headers = supabase_db._get_headers()

        self.assertEqual(headers["apikey"], legacy_key)
        self.assertEqual(headers["Authorization"], f"Bearer {legacy_key}")
