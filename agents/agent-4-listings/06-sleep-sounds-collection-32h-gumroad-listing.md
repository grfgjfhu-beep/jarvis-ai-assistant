# Gumroad Listing Draft — 06 — Sleep Sounds Collection, 32 Hours (BUNDLE)

**Status:** DRAFT — do not publish. Blocked by Gumroad payout setup (see "Before publish" below).
**Source pack:** `../products/03-rain-8h-collection/bundle-pack.md` (Agent 2)
**Keywords source:** Agent 1 research, niches 3 + 10 (rain / sleep sounds; sleep-audio bundles $15–$29)

## Final title

> Sleep Sounds Collection — 32 Hours: Rain, Ocean, Forest & Brown Noise for Deep Sleep

- **Character count: 84** (limit 140 — OK)

## Price

**$19** — within Agent 1's $15–$29 bundle range. No saving claim is made, because the ocean, forest and brown-noise sounds are not sold separately (see "Internal notes").

## URL slug suggestion

`sleep-sounds-collection-32-hours`

## Description (paste into Gumroad)

Four full nights of sleep sounds in one collection — 32 hours total. One file for each night, or pick your favorite and listen to it all week.

**What you get (4 audio files, 8 hours each):**
- Gentle Rain — soft rhythmic rain on leaves, no music
- Ocean — calm moonlight ocean waves
- Forest — quiet night forest lake ambience
- Brown Noise — steady deep brown noise

All files are M4A audio — they play on iPhone, Android, Windows and Mac. Instant download, listen offline. No music, no talking, no ads.

**Made for:** falling asleep, focus, reading, meditation, and calm background sound while you work.

From AuraScape Audio.

**Format:** 4 audio files, M4A (AAC, 96 kbps), 8 hours each = 32 hours total. Instant download.

## Tags (10, comma-separated)

sleep sounds bundle, 8 hours sleep sounds, rain sounds for sleeping, ocean sounds for sleep, forest sounds for sleep, brown noise for sleep, sleep audio collection, white noise for sleep, deep sleep sounds, aurascape

## Cover / file checklist (verified to exist, 2026-12-05)

- [x] `../products/03-rain-8h-collection/Rain_for_Sleeping_8_Hours.m4a` — 8 hours (28,800 s), 351.6 MB (verified with `ffprobe`; approved v6 rim-jhim rain)
- [x] `../products/03-rain-8h-collection/Ocean_for_Sleeping_8_Hours.m4a` — 8 hours (28,800 s), 352.4 MB (verified with `ffprobe`)
- [x] `../products/03-rain-8h-collection/Forest_for_Sleeping_8_Hours.m4a` — 8 hours (28,800 s), 352.4 MB (verified with `ffprobe`)
- [x] `../products/03-rain-8h-collection/Brown_Noise_for_Sleeping_8_Hours.m4a` — 8 hours (28,801 s), 352.2 MB (verified with `ffprobe`)
- [x] Cover image: reuse `../products/03-rain-8h-collection/cover.jpg` — 1600 x 2000 px, 491 KB (or a bundle cover made from the same art)
- [ ] Attach all four M4A files to the bundle listing; upload `cover.jpg` as the cover image.

## Before publish

- [ ] **Gumroad payout setup must be complete first.** Publishing is blocked until the owner completes payout setup and confirms it. Do not publish before that.
- [ ] **Owner decision — brown noise:** the brown-noise track is ffmpeg-synthesised, not an AuraScape track (see "Internal notes"). Confirm: keep it in the bundle as-is, or drop it and sell a 3-sound / 24-hour bundle instead. If dropped, this draft must be updated (title, description, tags, price stays $19) before publishing.
- [ ] Check each of the four files attaches correctly in the Gumroad preview before publishing (total bundle size ~1.4 GB).

## Internal notes (do not publish)

- Fix applied by Agent 4: the pack's "save $29 vs buying the four 8-hour sounds separately at $12 each" claim was REMOVED. Ocean, forest and brown noise are not sold separately at $12, so the $29 saving is not a real comparison and must not appear in the listing. The draft states only the verifiable fact: four 8-hour sounds, 32 hours total, $19.
- Fix applied by Agent 4: the tag "rain ocean forest brown noise" (not a search phrase) replaced with "forest sounds for sleep" and "ocean sounds for sleep".
- Agent 2 notes: rain, ocean and forest are stream copies of the audio tracks of existing AuraScape 8-hour video masters (no re-encoding). Ocean = Dec 9 "Moonlight Ocean" 8h; Forest = Dec 29 "Midnight Forest Lake" 8h. Brown noise was synthesised with ffmpeg (`anoisesrc=color=brown`), 10 minutes encoded once, then looped 48x with stream copy to 8 hours, with 2-second fades at the loop points. It is a plain steady noise, not a mix.
- If brown noise is dropped: adjust the copy to 3 sounds / 24 hours. Price can stay $19.
- No sales figures, no "best seller", no medical claims in this listing.
