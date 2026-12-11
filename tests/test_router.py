
import unittest

from src.router import route_expense


class TestExpenseRouter(unittest.TestCase):

    def test_manager_approval(self):
        result = route_expense({"amount": 8000})

        self.assertEqual(
            result["approver"], "Department Manager"
        )
        self.assertEqual(
            result["decision"], "MANAGER_APPROVAL"
        )

    def test_finance_approval(self):
        result = route_expense({"amount": 25000})

        self.assertEqual(
            result["approver"], "Finance Head"
        )
        self.assertEqual(
            result["decision"], "FINANCE_APPROVAL"
        )

    def test_exact_threshold(self):
        result = route_expense({"amount": 10000})

        self.assertEqual(
            result["approver"], "Department Manager"
        )

    def test_zero_amount(self):
        with self.assertRaises(ValueError):
            route_expense({"amount": 0})

    def test_negative_amount(self):
        with self.assertRaises(ValueError):
            route_expense({"amount": -500})

    def test_invalid_amount(self):
        with self.assertRaises(ValueError):
            route_expense({"amount": "invalid"})

    def test_missing_amount(self):
        with self.assertRaises(ValueError):
            route_expense({})


if __name__ == "__main__":
    unittest.main()
