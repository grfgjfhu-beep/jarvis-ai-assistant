# Agent 4 — SEO & E-commerce Listing Agent: Playbook

**Store:** AuraScape — https://motalebalminalmin.gumroad.com
**Agent 4 status:** Drafts complete, 2026-12-05. **Nothing is published.** All 7 listings are draft files only.

## What the listing agent does

Agent 4 turns Agent 2's finished products into publish-ready Gumroad listing drafts — one file per listing, ready to paste into Gumroad the moment the payout block is cleared. Agent 4 does **not** publish, does not touch any Gumroad/KDP account, does not post to social media, and does not create any repo.

## Inputs

1. **Agent 2 listing packs** (the source of truth for what's inside each product):
   - `../products/01-cozy-animals-vol2/listing-pack.md`
   - `../products/02-english-activity-pack/listing-pack.md`
   - `../products/03-rain-8h-collection/listing-pack.md`
   - `../products/03-rain-8h-collection/bundle-pack.md` ($19 rain bundle)
   - `../products/04-dino-trucks-kids/listing-pack.md`
   - `../products/05-calm-coloring-adults/listing-pack.md`
   - `../products/05-calm-coloring-adults/sleep-bundle-pack.md` ($19 sleep bundle)
2. **Agent 1 keywords & pricing** — `../trend-niche-research-2026-11-30.md` (top-10 niches, search phrases, price ranges). Tags must come from these researched phrases, not invented ones.
3. **The product files themselves** — every file a listing names was checked with `ls` / `pdfinfo` / `ffprobe` before the draft was written (see "Verification log" below).

## Outputs (this folder)

| File | Listing |
|---|---|
| `01-cozy-animals-vol2-gumroad-listing.md` | Cozy Animals Coloring Book Vol. 2 — $9 |
| `02-english-activity-pack-gumroad-listing.md` | Learn English with Animals Activity Pack — $9 |
| `03-rain-8h-collection-gumroad-listing.md` | Rain for Sleeping — 8 Hours — $12 (reposition of the existing draft product) |
| `04-dino-trucks-kids-gumroad-listing.md` | Dinosaur & Trucks Coloring Book for Kids Ages 4–8 — $7 |
| `05-calm-coloring-adults-gumroad-listing.md` | Calm Coloring for Adults — Bold & Easy — $9 |
| `06-sleep-sounds-collection-32h-gumroad-listing.md` | Sleep Sounds Collection — 32 Hours — $19 bundle |
| `07-sleep-bundle-rain-coloring-gumroad-listing.md` | Sleep Bundle — Rain Sounds + Calm Coloring — $19 bundle |
| `listings-summary.md` | One-table overview: product, price, title length, file(s), status |
| `README.md` | This playbook |

## Rules (binding — every listing in this folder follows them)

1. **Titles ≤ 140 characters.** Every draft states its exact character count (all 7 are 38–84 chars). Keyword first where possible; no keyword stuffing.
2. **Descriptions are honest and complete.** Each states: what's inside (itemised), format, page count or duration, file type, paper size (US Letter 8.5 × 11 in for PDFs), and print/download instructions. Nothing is promised that the file doesn't contain.
3. **No invented sales claims.** No "best seller", no rankings, no sales figures, no "everyone loves it". Agent 1 confirmed no verified Gumroad sales figures exist.
4. **No medical claims.** "Calm" and "relaxing" are fine. Never "cures anxiety", "reduces stress", "cures insomnia", or "guaranteed sleep". Sleep audio is described as "made for falling asleep / to listen to as you fall asleep", never as a treatment or a guaranteed result.
5. **Tags are real search phrases** from Agent 1's research (e.g. "bold and easy coloring book", "rain sounds for sleeping", "dinosaur coloring book for kids"). Max 10 tags per listing, comma-separated.
6. **Every listing states instant download** and the delivery format: "printable PDF" for coloring/activity books, "audio file (M4A)" for sleep sounds.
7. **Prices match Agent 1's guidance and Agent 2's packs:** printable PDFs $7–$9, single 8-hour audio $12, bundles $19. Bundle savings are only claimed when the comparison is real (see Fix #1 and Fix #5 below — a saving vs products that are not sold separately is not a saving).
8. **No cross-listing confusion.** KDP/paperback notes, build scripts, source-art notes and internal warnings stay in the "Internal notes" section of each draft — never in the customer-facing description.
9. **Before-publish check on every draft:** Gumroad payout setup must be complete first. Publishing is currently **blocked** (no bank payout option for Bangladesh; only PayPal, which cannot receive in Bangladesh). No draft may be published until the owner completes payout setup and confirms it.

## Fixes Agent 4 made to Agent 2's packs

These were found during verification and are already applied in the final drafts below (each draft also notes its fix):

1. **Rain bundle saving claim removed (03 bundle-pack).** The pack said "save $29 vs buying the four 8-hour sounds separately at $12 each" — but ocean, forest and brown noise are **not** sold separately at $12, so the $29 saving is not a real comparison. The final draft states only the verifiable fact: four 8-hour sounds, 32 hours total, $19.
2. **KDP note removed from the customer-facing description (04).** The pack put "the same interior is print-ready for a $9.99 KDP paperback" inside the Gumroad description. Gumroad buyers don't need KDP information; it is moved to the draft's internal notes.
3. **Weak tags replaced (04).** Generic tags "coloring book" and "ages 4-8" replaced with Agent 1 search phrases: "dinosaur coloring book for kids", "truck coloring book for kids", "dinosaur coloring pages ages 4-8", "construction vehicles coloring".
4. **"Vol. 1" name corrected (01).** The pack said "Pairs with Cozy Animals Coloring Book Vol. 1" — the existing $7 book is not titled "Vol. 1" anywhere. The draft says "Pairs with our Animals Coloring Book" to avoid inventing a product name. (Owner decision: if he wants to rename the $7 book "Vol. 1", say so and the draft will be updated.)
5. **Sleep-bundle saving made explicit and verifiable (05 sleep-bundle-pack).** The pack said only "less than the two products bought separately". The draft states the arithmetic: $9 + $12 = $21 separately, bundle $19, save $2.
6. **Sleep-efficacy wording softened (03).** "Helps you fall asleep and stay asleep all night" softened to "made for falling asleep" / "to listen to as you fall asleep" — no guaranteed outcome.
7. **Bundle tag fixed (03 bundle-pack).** "rain ocean forest brown noise" is not a search phrase; replaced with "forest sounds for sleep" and "ocean sounds for sleep" from Agent 1's keyword sets.
8. **Cover choice standardised (05).** The pack cited a `.webp` art file as the cover; a finished `cover.jpg` (850 × 1100) also exists in the product folder. The draft uses `cover.jpg` as the Gumroad cover (simpler, verified) and lists the `.webp` as an alternate preview image.

## Verification log (2026-12-05, Agent 4)

- **All 14 referenced files exist** (checked with `ls`): 5 PDFs, 5 `cover.jpg` files, 4 × 8-hour M4A files, 1 × 60-second preview MP3.
- **Page counts verified with `pdfinfo`** — all match Agent 2's packs exactly: Vol. 2 = 32 pages, Activity Pack = 15 pages, Dino & Trucks = 27 pages, Calm Coloring = 22 pages. All US Letter (612 × 792 pts).
- **Audio durations verified with `ffprobe`** — all four M4A files are 8 hours (28,800 s; brown noise 28,801 s), preview MP3 is exactly 60 s.
- **Cover sizes:** 850 × 1100 px for the four coloring/activity books and Calm Coloring; 1600 × 2000 px for the rain cover.
- **File sizes:** Vol. 2 PDF 20.9 MB; Activity Pack PDF 9.9 MB; Rain M4A 351.6 MB; Ocean 352.4 MB; Forest 352.4 MB; Brown Noise 352.2 MB; Dino & Trucks PDF 16.8 MB; Calm Coloring PDF 23.4 MB; preview MP3 0.96 MB.
- **Title lengths verified** (Python `len()`): 74, 53, 65, 49, 38, 84, 55 chars — all ≤ 140.
- **No invented claims, no medical claims** in any final draft (checked line by line against the rules above).
- **Not verified by Agent 4 (left as before-publish checks):** that the Activity Pack's four coloring animals (chick, lamb, pig, goat) are absent from the existing $7 Animals Coloring Book — Agent 2 asserts this; confirm against the Vol. 1 animal list before publishing listing 02. Whether the owner wants brown noise kept in the 32-hour bundle (see listing 06).

## Things needing the owner's decision

1. **Gumroad payout setup** — the gating blocker for ALL 7 listings. The owner must complete the payout setup himself (attestations + location save, then report what payout options appear). Nothing publishes before this.
2. **Brown noise in the 32-hour bundle?** The brown-noise track is ffmpeg-synthesised, not an AuraScape track. Keep it in the bundle as-is, or drop it and sell a 3-sound / 24-hour bundle instead (price would stay $19; the draft would then say 24 hours, 3 sounds).
3. **Rename the existing $7 book "Vol. 1"?** Listing 01 currently says "our Animals Coloring Book" to avoid inventing a title. If the owner confirms "Vol. 1", the draft will be updated.
4. **Existing $12 Gumroad product (listing 03):** it is a reposition of the live draft at https://motalebalminalmin.gumroad.com/l/lvzilk, which currently has no cover and no file attached. Applying listing 03 means editing that draft (title, description, cover, file) — not creating a new product. Confirm this is what he wants rather than a fresh listing.
