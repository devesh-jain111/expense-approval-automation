# Expense Approval Routing System

## Implementation Notes

## Day 1 — Planning and Design

### Project Objective
Build a standalone expense approval routing prototype that validates expense submissions, determines the appropriate approval authority based on expense amount, and records workflow decisions.

### Trigger
- Day 1 trigger: Manual JSON file at `data/sample_expenses.json`.
- CLI execution: `python -m src.run_samples`.
- Web trigger added later: Flask dashboard form calling `POST /api/expenses`.

### Input Schema

| Field | Description |
|---|---|
| event_id | Expense event identifier |
| employee_id | Employee identifier |
| employee_name | Employee name |
| category | Expense category |
| amount | Expense amount |
| currency | Currency code |
| description | Expense description |
| expense_date | Expense submission date |

### Approval Rules
- Amount up to ₹10,000: Department Manager.
- Amount above ₹10,000: Finance Head.
- Invalid expenses: Rejected.
- The ₹10,000 threshold is an assumption for this prototype.

### Synthetic Test Events

| Event ID | Amount | Expected result |
|---|---:|---|
| EXP001 | ₹8,000 | Department Manager |
| EXP002 | ₹25,000 | Finance Head |
| EXP003 | -₹500 | Rejected |

---

## Day 2 — Workflow Implementation

Implemented components:
1. Input validation.
2. Expense data transformation.
3. Threshold-based approval routing.
4. Mock approval connector.
5. JSONL execution logging.
6. Error handling.
7. Bounded retry mechanism.

Retry configuration:
- Maximum attempts: 3.
- Retry delay: 1 second.
- If all attempts fail, an ERROR record is written to the log.

Original workflow test result: 36 tests passed before adding the web layer.

Failure and recovery scenarios:
- Temporary connector failure followed by successful recovery.
- Permanent connector failure after three attempts.
- Error status and event ID verified in execution logs.

---

## Day 3 — Security Inspection and Final Preparation

### Security Inspection
- Verified that virtual environments, `.env`, Python cache files, and execution logs are excluded through `.gitignore`.
- Confirmed that no log files or `.env` files are tracked in the repository.
- Scanned project files for common secret patterns.
- No matching secret patterns were found.

### Execution Log Inspection
The inspected local log contained 11 records:
- SUCCESS: 8.
- REJECTED: 1.
- ERROR: 2.

The ERROR records represent simulated connector failures. Failure and recovery behaviour was verified through automated tests.

### Safety
- Synthetic test data only.
- Mock connector only.
- No real external service or payment execution.
- Approval remains pending for human review.

---

## Web Interface and Deployment Extension

### Flask Application
- Added a responsive ExpenseFlow dashboard using Flask, HTML, CSS, and JavaScript.
- Added sample scenarios for manager routing, finance routing, and invalid input.
- Added `POST /api/expenses` to call the existing `process_expense()` workflow.
- Added `GET /health` for deployment health checks.
- Added a 16 KB request-size limit and explicit JSON payload validation.
- Added automated web tests for the homepage, health endpoint, malformed payload, valid routing, rejected expense, and workflow failure.

### Hosting Configuration
- Flask is served by Gunicorn in production.
- `Procfile` and `render.yaml` define the Render web service.
- The service binds to Render's assigned `PORT`.
- Render's free instance may sleep when idle and its local filesystem is ephemeral; JSONL logs are demonstration output, not permanent audit storage.

### Repeated Event Behaviour
Each incoming request is processed independently. Reusing an event ID does not automatically deduplicate a request. A new event ID should be used for each distinct expense submission.

### Final Verification After Deployment
1. Run the complete test suite.
2. Open the public homepage and verify `/health`.
3. Submit manager, finance, and invalid sample events through the browser.
4. Capture genuine screenshots of the deployed website and results.
5. Add the verified public URL and screenshots to the presentation and final ZIP.
