# Skills / স্কিল ফাইল

These files are the owner's working rules and skill lists for Jarvis.

- `master-form.md` — কাজের নিয়ম (master form): read fully before any channel/video work.
- `youtube-skill-list.md` — YouTube skill list.
- `business-skill-list.md` — business/website skill list.
- `skill-list-2027.md` — 2027 skill list.
- `documentary-motion-skill.md` — documentary realistic-motion skill.
- `video-mistakes-never-again.md` — mistakes that must never be repeated.

## How Jarvis uses them / Jarvis কীভাবে ব্যবহার করবে

When an AI API key is connected (see `.env.example` in the repo root), Jarvis
should read the relevant skill file here before doing that kind of work and
follow its rules. Without an API key, Jarvis has no AI brain of its own, so
these files are reference documents only — they do not change its built-in
commands by themselves.

AI API key যোগ করা থাকলে Jarvis কাজের আগে এখানকার সংশ্লিষ্ট skill ফাইল
পড়ে সেই নিয়ম মেনে কাজ করবে। Key না থাকলে এগুলো শুধু reference ফাইল,
Jarvis-এর built-in command নিজে থেকে বদলাবে না।
