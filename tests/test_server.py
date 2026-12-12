import unittest
from unittest.mock import patch

from src.server import app


class TestExpenseWebApp(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_homepage_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Expense overview", response.data)

    def test_health_endpoint(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "healthy")

    def test_non_json_body_is_rejected(self):
        response = self.client.post("/api/expenses", data="not-json")
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.get_json()["status"], "REJECTED")

    @patch("src.server.process_expense")
    def test_valid_expense_returns_success(self, mock_process):
        mock_process.return_value = {
            "event_id": "WEB001",
            "approver": "Department Manager",
            "decision": "MANAGER_APPROVAL",
            "approval_status": "PENDING"
        }
        response = self.client.post("/api/expenses", json={"event_id": "WEB001"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "SUCCESS")
        self.assertEqual(response.get_json()["approver"], "Department Manager")

    @patch("src.server.process_expense")
    def test_invalid_expense_returns_bad_request(self, mock_process):
        mock_process.return_value = {
            "event_id": "WEB003",
            "status": "REJECTED",
            "errors": ["Expense amount must be greater than zero."]
        }
        response = self.client.post("/api/expenses", json={"event_id": "WEB003"})
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.get_json()["status"], "REJECTED")

    @patch("src.server.process_expense")
    def test_workflow_error_returns_bad_gateway(self, mock_process):
        mock_process.return_value = {
            "event_id": "WEB004",
            "status": "ERROR",
            "error": "Mock connector unavailable"
        }
        response = self.client.post("/api/expenses", json={"event_id": "WEB004"})
        self.assertEqual(response.status_code, 502)
        self.assertEqual(response.get_json()["status"], "ERROR")


if __name__ == "__main__":
    unittest.main()
