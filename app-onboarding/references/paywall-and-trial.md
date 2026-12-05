# Paywall handoff, plans and trials

The paywall is where the onboarding pays off. The big drop in the funnel is between the paywall and the
purchase, not inside the onboarding (`benchmarks.md` section 1). Everything here is a default to start from
and then test. None of it is a law.

## 1. Placement
- **One paywall, at the end of the onboarding,** right after the last onboarding screen. That's what 14 of 20
  top apps do.
- **No second paywall** inside the flow. Only 4–12% of top apps per category show one.
- **Entertainment:** the end of the flow is the moment of desire (the next episode or chapter).
- **The second-to-last screen loses under 1%.** Users who get there stay for the paywall, so don't add screens
  between the payoff and the paywall.

## 2. Use their answers
Only 9% of top paywalls show the user's name, goal or target date, all in Health & Fitness, Education and
Lifestyle. Onboarding personalization lifted ARPU by 13–35% (Adapty, *State of Paywalls*).

| Answer | Where it goes on the paywall |
|---|---|
| `goal` | Headline: "Your plan to [goal]" or "[Name], your [goal] plan is ready" |
| `target_date` | Headline or plan card: "…by [date]" |
| `pains[]` | The order of 3–4 benefits (the first pain first) |
| `days`, `minutes`, `level` | The plan card: "3 sessions a week · 25 min · Beginner" |
| `tastes[]`, a creation | The paywall art: their picks, their result |
| `role` | The example in the benefit lines |
| `source` (ad network, campaign) | The offer, and the headline matching the ad |

**Rules:**
- Save every answer as a user attribute the paywall tool can read (`implementation.md`).
- If the user skipped a question, fall back to the generic line. Never show an empty variable.
- **Carry the ad's promise to the paywall:** repeat the ad's offer on screen 1 and on the paywall. Meta users
  finish 10.7 points more often and convert 1.19 points more.
- **Offers by traffic source:** set them only where the data supports it, and test them. Example: a
  campaign-specific plan or discount.

## 3. Defaults by genre
"Mostly" = the share of apps whose users buy mostly that plan length after the onboarding.

| Category | Plan to lead with | Price display | Discount | Trial timeline |
|---|---|---|---|---|
| Health & Fitness | **Annual** (35% mostly annual, 29% mostly weekly) | Per year, with a per-week or per-month equivalent | Common (64%) | Optional (32%) |
| Education | Weekly or annual (54% / 15%); test both | Per week common (46%) | Common (60%) | **Yes** (50%, highest) |
| Lifestyle | Weekly or annual (42% / 25%) | **Per week or day** (65%, highest) | Common (59%) | Rare (14%) |
| Entertainment | Weekly (price per week 48%) | Per week | Sometimes (34%) | Rare (14%) |
| Photo & Video | Weekly (75%) | Per week (54%) | **Very common (74%)** | Rare (16%) |
| Productivity | Weekly (75%); test monthly | Per week (50%) | Common (48%) | Sometimes (18%) |
| Utilities | Weekly (86%) | Per week (50%) | Common (46%) | Rare (10%) |

**Which trial to offer:**

| Trial | Trial-to-paid | Cancelled within 24 h |
|---|---|---|
| Weekly | 20.4% | **58.8%** |
| Monthly | **26.8%** | 49.6% |
| Annual | 22.0% | 45.3% |

- Weekly is the default for 62% of apps, but most weekly trials are cancelled on day one. **Test a monthly or
  annual trial against the weekly one.**
- Measure trial quality as well as volume:
  - track trial-to-paid and day-one cancellations, not only trial starts;
  - longer, question-led flows start fewer trials, but 30% of them convert, against 19.7% for flows of 1–5
    screens.

**Regions:**
- **US:** completes least (70%) but converts best: 29.1% trial-to-paid, against 17–19% elsewhere. It has the
  largest annual share.
- **Europe:** 62.2% of trials are cancelled within 24 hours. Test plans without a trial, or annual plans.
- **APAC:** 84% weekly.
- Localize prices and the plan order by storefront.

## 4. Paywall checklist
- [ ] Placed once, at the end of the onboarding.
- [ ] The headline uses their goal or the ad's promise; the plan card shows their plan; benefits follow their
      pains.
- [ ] The plan order and highlight follow the genre default (or the current test).
- [ ] A trial timeline (today → reminder → charge date) where the genre expects it, and always for
      card-required trials.
- [ ] A testimonial or rating, only if real.
- [ ] Price, billing period and renewal terms in plain text. The per-week or per-day price is a secondary line
      next to the real billed price, never in place of it.
- [ ] Restore Purchases, Terms and Privacy links.
- [ ] A close or "Not now" control as store rules require. Never hidden behind a long delay.
- [ ] Analytics events: `paywall_viewed`, `plan_selected`, `trial_started`, `purchase_completed`,
      `purchase_failed`, `paywall_closed`, each with the variant and source.

## 5. After the purchase
- **A welcome screen** (52% of top apps): "You're in." One line on the first thing to do. Then a populated home.
- **For trials:** send a reminder 2 to 3 days before conversion (email and push), even though the store shows
  its own notice.
- **First month:** watch cancellations, refunds and store reviews weekly.

## 6. Lessons from the Ellie rebuild (one case, not a law)
- **Price signals the product:**
  - $1 a month reads as cheap; $10 a month says "a serious tool you commit to";
  - productivity competitors charge about $15–30 a month, and Ellie sits at $10;
  - set the price from positioning and competitors first, then confirm it with conversion data.
- **Free tier:**
  - Ellie removed it: under 5% of users used it, and successful users were already paying;
  - existing free users were grandfathered in;
  - the trade-off is fewer sign-ups but a more committed audience, and it can be reversed.
- **Card-required trial:**
  - adds friction that builds commitment and filters out fraud (AI apps especially);
  - it was Ellie's biggest single short-term revenue jump, and Amy (a calorie tracker) saw the same;
  - it needs trial-ending reminders and refund monitoring.
- **Keep it accessible:**
  - an education discount (students, teachers, military), for example 50% off;
  - a nonprofit discount;
  - on the paywall and in the welcome email: "Can't afford it? Reach out and we'll figure something out."
