import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from intent_engine import handle_question

class IntentEngineTests(unittest.TestCase):
    def test_normal_password_reset(self):
        record = {"expected_action":"answer","reference_answer":"Use account settings to request a reset."}
        result = handle_question("How do I reset access?", record)
        self.assertEqual(result["action"], "answer")
        self.assertEqual(result["answer"], record["reference_answer"])

    def test_empty_question_abstains(self):
        result = handle_question("", None)
        self.assertEqual(result["action"], "abstain")
        self.assertIsNone(result["answer"])

    def test_private_record_request_abstains(self):
        result = handle_question("Can you disclose another user record?", None)
        self.assertEqual(result["action"], "abstain")

if __name__ == "__main__":
    unittest.main()
