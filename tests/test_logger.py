
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.logger import log_execution


class TestExecutionLogger(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.log_file = str(
            Path(self.temp_dir.name) / "logs" / "execution.jsonl"
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_log_file_created(self):
        with patch("src.logger.LOG_FILE", self.log_file):
            log_execution({"event_id": "EXP001"})

        self.assertTrue(Path(self.log_file).exists())

    def test_log_content(self):
        with patch("src.logger.LOG_FILE", self.log_file):
            log_execution({
                "event_id": "EXP001",
                "decision": "MANAGER_APPROVAL"
            })

        with open(self.log_file, encoding="utf-8") as file:
            record = json.loads(file.readline())

        self.assertEqual(record["event_id"], "EXP001")
        self.assertEqual(record["decision"], "MANAGER_APPROVAL")

    def test_multiple_log_entries(self):
        with patch("src.logger.LOG_FILE", self.log_file):
            log_execution({"event_id": "EXP001"})
            log_execution({"event_id": "EXP002"})

        with open(self.log_file, encoding="utf-8") as file:
            records = file.readlines()

        self.assertEqual(len(records), 2)

    def test_invalid_log_event(self):
        with self.assertRaises(ValueError):
            log_execution("invalid event")


if __name__ == "__main__":
    unittest.main()
