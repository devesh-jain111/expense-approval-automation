
from datetime import datetime, timezone


def submit_approval(expense, routing_decision):
    """
    Simulate submitting an expense for human approval.
    No real external service is contacted.
    """

    if not isinstance(expense, dict):
        raise ValueError("Expense must be a dictionary.")

    if not isinstance(routing_decision, dict):
        raise ValueError("Routing decision must be a dictionary.")

    required_fields = ["approver", "decision"]

    for field in required_fields:
        if not routing_decision.get(field):
            raise ValueError(f"Missing routing field: {field}")

    return {
        "event_id": expense.get("event_id"),
        "employee_id": expense.get("employee_id"),
        "amount": expense.get("amount"),
        "approver": routing_decision["approver"],
        "decision": routing_decision["decision"],
        "approval_status": "PENDING",
        "submitted_at": datetime.now(timezone.utc).isoformat(),
        "connector": "MOCK_APPROVAL_SERVICE",
        "message": "Expense submitted for simulated human approval."
    }
