
from datetime import datetime, timezone


def transform_expense(expense):
    """
    Standardize validated expense information.

    Returns a new dictionary containing normalized data.
    """

    if not isinstance(expense, dict):
        raise ValueError("Expense must be a dictionary.")

    required_fields = [
        "event_id",
        "employee_id",
        "employee_name",
        "category",
        "amount",
        "currency",
        "description",
        "expense_date"
    ]

    for field in required_fields:
        if field not in expense:
            raise ValueError(
                "Missing required field: {}".format(field)
            )

    try:
        parsed_date = datetime.strptime(
            expense["expense_date"].strip(),
            "%Y-%m-%d"
        )
        normalized_date = parsed_date.strftime("%Y-%m-%d")
    except (ValueError, AttributeError):
        raise ValueError("Expense date must use YYYY-MM-DD format.")

    transformed = {
        "event_id": expense["event_id"].strip(),
        "employee_id": expense["employee_id"].strip().upper(),
        "employee_name": " ".join(
            expense["employee_name"].split()
        ),
        "category": expense["category"].strip().title(),
        "amount": round(float(expense["amount"]), 2),
        "currency": expense["currency"].strip().upper(),
        "description": " ".join(
            expense["description"].split()
        ),
        "expense_date": normalized_date,
        "transformed_at": datetime.now(
            timezone.utc
        ).isoformat()
    }

    return transformed
