# Expense Approval Routing System

A Python-based prototype that automatically routes employee expense requests to the appropriate approver based on expense amount.

## Project Overview

This project demonstrates an automated expense approval workflow using synthetic data and a simulated connector. It does not connect to any real company system or perform actual payments.

## Approval Rules

| Expense Amount | Assigned Approver  |
| -------------- | ------------------ |
| ₹1 – ₹10,000   | Department Manager |
| Above ₹10,000  | Finance Head       |

All approval requests remain in **PENDING** status until a human approves them.

## Features

- Expense input using a JSON file.
- Input validation.
- Data transformation and normalization.
- Automatic approval routing.
- Simulated approval connector.
- Bounded retry mechanism (maximum 3 attempts).
- Execution logging in JSON Lines format.
- Error handling and invalid-event rejection.
- Unit tests for normal, invalid, failure, and recovery scenarios.

## Technology Stack

- Python 3
- JSON
- unittest
- Git

## Project Structure

```text
expense-approval-automation/
├── data/
│   └── sample_expenses.json
├── docs/
│   ├── architecture.md
│   └── implementation-notes.md
├── logs/
├── src/
│   ├── approval.py
│   ├── config.py
│   ├── logger.py
│   ├── mock_connector.py
│   ├── router.py
│   ├── run_samples.py
│   ├── server.py
│   ├── transformer.py
│   ├── validator.py
│   └── workflow.py
├── tests/
├── requirements.txt
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/devesh-jain111/expense-approval-automation
cd expense-approval-automation
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the unit tests

```bash
python -m unittest discover -s tests -v
```

### 5. Run the sample workflow

```bash
python -m src.run_samples
```

## Execution Logging

Execution records are stored locally in:

```text
logs/execution.jsonl
```

The log records successful executions, rejected inputs, and simulated connector failures.

## Safety and Limitations

- Uses fictional employee and expense information.
- Uses a mock approval connector only.
- Does not connect to real financial or company systems.
- Does not execute payments.
- Human approval is required before any actual external action.
- Retry attempts are limited to prevent endless retries.

## Testing

The project includes automated unit tests covering validation, transformation, routing, logging, connector behavior, retry handling, and error recovery.

## Project Status

Developed as a three-day AI Automation technical assessment project.
