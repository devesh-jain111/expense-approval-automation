
import json

from src.workflow import process_expense


def main():
    with open(
        "data/sample_expenses.json",
        "r",
        encoding="utf-8"
    ) as file:
        expenses = json.load(file)

    print("\n===== EXPENSE APPROVAL WORKFLOW =====")

    for expense in expenses:
        print("\nProcessing:", expense["event_id"])

        result = process_expense(expense)

        print(json.dumps(result, indent=4))

    print("\n===== PROCESSING COMPLETED =====")


if __name__ == "__main__":
    main()
