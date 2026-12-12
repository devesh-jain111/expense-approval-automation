# Expense Approval Routing System

A Python + Flask prototype that routes employee expense requests to the appropriate approver based on amount. The browser dashboard uses the same Python workflow and mock connector as the command-line prototype.

## Live prototype

Deploy this repository to Render using the included `render.yaml`. After deployment, add the public URL here.

## Approval rules

| Expense amount | Assigned approver |
|---|---|
| ₹1–₹10,000 | Department Manager |
| Above ₹10,000 | Finance Head |
| Invalid input | Rejected |

All valid requests remain **PENDING** for human review. The prototype never approves an expense or initiates a payment.

## Features

- Responsive browser-based expense submission dashboard.
- Quick sample scenarios for manager, finance, and invalid expenses.
- Input validation and data normalization.
- Threshold-based approval routing.
- Simulated approval connector, bounded retries, and JSONL execution logging.
- Health-check endpoint for hosting.
- Automated unit tests for workflow and web endpoints.

## Technology stack

- Python 3
- Flask
- Gunicorn (production WSGI server)
- HTML, CSS, JavaScript
- JSON and Python unittest
- Render (deployment target)

## Run locally

```bash
git clone https://github.com/devesh-jain111/expense-approval-automation
cd expense-approval-automation
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m src.server
```

Open http://127.0.0.1:8000.

## Run tests and command-line samples

```bash
python -m unittest discover -s tests -v
python -m src.run_samples
```

## API

- `GET /` — browser dashboard
- `GET /health` — hosting health check
- `POST /api/expenses` — accepts an expense JSON object and returns the workflow result

Required JSON fields: `event_id`, `employee_id`, `employee_name`, `category`, `amount`, `currency`, `description`, and `expense_date` (YYYY-MM-DD).

## Deploy to Render

1. Push the repository to GitHub.
2. Sign in to Render and choose **New → Blueprint**.
3. Connect `devesh-jain111/expense-approval-automation`.
4. Render reads `render.yaml` and creates the Python web service.
5. Wait for the deploy to finish, then open the `.onrender.com` URL.
6. Confirm the homepage loads and append `/health` to verify the service reports `healthy`.

The Render service uses `pip install -r requirements.txt` and `gunicorn src.server:app`. Render supplies the runtime `PORT`.

## Repeated submissions

Each submission is processed as a separate expense event and written to the execution log. The prototype does not claim durable duplicate suppression or idempotency across restarts.

## Safety and limitations

- Synthetic/demo information only.
- Mock approval connector only; no real company systems, email, payment rails, or finance APIs.
- Approval remains pending for a human decision.
- Connector retries are bounded to three attempts.
- Render's local filesystem may be ephemeral; logs are demonstration output, not durable audit storage.
