# Expense Approval Routing System

## Implementation Notes

## Day 1 — Planning and Design

### 1. Project Objective

Build a standalone expense approval routing prototype that validates expense submissions, determines the appropriate approval authority based on expense amount, and records workflow decisions.

### 2. Trigger

- Trigger type: Manual JSON file trigger
- Input file: `data/sample_expenses.json`
- Execution command: `python -m src.run_samples`

### 3. Input Schema

| Field         | Description             |
| ------------- | ----------------------- |
| event_id      | Unique expense event ID |
| employee_id   | Employee identifier     |
| employee_name | Employee name           |
| category      | Expense category        |
| amount        | Expense amount          |
| currency      | Currency code           |
| description   | Expense description     |
| expense_date  | Expense submission date |

### 4. Approval Routing Rules

- Amount up to ₹10,000: Department Manager
- Amount above ₹10,000: Finance Head
- Invalid expenses: Rejected

The ₹10,000 threshold is an assumption for this prototype.

### 5. Planned Workflow

1. Receive expense input.
2. Validate required fields and amount.
3. Transform and normalize expense data.
4. Determine the approval authority.
5. Submit to a mock approval connector.
6. Record the execution result.
7. Handle errors safely.

### 6. Synthetic Test Events

| Event ID |  Amount | Expected Result    |
| -------- | ------: | ------------------ |
| EXP001   |  ₹8,000 | Department Manager |
| EXP002   | ₹25,000 | Finance Head       |
| EXP003   |   -₹500 | Rejected           |

### 7. Architecture and Safety

- Local Python-based prototype.
- Synthetic test data only.
- Mock approval connector.
- Human approval remains pending.
- No real payment or external company integration.

---

## Day 2 — Workflow Implementation

### 1. Implemented Components

1. Input validation
2. Expense data transformation
3. Threshold-based approval routing
4. Mock approval connector
5. JSONL execution logging
6. Error handling
7. Bounded retry mechanism

### 2. Approval Routing Rules

- Amount up to ₹10,000: Department Manager
- Amount above ₹10,000: Finance Head
- Invalid expenses: Rejected

### 3. Retry Configuration

- Maximum attempts: 3
- Retry delay: 1 second
- All retries exhausted: Error recorded in logs

### 4. Testing Results

- Total automated tests: 36
- Passed: 36
- Failed: 0

### 5. Sample Execution

- EXP001 (₹8,000): Manager approval pending
- EXP002 (₹25,000): Finance approval pending
- EXP003 (-₹500): Rejected

### 6. Failure and Recovery Testing

- Temporary connector failure followed by successful recovery.
- Permanent connector failure after three attempts.
- Error status and event ID verified in execution logs.

### 7. Safety

- Synthetic test data only.
- Mock connector only.
- No real external service or payment execution.
- Approval remains pending for human review.

## Day 3 – Security Inspection and Final Preparation

### Security Inspection

- Verified that `venv/`, `.env`, Python cache files, and execution logs are excluded through `.gitignore`.
- Confirmed that `logs/execution.jsonl` and `.env` are ignored by Git.
- Confirmed that no log files or `.env` files are tracked in the repository.
- Scanned project files for common secret patterns such as passwords, API keys, secrets, and access tokens.
- No matching secret patterns were found.

### Execution Log Inspection

Inspected the execution log containing 11 records:

- SUCCESS: 8 records
- REJECTED: 1 record
- ERROR: 2 records

The ERROR records represent simulated connector failures. Failure and recovery behavior was verified through automated tests.

### Documentation

- Created the README with project overview, approval rules, features, technology stack, setup instructions, testing instructions, and safety limitations.
- Confirmed that the project uses Python standard-library modules and requires no additional third-party dependencies.

### Safety

- The project uses synthetic expense data.
- The approval connector is simulated.
- No real company system or payment service is connected.
- No actual external financial action is performed.
