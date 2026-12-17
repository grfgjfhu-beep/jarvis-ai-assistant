# Seven Business Agents

These files hold the working knowledge of seven business agents for the
AuraScape digital-products store. Jarvis uses them as instructions and
reference material.

## The seven agents

1. **Trend & niche research** — `trend-niche-research-2026-11-30.md`
   Finds product ideas and niches worth making.
2. **Product building** — `products/`
   Listing packs for each product: contents, cover brief, delivery notes.
3. **Mockups & visuals** — `agent-3-mockups/`
   Product image plan and index (images themselves are not in this repo).
4. **Listings** — `agent-4-listings/`
   Publish-ready Gumroad listing drafts and a summary.
5. **Operations & pricing** — `agent-5-operations/`
   Pricing rules and fee/net calculations.
6. **Customer service** — `agent-6-customer-service/`
   Reply templates and store FAQ drafts.
7. **Marketing** — `agent-7-marketing/`
   Marketing plan, Pinterest pin drafts, social post drafts.

## How Jarvis uses them

With an AI API key connected (see `.env.example` in the repo root), Jarvis
can read the relevant agent file, follow its rules, and draft the work:
new listing text, prices, customer replies, pin/post captions, research
summaries. Without an API key these are reference files only — Jarvis
cannot reason over them by itself.

## Honest limits

- Jarvis cannot set up store payout/bank details — the owner does that
  himself in the store dashboard.
- Jarvis cannot message customers directly; it drafts replies for the
  owner to review and send.
- Jarvis cannot guarantee sales, views, or income.
- Nothing should be published until the owner approves it and payout
  setup is complete.
