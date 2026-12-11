
import time

from src.config import MAX_RETRIES, RETRY_DELAY_SECONDS
from src.validator import validate_expense
from src.transformer import transform_expense
from src.router import route_expense
from src.mock_connector import submit_approval
from src.logger import log_execution


def submit_with_retries(expense, routing_decision):
    """
    Retry the mock approval connector up to MAX_RETRIES times.
    """

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            return submit_approval(expense, routing_decision)

        except Exception:
            if attempt == MAX_RETRIES:
                raise

            time.sleep(RETRY_DELAY_SECONDS)


def process_expense(expense):
    """
    Execute the complete expense approval workflow.

    Flow:
    Validate -> Transform -> Route -> Mock Approval -> Log
    """

    event_id = (
        expense.get("event_id")
        if isinstance(expense, dict)
        else None
    )

    try:
      
        is_valid, errors = validate_expense(expense)

        if not is_valid:
            result = {
                "event_id": event_id,
                "status": "REJECTED",
                "errors": errors
            }

            log_execution(result)
            return result

      
        transformed_expense = transform_expense(expense)

   
        routing_decision = route_expense(transformed_expense)

       
        approval_result = submit_with_retries(
            transformed_expense,
            routing_decision
        )

       
        log_execution({
            **approval_result,
            "status": "SUCCESS"
        })

        return approval_result

    except Exception as error:
       
        result = {
            "event_id": event_id,
            "status": "ERROR",
            "error": str(error)
        }

        log_execution(result)
        return result
