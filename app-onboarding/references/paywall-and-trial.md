# Paywall, pricing and trial

These are lessons from the Ellie rebuild. Treat them as hypotheses to test against your own data, not universal laws.

## Price signals the product
- Price sets expectations before sign-up. Too cheap reads as low value. Research the category: productivity competitors charge about $15 to $30 a month, and Ellie sits at $10.
- Decide the price from your positioning and competitors first, then confirm it with conversion data.

## The free tier
- Check: what percentage of users actively use the free plan, and are the successful users already paid?
- If free usage is tiny (Ellie: under 5%) and success correlates with paying, consider removing the free tier for new users. Grandfather existing free users.
- Trade-off: fewer sign-ups, but a more committed audience. You can reverse it later.

## Card-required trial
- Asking for a card (or a store trial that auto-converts) adds friction, which builds commitment and filters out fraud. AI apps especially need this.
- Ellie and Amy both saw large revenue lifts. It was Ellie's biggest single short-term driver.
- **Required alongside it:**
  - Send a trial-ending reminder 2 to 3 days before conversion (email and push). Store trials already show OS-level notices, so send your own as well.
  - Show clearly on the paywall: "Free for 7 days, then $X/year. Cancel anytime in Settings."
  - Monitor cancellations, refunds and store reviews weekly for the first month.

## Keep it accessible
- Offer education pricing (students, teachers, military), for example 50% off, verified by .edu email or on the honor system.
- Offer a nonprofit discount.
- Add a line on the paywall and in the welcome email: "Can't afford it? Reach out and we'll figure something out."

## Paywall screen checklist
- [ ] Headline is tied to their pain ("Stop carrying everything in your head").
- [ ] 3 to 4 benefits, ordered by the pains they selected.
- [ ] Plan options: yearly highlighted with a "save X%" badge, monthly beside it.
- [ ] Trial timeline: today you get access, a reminder on day 5, then you're charged on day 7.
- [ ] Testimonial or rating, only if real.
- [ ] Price, billing period and renewal terms in plain text.
- [ ] Restore Purchases, Terms and Privacy links.
- [ ] A close or "Not now" control as store rules require. Never hide it for a long delay.
- [ ] Analytics events: `paywall_viewed`, `plan_selected`, `trial_started`, `purchase_failed`, `paywall_closed`.
