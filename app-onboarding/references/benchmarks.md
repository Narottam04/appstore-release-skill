# Onboarding benchmarks

The numbers behind every "what to show" decision in this skill. Quote them with their source line when you
explain a recommendation, and never invent a figure that isn't here.

**Source:** Adapty, *State of Onboarding 2026* (adapty.io/state-of-onboarding/report), read 2026-12-05. Archived
copy: `assets/archive/adapty-state-of-onboarding-2026.pdf`.

**Caveats. Repeat them when they matter:**
- The data covers onboarding flows built with Adapty on the **App Store only**, from November 2025 to
  October 2026. Revenue is in USD, before store fees, and includes renewals.
- Benchmarks are **medians, computed app by app**, so the largest apps don't skew them. There are 7
  categories and 5 regions (US, Europe, LATAM, MEA, APAC).
- **Correlation, not cause.** Users who finish had more intent to begin with. Long flows earn more partly
  because plan-selling categories run long.
- The screen-pattern numbers (sections 6 and 7) come from ScreensDesign's library of the **top 50 US apps per
  category**. They describe **what top apps do, not what converts**.
- Genres outside the 7 categories (finance, social, dating, games, food, travel) have no data here. Use the
  nearest category and label the result as an estimate.

## 1. The funnel (median app)

| Step | Share of onboarding opens |
|---|---|
| Opened onboarding | 100% |
| Completed it (eventually, including users who come back later) | 91.3% |
| Saw a paywall within 1 day | 81.5% |
| Started a trial within 30 days (apps that offer trials) | 4.45% |
| Became paid within 30 days | 1.75% |

- The big drop is between the paywall and the purchase, not inside the onboarding.
- 94.7% of users who finish see a paywall within a day, against 1.2% of users who leave early.
- Users who finish start trials at 14 times the rate of users who leave (5.47% vs 0.24%). For paid
  subscriptions the gap is 2.00% vs 0.09%.
- A typical onboarding takes **14 seconds**. That's the time you get to show the user they picked the right
  app.

## 2. Completion

**Per open, median: 79.4%.** This differs from the 91.3% in section 1, which counts users who come back later.

| By region | Completion | Paid per open |
|---|---|---|
| LATAM | 85.3% | 1.30% |
| MEA | 82.7% | 0.79% |
| APAC | 82.6% | 1.02% |
| Europe | 80.8% | 1.04% |
| US | **70.0%** (lowest) | **2.06%** (highest) |

- **Countries:** completion ranges from 59.8% (Switzerland) to 90.9% (Hungary).
  - Wealthy and English-speaking markets finish least: Switzerland, Ireland, Denmark, Finland, the US,
    Australia (72.5%), the UK (76.1%).
  - LATAM and Southeast Asia finish around 90%.
- **Completion and value run in opposite directions:** Australia earns $1.23 per open and the UK $0.87, while
  Brazil completes 86.4% and earns $0.26.
- **Categories that finish least sell most.** Health & Fitness completes 65.1% and Utilities 89.8%. Health &
  Fitness and Entertainment turn 2.38% of opens into paid subscriptions; Utilities turns 0.87%.

## 3. Revenue per onboarding open (gross, median app)

| Category | Revenue per open |
|---|---|
| Entertainment | $0.98 |
| Productivity | $0.56 |
| Education | $0.50 |
| Health & Fitness | $0.48 |
| Lifestyle | $0.47 |
| Photo & Video | $0.32 |
| Utilities | $0.24 |
| **All categories** | **$0.37** |

By region, the US earns $0.56 per open, more than twice APAC and MEA.

## 4. Where users drop off (share of sessions ending on each screen)

| Screen | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11–20 (average) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Lost | **10.2%** | 1.8% | 1.5% | 1.2% | 1.0% | 0.8% | 0.6% | 0.6% | 0.7% | 0.5% | 0.6% |

