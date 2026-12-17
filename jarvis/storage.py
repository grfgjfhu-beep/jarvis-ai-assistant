"""Notes and reminders saved locally in jarvis_data.json."""
import json
from datetime import datetime

from .config import DATA_FILE


def _load(path=None):
    path = path or DATA_FILE
    if path.exists():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            pass
    return {"notes": [], "reminders": []}


def _save(data, path=None):
    path = path or DATA_FILE
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def add_note(text, path=None):
    data = _load(path)
    data["notes"].append({"text": text, "at": datetime.now().isoformat(timespec="seconds")})
    _save(data, path)
    return len(data["notes"])


def list_notes(path=None):
    return _load(path)["notes"]


def add_reminder(time_hhmm, text, path=None):
    data = _load(path)
    data["reminders"].append({"time": time_hhmm, "text": text})
    _save(data, path)
    return len(data["reminders"])


def list_reminders(path=None):
    return _load(path)["reminders"]
