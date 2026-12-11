The Expense Approval Routing System is a Python-based automation prototype that validates expense submissions, categorizes them according to their amount, and identifies the appropriate approval authority.

The project uses simulated data and mock connectors. No real company systems or external payment services are connected.

- Trigger type: HTTP Webhook
- HTTP method: POST
- Endpoint: /expenses
- Host: 127.0.0.1
- Port: 8000
- Input format: JSON

The trigger will receive an expense submission as a JSON event.

Each expense event must contain the following fields:

| Field         | Data Type | Description               |
| ------------- | --------- | ------------------------- |
| event_id      | String    | Unique expense event ID   |
| employee_id   | String    | Employee identification   |
| employee_name | String    | Employee name             |
| category      | String    | Expense category          |
| amount        | Number    | Expense amount            |
| currency      | String    | Currency code             |
| description   | String    | Expense description       |
| expense_date  | String    | Date in YYYY-MM-DD format |

Validation rules:

- All required fields must be present.
- Required text fields cannot be empty.
- Expense amount must be a positive number.
- Currency must be INR.
- Expense date must follow YYYY-MM-DD format.

For this prototype, the following approval limits are assumed:

| Expense Amount | Approval Authority |
| -------------- | ------------------ |
| ₹1 – ₹10,000   | Department Manager |
| Above ₹10,000  | Finance Head       |

Note: These thresholds are prototype assumptions, not actual company policies.

1. HTTP Trigger
   - Receives expense information through a POST request.

2. Input Validation
   - Checks required fields, amount, currency and date.

3. Data Transformation
   - Normalizes employee details, category, amount and currency.

4. Threshold Router
   - Determines the appropriate approval authority.

5. Mock Approval Connector
   - Simulates the approval routing process.

6. Human Approval
   - Keeps approval pending until a human decision is recorded.
   - No external action is performed automatically.

7. Execution Logger
   - Records the event, decision and execution status.

8. Error Handling
   - Rejects invalid inputs and records the reason.

Input amount: ₹8,000

Expected result:

{
"event_id": "EXP001",
"employee_id": "EMP101",
"amount": 8000.0,
"currency": "INR",
"approver": "Department Manager",
"decision": "MANAGER_APPROVAL",
"approval_status": "PENDING",
"decision_reason": "Expense is within the manager approval limit."
}

Input amount: ₹25,000

Expected result:

{
"event_id": "EXP002",
"employee_id": "EMP102",
"amount": 25000.0,
"currency": "INR",
"approver": "Finance Head",
"decision": "FINANCE_APPROVAL",
"approval_status": "PENDING",
"decision_reason": "Expense exceeds the manager approval limit."
}

Input amount: -₹500

Expected result:

{
"event_id": "EXP003",
"status": "REJECTED",
"reason": "Expense amount must be greater than zero."
}

- Invalid events will be rejected safely.
- Validation errors will be recorded.
- Simulated connector failures will be logged.
- Retry handling will be implemented in the next development phase.

- Only synthetic test data will be used.
- Mock connectors will simulate external services.
- Human approval will be required before any external action.
- No real payments or company-system updates will occur.

- Trigger mapped.
- Input schema defined.
- Workflow nodes identified.
- Expected outputs documented.
- Three synthetic test events prepared.
