# Agent 5 — Operations & Pricing Monitoring

**Store:** AuraScape — https://motalebalminalmin.gumroad.com
**Created:** 2026-12-05 | **Status:** Ready — waiting for the store to be publishable

## What the Operations Agent does

Agent 5 is the store's bookkeeper and price-watcher. It does **not** create products
(Agent 2), research trends (Agent 1), design mockups (Agent 3), write listings
(Agent 4), answer customers (Agent 6) or market the store (Agent 7). It:

1. **Tracks every listing's price and what the store actually keeps** after Gumroad
   and card fees — per sale, per channel (direct vs Discover).
2. **Records sales only when they really happen** — units, gross revenue, net
   revenue, date of first sale — copied from Gumroad's own sales dashboard.
3. **Watches prices against the rules in `pricing-rules.md`** and proposes a price
   change only when the evidence meets a rule — never on a guess.
4. **Keeps a change log** of every price decision, so any price can be traced back
   to who approved it, when, and why.
5. **Runs a monthly review** (checklist in `pricing-rules.md`) and reports the
   store's real numbers to the owner.

## Inputs

| Input | Source | Where it lives |
|---|---|---|
| List prices (5 products + 2 bundles) | Agent 2 listing packs in `../products/` | `sales-price-tracker.xlsx`, Tracker sheet |
| Gumroad fee rules (2026) | Agent 1 research, `../trend-niche-research-2026-11-30.md` | Fee Working sheet |
| Sales data (units, revenue, Discover vs direct) | Gumroad sales dashboard ONLY | Tracker sheet, columns I–K |
| Price-change proposals | Agent 5, from the rules in `pricing-rules.md` | `pricing-rules.md` + Change Log sheet |
| Customer messages / refunds | Agent 6 (when it exists) | Monthly review checklist |

## Outputs

| File | What it is |
|---|---|
| `sales-price-tracker.xlsx` | **Tracker** sheet (7 listings, live fee formulas), **Fee Working** sheet (worked fee math), **Change Log** sheet (price-change history) |
| `pricing-rules.md` | Written rules for when prices change, when they do not, bundle logic, and the monthly review checklist |
| `README.md` | This playbook |

## Current state (2026-12-05) — read this first

- **Sales: 0. Balance: $0. Nothing is published.**
- Publishing is **blocked**: Gumroad payout setup has no bank option for
  Bangladesh — only PayPal, which cannot receive in Bangladesh. Until the owner
  resolves payouts, no listing goes live and there is nothing to track.
- All 7 rows in the tracker therefore show **0 units sold, $0 gross, $0 net**,
  and a blank "date first sold". Those zeros are real (no sales exist), not
  placeholders.
- The two existing Gumroad drafts ($7 Animals Coloring Book, $12 8-hour music)
  are **not** in the tracker as separate rows: Product #3 ($12 Rain) is the
  reposition of the existing $12 draft, and the $7 book is Vol. 1 — the tracker
  covers the 5 new Agent 2 products + the 2 bundles only. If Vol. 1 stays on
  sale as its own listing, add it as row 8 when it is published.

## Fee rules used (2026, from Agent 1's research)

- **Direct sale:** Gumroad 10% + $0.50, **plus** card processing 2.9% + $0.30.
  Total fee = price × 12.9% + $0.80. Net per direct sale = price × 87.1% − $0.80.
- **Discover sale** (buyer found the product through Gumroad Discover):
  **30% flat.** Net per Discover sale = price × 70%. No separate card fee is
  added on top — the 30% is the whole fee. (If Gumroad's own dashboard ever
  shows a different Discover breakdown, the dashboard wins and this sheet
  must be corrected.)
- **Payouts:** $100 minimum balance; each sale is held 7 days; payouts weekly
  by default. At current prices the store needs roughly 10–19 direct sales
  before the first payout is even possible (see Fee Working sheet).

## Rules — non-negotiable

1. **Never invent sales.** Record only figures copied from Gumroad. No
   estimated units, no "best seller" claims, no rankings, no projected
   revenue presented as real. If a number is a forecast, label it FORECAST.
2. **Never change a price without the owner's approval once live.** A price
   change is proposed in writing (old price → new price → reason → evidence),
   the owner approves, and only then is it applied — and logged in the
   Change Log the same day.
3. **Never price below $5.** At $5 a direct sale nets $3.55; at $3 it nets
   $1.81. Below $5 the fees leave almost nothing (see `pricing-rules.md`).
4. **One source of truth.** The spreadsheet is the price record. If a Gumroad
   listing price and the sheet disagree, stop and reconcile — do not silently
   edit either side.
5. **Do not publish, do not touch any Gumroad/KDP account, do not post to
   social media, do not create repos.** Agent 5 monitors and proposes; the
   owner (or the publishing agent, when authorised) applies changes.
6. **Log everything.** Every sale entry, every price proposal, every monthly
   review gets a dated line in the Change Log / review notes. No undated edits.

## How to update the tracker when a sale happens

1. Open Gumroad → Sales. Find the sale: product, price paid, direct or
   Discover, date.
2. In the Tracker sheet, increase that product's **Units sold** by the number
   sold. Gross and net revenue update automatically (formulas).
3. If it is the product's first sale, fill in **Date first sold**.
4. If the sale was a Discover sale, note it in **Notes** (the Net revenue
   column assumes direct sales — see the note on the Tracker sheet) and, at
   month end, correct the month's net figure from Gumroad's payout report.
5. Never back-fill a sale from memory — only from the Gumroad record.

## Files in this folder

- `README.md` — this playbook
- `sales-price-tracker.xlsx` — Tracker / Fee Working / Change Log sheets
- `pricing-rules.md` — when prices change, bundle logic, monthly checklist