- **Screen 1 loses five times more than any later screen.** It is the ad's handoff: if it doesn't confirm what
  the ad or store page promised, users leave before the onboarding starts.
- Short flows lose users on screen 1. Long flows lose them in the middle, up to 19.3%.
- Almost nobody leaves on the second-to-last screen: under 1% in every length bucket. Users near the end stay
  for the paywall.

## 5. Length

**Median onboarding: 5 screens.** One in four runs 9 or more; one in ten runs 20 or more.

| Category | Median screens |
|---|---|
| Health & Fitness | 12 |
| Education | 9 |
| Lifestyle | 8 |
| Entertainment | 8 |
| Photo & Video | 5 |
| Productivity | 4 |
| Utilities | 4 |

| Flow length | Completion | Median time | Trial starts per open | Trial-to-paid | Day-one trial cancellations | Revenue per open |
|---|---|---|---|---|---|---|
| 1–5 screens | 89.7% | 6 s | 4.95% | 19.7% | 59.8% | $0.36 |
| 6–10 | 74.7% | 32 s | 3.71% | 25.3% | 36–41%* | $0.33–0.48* |
| 11–20 | 68.0% | 71 s | 2.13% | 30.0% | 36–41%* | $0.33–0.48* |
| 21+ | 62.8% | 172 s | 2.84% | 30.4% | 36–41%* | **$1.39** |

\* The report gives ranges, not values per bucket: day-one cancellations fall from 59.8% to 36–41% in longer
flows, and revenue per open stays at $0.33–0.48 between 1 and 20 screens.

What this means:
- **Long flows trade volume for quality.** They start fewer trials, but the trials convert better and cancel
  less on day one. One reading: users who answered questions know what they're paying for.
- **Revenue per subscriber:** $49 after a 21+ screen flow, against $28 after a short one.
- **Length alone doesn't pay.** Between 1 and 20 screens, revenue per open stays at $0.33–0.48. The gain comes
  with the long, quiz-led flows of Health & Fitness and Education.
- **Report advice:**
  - Let the product set the length.
  - Check every question in a long flow.
  - Judge length by revenue per open.
  - Test a shorter and a longer flow in your own app.

## 6. Screens top apps use (all 7 categories, top 50 US apps)

| Screen | Share of top apps |
|---|---|
| Feature carousel | 54% |
| Welcome screen after the user subscribes | 52% |
| Sign-up | 48% |
| Quiz | 46% |
| Social proof screen | 41% |
| Permission warm-up (before the notification prompt) | 39% |
| Rating warm-up (a rating request during onboarding) | 37% |
| "Building your plan" | 34% |

- **52% of top apps personalize** with a quiz, a plan-building screen or a screen that plays an answer back:
  - Health & Fitness 88%
  - Education 80%
  - Photo & Video 40%
  - Productivity 30%
  - Utilities 10%
- **A third of quiz apps (33%) show no plan screen and no playback.** Users answer, then see nothing change.
- **Only 9% of paywalls** (manual check of 70 top apps) showed the user's name, goal or target date. All of them
  were in Health & Fitness, Education and Lifestyle.
- **Paywall position** (20 top apps checked screen by screen): 14 at the end of the onboarding, 3 mid-flow, 1 in
  the first 3 screens, 2 not in the recording.
- **One paywall is the norm:** only 4–12% of top apps per category show a second one.

## 7. Elements by category (share of top 50 US apps)

