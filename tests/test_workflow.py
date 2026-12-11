import json
import tempfile
from pathlib import Path
from unittest.mock import patch

from src.workflow import process_expense
import unittest

from src.mock_connector import submit_approval


class TestMockConnector(unittest.TestCase):

    def setUp(self):
        self.expense = {
            "event_id": "EXP001",
            "employee_id": "EMP101",
            "amount": 8000
        }

        self.routing_decision = {
            "approver": "Department Manager",
            "decision": "MANAGER_APPROVAL"
        }

    def test_approval_submission(self):
        result = submit_approval(
            self.expense,
            self.routing_decision
        )

        self.assertEqual(
            result["approval_status"], "PENDING"
        )

    def test_correct_approver(self):
        result = submit_approval(
            self.expense,
            self.routing_decision
        )

        self.assertEqual(
            result["approver"], "Department Manager"
        )

    def test_mock_connector_name(self):
        result = submit_approval(
            self.expense,
            self.routing_decision
        )

        self.assertEqual(
            result["connector"], "MOCK_APPROVAL_SERVICE"
        )

    def test_missing_routing_field(self):
        with self.assertRaises(ValueError):
            submit_approval(self.expense, {})


class TestExpenseWorkflow(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.log_file = str(
            Path(self.temp_dir.name) / "logs" / "execution.jsonl"
        )

        self.valid_expense = {
            "event_id": "EXP001",
            "employee_id": "EMP101",
            "employee_name": "Rahul Sharma",
            "category": "Travel",
            "amount": 8000,
            "currency": "INR",
            "description": "Business travel expense",
            "expense_date": "2026-12-10"
        }

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_manager_approval_workflow(self):
        with patch("src.logger.LOG_FILE", self.log_file):
            result = process_expense(self.valid_expense)

        self.assertEqual(
            result["approver"], "Department Manager"
        )
        self.assertEqual(
            result["approval_status"], "PENDING"
        )

    def test_finance_approval_workflow(self):
        expense = self.valid_expense.copy()
        expense["amount"] = 25000

        with patch("src.logger.LOG_FILE", self.log_file):
            result = process_expense(expense)

        self.assertEqual(result["approver"], "Finance Head")

    def test_invalid_expense_workflow(self):
        expense = self.valid_expense.copy()
        expense["amount"] = -500

        with patch("src.logger.LOG_FILE", self.log_file):
            result = process_expense(expense)

        self.assertEqual(result["status"], "REJECTED")

    def test_workflow_logs_execution(self):
        with patch("src.logger.LOG_FILE", self.log_file):
            process_expense(self.valid_expense)

        with open(self.log_file, encoding="utf-8") as file:
            record = json.loads(file.readline())

        self.assertEqual(record["event_id"], "EXP001")
        self.assertEqual(record["status"], "SUCCESS")


    @patch("src.workflow.time.sleep")
    @patch("src.workflow.submit_approval")
    def test_connector_retries_and_recovers(
        self, mock_submit, mock_sleep
    ):
        mock_submit.side_effect = [
            RuntimeError("Temporary connector failure"),
            RuntimeError("Temporary connector failure"),
            {
                "event_id": "EXP001",
                "approver": "Department Manager",
                "approval_status": "PENDING"
            }
        ]

        result = process_expense(self.valid_expense)

        self.assertEqual(result["approval_status"], "PENDING")
        self.assertEqual(mock_submit.call_count, 3)
        self.assertEqual(mock_sleep.call_count, 2)

   
    @patch("src.workflow.log_execution")
    @patch("src.workflow.time.sleep")
    @patch("src.workflow.submit_approval")
    def test_connector_fails_after_max_retries(
        self, mock_submit, mock_sleep, mock_log
    ):
        mock_submit.side_effect = RuntimeError(
            "Mock connector unavailable"
        )

        result = process_expense(self.valid_expense)

        self.assertEqual(result["status"], "ERROR")
        self.assertIn("Mock connector unavailable", result["error"])
        self.assertEqual(mock_submit.call_count, 3)
        self.assertEqual(mock_sleep.call_count, 2)

        # Verify that the failure was logged
        mock_log.assert_called_once()
        logged_event = mock_log.call_args[0][0]

        self.assertEqual(logged_event["status"], "ERROR")
        self.assertEqual(logged_event["event_id"], "EXP001")


if __name__ == "__main__":
    unittest.main()