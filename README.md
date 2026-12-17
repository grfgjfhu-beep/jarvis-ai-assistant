# Jarvis AI Assistant

A simple, honest personal assistant that runs on your own PC.
নিজের PC-তে চলা সহজ একজন ব্যক্তিগত সহকারী।

## What it can do / যা পারবে
- Tell the time and date / সময় ও তারিখ বলা
- Open websites (YouTube, Google, Facebook, GitHub, Gumroad) / ওয়েবসাইট খোলা
- Web search in your browser / ব্রাউজারে সার্চ করা
- Save notes and reminders on your PC / নোট ও রিমাইন্ডার সেভ করা
- Make YouTube title + description + tags templates / YouTube title, description, tags বানানো
- Loop a music file into a long sleep video with ffmpeg / ffmpeg দিয়ে music loop করে লম্বা ভিডিও বানানো
- Optional voice input/output if you install the voice packages / চাইলে voice-এ কথা বলা

## What it cannot do / যা পারবে না
- It cannot log in to your accounts or upload videos for you.
  তোমার account-এ login বা video upload করতে পারবে না।
- It cannot generate realistic AI video by itself (that needs a paid/free video API key).
  নিজে realistic AI video বানাতে পারবে না (এর জন্য আলাদা video API key লাগে)।
- It does not send your data anywhere. Notes stay on your PC.
  তোমার তথ্য কোথাও পাঠায় না। নোট তোমার PC-তেই থাকে।

## Run it / চালানোর নিয়ম (Windows PC)
1. Install Python from https://www.python.org/downloads/ (tick "Add Python to PATH").
2. Download this repo: green **Code** button → **Download ZIP** → unzip it.
3. Open the folder, click the address bar, type `cmd`, press Enter.
4. Type: `python main.py`
5. Type a command, for example `help`, `time`, `open youtube`, `note buy milk`, `exit`.

No packages are needed for text mode. For voice mode (optional):
`pip install -r requirements.txt` then `python main.py --voice`

## Commands / কমান্ড
| Command | Example |
|---|---|
| help | `help` |
| time / date | `time` |
| open a site | `open youtube` |
| search | `search rain sounds for sleeping` |
| note | `note upload video at 9 pm` |
| show notes | `notes` |
| reminder | `remind me at 21:00 upload video` |
| reminders | `reminders` |
| YouTube helper | `youtube title rain sounds bamboo forest` |
| music loop | `loop music.mp3 3` (3 hours, needs ffmpeg) |
| exit | `exit` |

## Configuration / সেটিং
Copy `.env.example` to `.env` if you want to add optional API keys later.
Never share your `.env` file or real keys with anyone.
`.env.example` কপি করে `.env` বানাও। আসল key কাউকে দিও না।

## Tests
`python -m unittest discover tests`

## Skills / স্কিল
The `skills/` folder holds the owner's master form and skill lists.
With an AI API key connected, Jarvis reads the relevant skill file before
that kind of work; without a key they are reference files only.
`skills/` ফোল্ডারে master form ও skill list আছে। AI API key থাকলে Jarvis
কাজের আগে সংশ্লিষ্ট skill পড়বে; key না থাকলে এগুলো reference মাত্র।
