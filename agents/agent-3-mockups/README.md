# Agent 3 — Visual Mockup Agent (Playbook)

**Store:** AuraScape — https://motalebalminalmin.gumroad.com
**Agent:** Agent 3 of the seven-agent art/design selling pipeline.
**Status:** Built Dec 5, 2026. All 5 products have at least 1 hero mockup; 7 mockups total, all visually verified.

## What the mockup agent does

Turns each finished product (Agent 2's covers and PDFs) into realistic, clean
listing images that show a buyer what the product looks like in real life —
without ever misrepresenting what the product is.

- **Coloring books / activity pack (Products 01, 02, 04, 05):** the book cover
  shown standing on a desk/table or lying flat, with pencils, crayons or a cup
  of tea beside it. The products are printable PDFs, so the mockup shows the
  cover as a printed book — that is the honest, standard way to present a
  printable book listing. The listing text (from the listing-pack) must still
  say clearly that it is a printable PDF / instant download.
- **Rain audio (Product 03):** the cover art shown on a phone screen on a
  nightstand in a dark, calm bedroom. This is a **digital audio** product —
  never show it as a CD, vinyl, cassette, or any other physical object that
  does not exist.

## Inputs

From `../products/` (Agent 2's output):

| Product | Input used |
|---|---|
| 01 Cozy Animals Vol. 2 ($9) | `01-cozy-animals-vol2/cover.jpg` + `listing-pack.md` |
| 02 English Activity Pack ($9) | `02-english-activity-pack/cover.jpg` + `listing-pack.md` |
| 03 Rain for Sleeping 8 Hours ($12) | `03-rain-8h-collection/cover.jpg` + `listing-pack.md` |
| 04 Dinosaur & Trucks ($7) | `04-dino-trucks-kids/cover.jpg` + `listing-pack.md` |
| 05 Calm Coloring for Adults ($9) | `05-calm-coloring-adults/cover.jpg` + `listing-pack.md` |

Method: image-edit generation from the real `cover.jpg` of each product, with
a prompt describing only the scene (desk, pencils, bedroom, lamp). The cover
itself is passed in as the image to edit, so the title, art and layout stay
the product's own — never re-typed or re-drawn from a text prompt.

## Outputs

- **Hero mockup** (1 per product): the main listing image. Use as the Gumroad
  listing gallery image / first image after the cover.
- **Extra angle / context mockup** (flat lay): for the two $9 coloring books
  (01 and 05) — a second gallery image showing the book flat with supplies.
- **`mockups-index.md`** (this folder): file list, product, intended use.
- This playbook (`README.md`).

File naming: `<product-number>-<product-slug>-<hero|flatlay>.jpg`
(e.g. `01-cozy-animals-hero.jpg`).

## Rules

1. **The cover must stay the cover.** Title, subtitle and footer text must
   stay fully readable and unchanged. Never re-type cover text in a prompt
   (the generator will garble it) — always edit from the real `cover.jpg`.
2. **Reject and regenerate anything with:** garbled or misspelled text on the
   cover, broken animal anatomy, warped / bent / cropped covers, unreadable
   titles, extra text, badges, prices or "best seller" claims added to the
   image, or a physical object that does not exist (no CDs for the audio
   product, no fake printed-copy claims).
3. **No invented sales figures, rankings, or "best seller" claims** anywhere —
   including inside image text. No prices inside images either; price lives
   only in the Gumroad listing.
4. **Consistent AuraScape brand feel:** calm, cozy, clean. Soft natural or
   warm lamp light, tidy surfaces, muted warm colours. No clutter, no harsh
   flash, no loud backgrounds.
5. **Realistic settings (preferred):**
   - Coloring books: book on a desk/table with pencils or crayons; kids'
     books may add a small toy; adults' book may add tea and a lamp.
   - English activity pack: bright children's desk with crayons.
   - Rain audio: phone on a nightstand, dim bedtime/bedroom scene, warm lamp.
6. **Verify every mockup visually** (read the generated image back) before
   accepting it. Record the verdict per file in `mockups-index.md`, including
   any rejection and why.
7. **Never publish anything.** Mockups are listing assets only. Nothing here
   is uploaded to Gumroad, KDP, or any social media, and no account is
   touched. Publishing stays blocked until the owner sets up Gumroad payouts.
8. **No medical claims** in or around the calm/sleep images ("calm" and
   "relaxing" are fine; never "cures anxiety / insomnia / guarantees sleep").

## Verification log — Dec 5, 2026 (first batch)

All 7 mockups were read back and checked. **0 rejected.**

- `01-cozy-animals-hero.jpg` — PASS. Title, subtitle and footer fully
  readable; capybara / red panda / axolotl / koala intact; desk, pencils,
  plant. Minor: tiny crayon brand lettering on the props is slightly
  garbled — illegible at listing size, not on the cover; accepted.
- `01-cozy-animals-flatlay.jpg` — PASS. Cover fully readable; pencils around
  the edges; a sloth line-art page peeks out at the corner (real product
  page style). Clean.
- `02-english-activity-hero.jpg` — PASS. Title and animals intact; bright
  desk with crayons. Minor: the render dropped the cover's second footer
  line ("2 word searches with answer key") — the hero title and art are
  unaffected, and the full `cover.jpg` remains the Gumroad cover; accepted
  as a gallery image. (Regenerate if the owner wants the footer complete.)
- `03-rain-sleep-hero.jpg` — PASS. Cover art shown only on a phone screen on
  a nightstand, lamp glowing, bed blurred behind. Title fully readable. No
  physical product fabricated.
- `04-dino-trucks-hero.jpg` — PASS. Title and "Ages 4-8" readable; dinos and
  trucks intact; toy dinosaur and crayons beside the book. Minor: tiny
  crayon brand lettering on the props is slightly garbled — illegible at
  listing size, not on the cover; accepted.
- `05-calm-coloring-hero.jpg` — PASS. Title, subtitle and footer fully
  readable; steaming tea and pencils on a wooden table, warm evening lamp
  light. Clean.
- `05-calm-coloring-flatlay.jpg` — PASS. Cover fully readable; tea, pencils,
  dried grass and cloth on a wooden table. Clean.

## Open items / owner decisions

- **02 hero footer:** the second footer line is missing in the mockup (see
  above). Owner / parent agent to decide: accept as-is, or regenerate.
- **Bundle mockups not yet made:** the $19 Sleep Sounds Collection bundle
  (bundle-pack.md, Product 03) and the $19 Sleep Bundle (sleep-bundle-pack.md,
  Product 05) have no mockups yet — they reuse the Product 03 / 05 art, so a
  bundle mockup can be made on request once the owner confirms which bundle
  composition to sell (e.g. whether brown noise stays in the 4-sound bundle).
- **Printed-book presentation:** mockups show the printable PDFs as printed
  books. The listing copy must keep saying "printable PDF, instant download"
  so buyers are not misled.
