
import unittest

from src.validator import validate_expense


class TestExpenseValidator(unittest.TestCase):

    def setUp(self):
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

    def test_valid_expense(self):
        is_valid, errors = validate_expense(
            self.valid_expense
        )

        self.assertTrue(is_valid)
        self.assertEqual(errors, [])

    def test_missing_employee_id(self):
        expense = self.valid_expense.copy()
        del expense["employee_id"]

        is_valid, errors = validate_expense(expense)

        self.assertFalse(is_valid)
        self.assertTrue(len(errors) > 0)

    def test_negative_amount(self):
        expense = self.valid_expense.copy()
        expense["amount"] = -500

        is_valid, errors = validate_expense(expense)

        self.assertFalse(is_valid)

    def test_zero_amount(self):
        expense = self.valid_expense.copy()
        expense["amount"] = 0

        is_valid, errors = validate_expense(expense)

        self.assertFalse(is_valid)

    def test_invalid_amount(self):
        expense = self.valid_expense.copy()
        expense["amount"] = "hello"

        is_valid, errors = validate_expense(expense)

        self.assertFalse(is_valid)

    def test_invalid_currency(self):
        expense = self.valid_expense.copy()
        expense["currency"] = "USD"

        is_valid, errors = validate_expense(expense)

        self.assertFalse(is_valid)

    def test_empty_employee_name(self):
        expense = self.valid_expense.copy()
        expense["employee_name"] = ""

        is_valid, errors = validate_expense(expense)

        self.assertFalse(is_valid)


if __name__ == "__main__":
    unittest.main()
