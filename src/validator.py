
from decimal import Decimal, InvalidOperation


REQUIRED_FIELDS = [
    "event_id",
    "employee_id",
    "employee_name",
    "category",
    "amount",
    "currency",
    "description",
    "expense_date"
]


def validate_expense(expense):
    """
    Validate incoming employee expense data.

    Returns:
        (True, []) if valid.
        (False, errors) if invalid.
    """

    errors = []

    if not isinstance(expense, dict):
        return False, ["Expense data must be a JSON object."]

    for field in REQUIRED_FIELDS:
        if field not in expense:
            errors.append(
                "Missing required field: {}".format(field)
            )

    if errors:
        return False, errors

    string_fields = [
        "event_id",
        "employee_id",
        "employee_name",
        "category",
        "currency",
        "description",
        "expense_date"
    ]

    for field in string_fields:
        value = expense[field]

        if not isinstance(value, str) or not value.strip():
            errors.append(
                "{} must be a non-empty string.".format(field)
            )

    amount = expense["amount"]

    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        errors.append("Expense amount must be a valid number.")
    else:
        try:
            decimal_amount = Decimal(str(amount))

            if not decimal_amount.is_finite():
                errors.append("Expense amount must be finite.")
            elif decimal_amount <= 0:
                errors.append("Expense amount must be greater than zero.")

        except (InvalidOperation, ValueError):
            errors.append("Invalid expense amount.")

    if isinstance(expense["currency"], str):
        if expense["currency"].strip().upper() != "INR":
            errors.append("Only INR currency is supported.")

    if errors:
        return False, errors

    return True, []
