# Listings Summary — Agent 4 (2026-12-05)

**Store:** AuraScape — https://motalebalminalmin.gumroad.com
**Status of every listing below:** DRAFT — blocked by payout. Nothing is published.

| # | Product | Price | Title (chars) | File(s) | Status |
|---|---|---|---|---|---|
| 01 | Cozy Animals Coloring Book Vol. 2 — Bold & Easy | $9 | 74 | `products/01-cozy-animals-vol2/Cozy_Animals_Coloring_Book_Vol2.pdf` (32 pp, 20.9 MB) + `cover.jpg` | Draft — blocked by payout |
| 02 | Learn English with Animals — Activity Pack (Ages 3–7) | $9 | 53 | `products/02-english-activity-pack/learn-english-with-animals-activity-pack.pdf` (15 pp, 9.9 MB) + `cover.jpg` | Draft — blocked by payout |
| 03 | Rain for Sleeping — 8 Hours Gentle Rain Sounds | $12 | 65 | `products/03-rain-8h-collection/Rain_for_Sleeping_8_Hours.m4a` (8 h, 351.6 MB) + 60 s preview MP3 + `cover.jpg` | Draft — blocked by payout (reposition of existing draft product `l/lvzilk`) |
| 04 | Dinosaur & Trucks Coloring Book for Kids Ages 4–8 | $7 | 49 | `products/04-dino-trucks-kids/dinosaur-and-trucks-coloring-book.pdf` (27 pp, 16.8 MB) + `cover.jpg` | Draft — blocked by payout |
| 05 | Calm Coloring for Adults — Bold & Easy | $9 | 38 | `products/05-calm-coloring-adults/calm-coloring-for-adults-bold-and-easy.pdf` (22 pp, 23.4 MB) + `cover.jpg` | Draft — blocked by payout |
| 06 | Sleep Sounds Collection — 32 Hours (bundle) | $19 | 84 | 4 × M4A, 8 h each: Rain + Ocean + Forest + Brown Noise (~1.4 GB total) + `cover.jpg` (from 03) | Draft — blocked by payout |
| 07 | Sleep Bundle — Rain Sounds + Calm Coloring (bundle) | $19 | 55 | `Rain_for_Sleeping_8_Hours.m4a` (8 h) + `calm-coloring-for-adults-bold-and-easy.pdf` (22 pp) + `cover.jpg` (from 05) | Draft — blocked by payout |

## Verification (all done 2026-12-05)

- Every title ≤ 140 characters (longest is 84). Character counts verified with Python `len()`.
- Every referenced file exists (checked with `ls`): 5 PDFs, 5 `cover.jpg` files, 4 × 8-hour M4A files, 1 × 60-second preview MP3.
- Page counts verified with `pdfinfo` — all match Agent 2's packs: 32 / 15 / 27 / 22 pages, all US Letter.
- Audio durations verified with `ffprobe` — all four M4A files are 8 hours (28,800 s); preview is exactly 60 s.
- No invented sales claims, no "best seller", no medical claims in any draft.

## Fixes Agent 4 made to Agent 2's packs (detail in README.md)

1. Rain bundle "save $29" claim removed — ocean/forest/brown noise are not sold separately, so the saving was not real.
2. KDP paperback note moved out of listing 04's customer-facing description into internal notes.
3. Weak tags replaced on listing 04 with Agent 1 search phrases.
4. "Vol. 1" name corrected on listing 01 — the $7 book has no "Vol. 1" title.
5. Sleep-bundle saving made explicit on listing 07: $9 + $12 = $21 separately, bundle $19, save $2.
6. Sleep-efficacy wording softened on listing 03 — no guaranteed outcome.
7. Non-search-phrase tag fixed on listing 06.
8. Cover standardised to `cover.jpg` on listing 05.

## Decisions needed from the owner

1. **Gumroad payout setup** — gating blocker for all 7 listings. Owner completes it himself and reports what payout options appear.
2. **Brown noise in the 32-hour bundle?** Keep the ffmpeg-synthesised track, or drop to a 3-sound / 24-hour bundle (price stays $19).
3. **Rename the $7 book "Vol. 1"?** Listing 01 says "our Animals Coloring Book" until confirmed.
4. **Listing 03:** confirm editing the existing draft product (`l/lvzilk`) rather than creating a fresh listing.
5. **Before publishing listing 02:** confirm the four coloring animals (chick, lamb, pig, goat) are not in the $7 book.
