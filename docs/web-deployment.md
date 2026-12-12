# Web Deployment Notes

## Architecture

Browser form → Flask `POST /api/expenses` → existing Python workflow → validation → transformation → threshold router → mock approval connector → execution logger → JSON response.

## Render configuration

The repository includes `render.yaml`:

- Runtime: Python
- Build: `pip install -r requirements.txt`
- Start: `gunicorn src.server:app`
- Health check: `/health`

## Deployment checklist

1. Connect the public GitHub repository to Render as a Blueprint.
2. Wait for the first deploy to complete.
3. Open the public service URL.
4. Confirm `/health` returns JSON with status `healthy`.
5. Submit the ₹8,000 sample and verify Department Manager / PENDING.
6. Submit the ₹25,000 sample and verify Finance Head / PENDING.
7. Submit the negative amount sample and verify REJECTED.
8. Capture genuine browser screenshots for the presentation.

## Important limitations

This is a demo application. Every request is processed through the mock connector. No approval is granted and no external action is performed. Render's default filesystem can be ephemeral, so local JSONL logs are not a durable audit database. Repeated event IDs are processed as independent submissions.
