"""Load optional settings from a .env file (no external packages needed)."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "jarvis_data.json"


def load_env(path=None):
    """Read KEY=value lines from .env into a dict. Missing file = empty dict."""
    path = Path(path) if path else ROOT / ".env"
    values = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip()
    return values


def get(name, default=""):
    return os.environ.get(name) or load_env().get(name, default)
