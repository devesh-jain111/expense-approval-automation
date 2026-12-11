
import unittest

from src.transformer import transform_expense


class TestExpenseTransformer(unittest.TestCase):

    def setUp(self):
        self.expense = {
            "event_id": "EXP001",
            "employee_id": "emp101",
            "employee_name": " Rahul Sharma ",
            "category": "travel",
            "amount": 8000,
            "currency": "inr",
            "description": " Business travel expense ",
            "expense_date": "2026-12-10"
        }

    def test_employee_id_normalization(self):
        result = transform_expense(self.expense)
        self.assertEqual(result["employee_id"], "EMP101")

    def test_employee_name_normalization(self):
        result = transform_expense(self.expense)
        self.assertEqual(result["employee_name"], "Rahul Sharma")

    def test_category_normalization(self):
        result = transform_expense(self.expense)
        self.assertEqual(result["category"], "Travel")

    def test_currency_normalization(self):
        result = transform_expense(self.expense)
        self.assertEqual(result["currency"], "INR")

    def test_amount_normalization(self):
        result = transform_expense(self.expense)
        self.assertEqual(result["amount"], 8000.0)

    def test_timestamp_exists(self):
        result = transform_expense(self.expense)
        self.assertIn("transformed_at", result)

    def test_invalid_date(self):
        expense = self.expense.copy()
        expense["expense_date"] = "10-12-2026"

        with self.assertRaises(ValueError):
            transform_expense(expense)

    def test_original_data_unchanged(self):
        original = self.expense.copy()
        transform_expense(self.expense)

        self.assertEqual(self.expense, original)


if __name__ == "__main__":
    unittest.main()
