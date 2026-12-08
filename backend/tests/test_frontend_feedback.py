import unittest

from frontend.components.action_items import _collect_action_items
from frontend.components.detailed_feedback import _group_by_severity
from frontend.components.helpers import get_severity_style


class FeedbackSeverityTests(unittest.TestCase):
    def test_moderate_feedback_is_grouped_as_medium(self):
        issue = {"severity_level": "Moderate", "issue_title": "Example"}

        grouped = _group_by_severity([issue])

        self.assertEqual(grouped["medium"], [issue])

    def test_moderate_feedback_ranks_between_high_and_low(self):
        analysis = {
            "detailed_feedback": [
                {"severity_level": "Low", "issue_title": "Low", "action_items": ["later"]},
                {"severity_level": "Moderate", "issue_title": "Moderate", "action_items": ["next"]},
                {"severity_level": "High", "issue_title": "High", "action_items": ["first"]},
            ]
        }

        items = _collect_action_items(analysis)

        self.assertEqual([item[0] for item in items], ["high", "medium", "low"])

    def test_moderate_severity_uses_warning_style(self):
        icon, text_color, _ = get_severity_style("Moderate")

        self.assertEqual(icon, "🟡")
        self.assertEqual(text_color, "#f57c00")


if __name__ == "__main__":
    unittest.main()
