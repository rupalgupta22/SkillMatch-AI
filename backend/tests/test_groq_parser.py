import json
import unittest
from unittest.mock import patch

from backend.Services import groq_parser


class ParseResumeTests(unittest.TestCase):
    def setUp(self):
        self.client = object()

    def test_valid_json_is_returned_without_retry(self):
        response = json.dumps({"skills": ["Python"]})

        with (
            patch.object(groq_parser, "_get_client", return_value=self.client),
            patch.object(groq_parser, "_call_groq", return_value=response) as call,
        ):
            result = groq_parser.parse_resume("Python developer")

        self.assertEqual(result["skills"], ["Python"])
        self.assertEqual(call.call_count, 1)

    def test_invalid_json_retries_and_accepts_valid_response(self):
        with (
            patch.object(groq_parser, "_get_client", return_value=self.client),
            patch.object(
                groq_parser,
                "_call_groq",
                side_effect=["not json", json.dumps({"skills": ["Python"]})],
            ) as call,
        ):
            result = groq_parser.parse_resume("Python developer")

        self.assertEqual(result["skills"], ["Python"])
        self.assertEqual(call.call_count, 2)

    def test_invalid_json_after_retry_raises_clear_error(self):
        with (
            patch.object(groq_parser, "_get_client", return_value=self.client),
            patch.object(
                groq_parser,
                "_call_groq",
                side_effect=["not json", "still not json"],
            ),
        ):
            with self.assertRaisesRegex(ValueError, "unparseable response"):
                groq_parser.parse_resume("Python developer")

    def test_non_object_json_is_not_accepted_as_a_resume(self):
        self.assertIsNone(groq_parser._try_parse_json("[]"))
        self.assertIsNone(groq_parser._try_parse_json("null"))

    def test_resume_result_filters_invalid_list_items(self):
        result = groq_parser._validate_resume_result({
            "skills": ["Python", None, 5],
            "experience": [{"job_title": "Engineer"}, "invalid"],
            "projects": [{"title": "Project"}, None],
        })

        self.assertEqual(result["skills"], ["Python"])
        self.assertEqual(len(result["experience"]), 1)
        self.assertEqual(len(result["projects"]), 1)


if __name__ == "__main__":
    unittest.main()
