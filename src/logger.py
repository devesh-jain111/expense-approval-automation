
import json
from datetime import datetime, timezone
from pathlib import Path

from src.config import LOG_FILE


def log_execution(event):
    """
    Save one workflow execution event to a JSONL file.
    Each event is stored on a separate line.
    """

    if not isinstance(event, dict):
        raise ValueError("Log event must be a dictionary.")

    log_path = Path(LOG_FILE)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    log_record = {
        "logged_at": datetime.now(timezone.utc).isoformat(),
        **event
    }

    with log_path.open("a", encoding="utf-8") as file:
        file.write(json.dumps(log_record) + "\n")

    return log_record