| Element | Health & Fitness | Education | Lifestyle | Entertainment | Photo & Video | Productivity | Utilities |
|---|---|---|---|---|---|---|---|
| Quiz | 86% | 78% | 67% | 30% | 30% | 26% | 6% |
| "Building your plan" | 70% | 68% | 41% | 20% | 22% | 14% | 6% |
| Sign-up during onboarding | 84% | 74% | 49% | 16% | 40% | 54% | 20% |
| Testimonials | 62% | 54% | 43% | 12% | 12% | 28% | 10% |
| Notification pre-prompt | 68% | 60% | 39% | 24% | 16% | 34% | 30% |
| Before/after screen | 20% | 10% | 24% | 14% | 54% | 14% | 2% |
| Discount offer | 64% | 60% | 59% | 34% | 74% | 48% | 46% |
| Trial timeline | 32% | 50% | 14% | 14% | 16% | 18% | 10% |
| Price shown per week or day | 30% | 46% | 65% | 48% | 54% | 50% | 50% |

Each category sells a different promise before the paywall:
- **Health & Fitness and Education sell the plan:** a quiz, then "building your plan", plus testimonials.
- **Photo & Video sells the result:** before/after screens and a discount.
- **Education explains the trial most** (a trial timeline in 50% of top apps).
- **Lifestyle shows the price per week or day most** (65%).

## 8. Plans and trials after onboarding

| Plan | Trial-to-paid | Trials cancelled within 24 h |
|---|---|---|
| Weekly | 20.4% | **58.8%** |
| Monthly | **26.8%** | 49.6% |
| Annual | 22.0% | 45.3% |

- **By region:**
  - US trials convert best: 29.1% become paid, against 17–19% in every other region.
  - Europe cancels fastest: 62.2% of trials cancelled within 24 hours.
- **Weekly is the default plan.** 62% of apps sell mostly weekly plans after onboarding; the median app's mix is
  71% weekly.
- **Region plan mix:** the US has the largest annual share (19% of the median app's sales); APAC has the
  largest weekly share (84%).

| Category | Apps selling mostly weekly | Apps selling mostly annual |
|---|---|---|
| Utilities | 86% | 3% |
| Productivity | 75% | 5% |
| Photo & Video | 75% | 10% |
| Education | 54% | 15% |
| Lifestyle | 42% | 25% |
| Health & Fitness | 29% | **35%** (the only category leaning annual) |
| Entertainment | – | – (not legible in the report) |

## 9. Traffic source

- **Ad users finish 5 points more often than organic users of the same app** (median app).
- **Meta users show the biggest gap:** +10.7 points in completion and +1.19 points in 30-day paid conversion.
- **Apple Search Ads users** finish more but convert at the same rate as organic users.
- **Completion, paid vs organic users (median):**

  | Traffic | Paid users | Organic users |
  |---|---|---|
  | All paid traffic | 86.0% | 76.2% |
  | Apple Search Ads | 83.4% | 79.2% |
  | Meta | 67.0% | 55.5% |
- Ads deliver intent. The onboarding's job is to keep it: repeat the ad's promise on the first screen and on the
  paywall.

## 10. Personalization and testing

- **Only 19.2% of apps save new user attributes during onboarding**, the closest signal that quiz answers are
  kept. By app size: small 15.0%, mid 26.1%, large 40.9%.
- **Lift:** Adapty's *State of Paywalls* found onboarding personalization lifted ARPU by 13–35%.
- **Who tests:**
  - 23.5% of apps ran at least one onboarding A/B test in the year: small apps 15.5%, large apps 68.2%.
  - The median large app tried 11 variations in a year; the median small app used 1.
  - 56.5% of apps used a single variation all year.
- **Share of tests with a clear winner (p < 0.05):**

  | Metric | Tests with a winner |
  |---|---|
  | Completion | 72.7% |
  | Trial starts per open | 28.1% |
  | Paid conversion per open | **16.2%** (1 in 6) |
- **Gaps are real money.** The best variation beats the worst by 15.5% in paid conversion for the median test.
- **Most tests are too small:** the median variation collects 43 paid conversions. "No winner" usually means
  "not enough data yet".
- **Report advice:**
  - Save onboarding answers.
  - Start testing.
  - Size tests for paid conversion (test fewer variations at once).
  - Give a "no winner" test more time.
  - Test the onboarding and the paywall together.
