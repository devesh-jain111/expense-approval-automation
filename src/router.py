
from src.config import MANAGER_APPROVAL_LIMIT


def route_expense(expense):
    """
    Decide the appropriate approval authority
    based on the expense amount.
    """

    if not isinstance(expense, dict):
        raise ValueError("Expense must be a dictionary.")

    amount = expense.get("amount")

    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        raise ValueError("Expense amount must be numeric.")

    if amount <= 0:
        raise ValueError("Expense amount must be greater than zero.")

    if amount <= MANAGER_APPROVAL_LIMIT:
        return {
            "approver": "Department Manager",
            "decision": "MANAGER_APPROVAL",
            "approval_status": "PENDING",
            "decision_reason": (
                "Expense is within the manager approval limit."
            )
        }

    return {
        "approver": "Finance Head",
        "decision": "FINANCE_APPROVAL",
        "approval_status": "PENDING",
        "decision_reason": (
            "Expense exceeds the manager approval limit."
        )
    }
