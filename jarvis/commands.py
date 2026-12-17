"""Command handling: turn one line of text into an answer/action."""
import re
import webbrowser
from datetime import datetime
from urllib.parse import quote_plus

from . import storage
from .music_loop import loop_music
from .youtube_helper import youtube_pack

SITES = {
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "facebook": "https://www.facebook.com",
    "github": "https://github.com",
    "gumroad": "https://gumroad.com",
    "gmail": "https://mail.google.com",
}

HELP = """Commands:
  help                  - show this list
  time / date           - current time and date
  open youtube          - open a website (youtube/google/facebook/github/gumroad/gmail)
  search <words>        - web search
  note <words>          - save a note
  notes                 - show your notes
  remind me at 21:00 <words> - save a reminder
  reminders             - show reminders
  youtube title <topic> - title + description + tags
  loop <file> <hours>   - loop music into a long video (needs ffmpeg)
  exit                  - quit"""


def handle(command, opener=webbrowser.open):
    """Return (reply_text, should_exit). opener is injectable for tests."""
    text = command.strip()
    low = text.lower()
    if not text:
        return "Type 'help' to see commands.", False
    if low in ("exit", "quit", "bye"):
        return "Goodbye!", True
    if low == "help":
        return HELP, False
    if low in ("time", "date", "what time is it"):
        now = datetime.now()
        return now.strftime("It is %I:%M %p, %A %d %B %Y."), False
    if low.startswith("open "):
        name = low[5:].strip()
        url = SITES.get(name)
        if url:
            opener(url)
            return f"Opening {name}...", False
        if "." in name:
            opener("https://" + name)
            return f"Opening {name}...", False
        return f"I don't know '{name}'. Try: {', '.join(SITES)}", False
    if low.startswith("search "):
        query = text[7:].strip()
        opener("https://www.google.com/search?q=" + quote_plus(query))
        return f"Searching for: {query}", False
    if low.startswith("note "):
        count = storage.add_note(text[5:].strip())
        return f"Note saved. You have {count} note(s).", False
    if low == "notes":
        notes = storage.list_notes()
        if not notes:
            return "No notes yet. Type: note <words>", False
        return "\n".join(f"{i}. {n['text']}" for i, n in enumerate(notes, 1)), False
    match = re.match(r"remind me at (\d{1,2}:\d{2})\s+(.+)", low)
    if match:
        storage.add_reminder(match.group(1), match.group(2))
        return f"Reminder saved for {match.group(1)}: {match.group(2)}", False
    if low == "reminders":
        reminders = storage.list_reminders()
        if not reminders:
            return "No reminders yet.", False
        return "\n".join(f"{r['time']} - {r['text']}" for r in reminders), False
    if low.startswith("youtube title "):
        topic = text[len("youtube title "):].strip()
        pack = youtube_pack(topic)
        return (f"TITLE:\n{pack['title']}\n\nDESCRIPTION:\n{pack['description']}"
                f"\n\nTAGS:\n{pack['tags']}"), False
    if low.startswith("loop "):
        parts = text[5:].strip().rsplit(" ", 1)
        if len(parts) == 2:
            return loop_music(parts[0], parts[1]), False
        return "Usage: loop <music-file> <hours>   example: loop music.mp3 3", False
    return "I don't understand. Type 'help'.", False
