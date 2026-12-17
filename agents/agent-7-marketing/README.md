# Agent 7 — Marketing Agent (AuraScape Gumroad Store)

**Store:** AuraScape — https://motalebalminalmin.gumroad.com
**Status (2026-12-05):** DRAFTS ONLY. Nothing in this folder has been published, posted, scheduled, or sent anywhere. All 7 products are unpublished on Gumroad (payout setup blocked) and no Pinterest account decision has been made yet.

## What the Marketing Agent does

Agent 7 turns finished products into ready-to-post promotion — nothing more:

1. **Reads the inputs** (Agent 1's niche/keyword research + Agent 2's finished products and listing packs) and picks the promotion order from the research, not from guesswork.
2. **Writes the marketing plan** — which product first and why, a posting calendar, Pinterest boards, and honest success measures.
3. **Drafts Pinterest pins** (title, description with keywords, board, link placeholder) and builds the pin images (2:3, 1000×1500) from the product covers.
4. **Drafts short social posts** for Facebook/Instagram captions.
5. **Hands everything to the owner for approval** before anything goes live.

## Inputs

| Input | Location |
|---|---|
| Agent 1 — Trend & niche research (2026-11-30) | `../trend-niche-research-2026-11-30.md` |
| Agent 2 — Product 1: Cozy Animals Coloring Book Vol. 2, $9, 32-page PDF | `../products/01-cozy-animals-vol2/listing-pack.md` |
| Agent 2 — Product 2: Learn English with Animals Activity Pack, $9, 15-page PDF, ages 3–7 | `../products/02-english-activity-pack/listing-pack.md` |
| Agent 2 — Product 3: Rain for Sleeping 8 Hours, $12, M4A 8h + 60s preview | `../products/03-rain-8h-collection/listing-pack.md` |
| Agent 2 — Product 4: Dinosaur & Trucks Coloring Book, $7, 27-page PDF, ages 4–8 | `../products/04-dino-trucks-kids/listing-pack.md` |
| Agent 2 — Product 5: Calm Coloring for Adults, $9, 22-page PDF | `../products/05-calm-coloring-adults/listing-pack.md` |
| Bundles: Sleep Sounds Collection 32h, $19; Sleep Bundle (rain + calm coloring), $19 | `../products/03-rain-8h-collection/bundle-pack.md`, `../products/05-calm-coloring-adults/sleep-bundle-pack.md` |

## Outputs (this folder)

| File | What it is |
|---|---|
| `README.md` | This playbook |
| `marketing-plan.md` | Promotion order, 4-week calendar, boards, success measures |
| `pinterest-pins.md` | 12 ready-to-post pin drafts (10 with images + 2 bundle drafts) |
| `social-posts.md` | 5 short Facebook/Instagram posts, one per product |
| `pins/*.png` | 10 pin images, 1000×1500 (2:3), built from the product covers |
| `build-pins.py` | Script that builds the pin images (re-run it to rebuild after any cover change) |

## Rules — non-negotiable

1. **Drafts only until the owner approves the channel.** Never post, schedule, or publish anything. Never create any account (Pinterest, Gumroad, KDP, or other). Never touch a Gumroad/KDP account or listing.
2. **Every pin/post links to the Gumroad store only after products are published.** Until then, links stay as `[GUMROAD PRODUCT URL — fill in after publishing]`. A pin with a dead link is worse than no pin.
3. **Never invent sales, rankings, or "best seller" claims.** No "best seller", "most popular", "thousands sold", "5-star" or any sales figure anywhere. Agent 1 verified that no verified Gumroad sales figures exist — so none are claimed.
4. **No medical claims.** "Calm", "relaxing", "for sleeping", "wind down" are fine. Never "cures anxiety", "reduces stress", "cures insomnia", "guaranteed sleep".
5. **Use Agent 1's keywords, not invented ones.** Pin descriptions reuse the researched keywords (bold & easy, cozy coloring pages, rain sounds for sleeping, etc.).
6. **Plain, friendly English.** Short sentences. Prices and page counts copied exactly from the listing packs — never rounded or guessed.
7. **Visual check before shipping any image.** Every pin image is visually verified; any image with garbled text is dropped and noted, never shipped. (All 10 pins in this batch passed verification on 2026-12-05 — see `pinterest-pins.md`.)

## Current blockers (need the owner)

1. **Gumroad payout setup is not done** — nothing can be published, so no pin can link anywhere yet. Marketing stays in draft until the first product is live.
2. **Pinterest: start now or wait?** — the owner has not decided whether to create the Pinterest account now (and grow boards/audience while Gumroad is blocked) or wait until products are published. See `marketing-plan.md` for the recommendation and the trade-off.
3. **Brown noise in the $19 Sleep Sounds bundle** — Agent 2 flagged it as ffmpeg-synthesised, not an AuraScape track. If the owner drops it, the bundle pin (Pin 11) must be rewritten as a 3-sound / 24-hour bundle before posting.

## How to use this folder (when unblocked)

1. Owner approves the Pinterest decision and the Gumroad products go live.
2. Fill in each pin's real Gumroad product URL in `pinterest-pins.md` (replace the placeholder).
3. Create the 4 boards from `marketing-plan.md`, upload the `pins/*.png` images with the drafted titles/descriptions.
4. Post the `social-posts.md` captions on Facebook/Instagram.
5. Track only what Pinterest/Facebook actually report (impressions, saves, outbound clicks) — see "What success looks like" in `marketing-plan.md`.
