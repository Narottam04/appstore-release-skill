# Genre playbook: what to show after the opening pair

Every app starts with the same **opening pair**:
- **Screen 1, wow + promise:** see `first-screen-variations.md`.
- **Screen 2, purpose:** see `purpose-screen.md`.

This file decides **everything after it**: how long the flow is, whether questions or a task come next, what the
plan or payoff screen shows, which extra screens to use, and what the paywall defaults to. Design is the
user's. This file only says *what* to show and *why*.

All figures come from `benchmarks.md`. Read the caveats there:
- App Store only, apps built on Adapty.
- Medians, correlation rather than cause.
- The element percentages describe what top apps do, not what converts.

## How to use it

1. **Find the category.** Use the app's primary App Store category. If it has none yet, use the mapping table
   below. For a genre with no data, take the nearest category and write "estimate" next to every number you
   quote.
2. **Ask the length question.** Does the product build something personal from the user's answers (a plan, a
   path, a feed, a budget)?
   - **Yes:** run a longer, question-led flow, then a plan screen.
   - **No:** keep it short and go to the task.

   The report's rule: let the product set the length.
3. **Copy the category's sequence into the blueprint.** Cut any screen whose data is never used later, and add
   any screen the activation event needs.
4. **Fill in the paywall defaults** (`paywall-and-trial.md`) and pick the first test.
5. **Write one "why" line per screen** in the spec, with the number that justifies it.

Screen counts below include the opening pair and exclude the paywall and the post-purchase welcome screen. The
report doesn't say exactly how it counts screens, so treat the medians as ±2, not as targets.

## Mapping finer genres to the report's categories

| The app is... | Category | Sells |
|---|---|---|
| workouts, running, yoga, strength, step goals | Health & Fitness | the plan |
| diet, calories, fasting, water | Health & Fitness | the plan |
| meditation, sleep, breathing, mental health, quitting a habit | Health & Fitness | the plan |
| habit tracker with a coached program | Health & Fitness | the plan |
| habit tracker that is only a checklist | Productivity | the tool |
| languages, exam prep, courses, skills, brain training | Education | the plan (a path) |
| kids' learning | Education | the plan. Also follow Kids category rules: parental gate before purchases and links |
| astrology, journaling, recipes, plants, home, fashion, beauty | Lifestyle | a personal result |
| dating, social, community | Lifestyle | the profile. *Estimate: no data* |
| finance, budgeting | Lifestyle if it builds a budget plan, otherwise Productivity. *Estimate: no data* |
| streaming, stories, AI characters, companion chat, music | Entertainment | the content |
| AI photo, avatar, video editor, filters, background removal | Photo & Video | the result |
| planner, to-do, notes, calendar, AI assistant, writing | Productivity | the tool (and the method) |
| scanner, cleaner, VPN, blocker, alarm, calculator, translator, remote | Utilities | the tool |
| games | Out of scope. Game onboarding is a playable tutorial |

---

## Health & Fitness: sell the plan

| Median screens | Completion | Revenue per open | Paid per open |
|---|---|---|---|
| 12 (longest) | 65.1% (lowest) | $0.48 | 2.38% (highest, tied with Entertainment) |

**Top apps use:**

| Element | Share |
|---|---|
| Quiz | 86% |
| "Building your plan" | 70% |
| Sign-up | 84% |
| Notification pre-prompt | 68% |
| Discount offer | 64% |
| Testimonials | 62% |
| Trial timeline | 32% |
| Price per week | 30% |
| Before/after | 20% |

The only category leaning annual: 35% of apps sell mostly annual plans, 29% mostly weekly.

**Purpose screen form:** the method, plus real testimonials. The method is the principle the program runs on
(progressive overload, habit stacking, CBT-I for sleep), with a "Learn more" sheet.

**Recommended sequence (about 12):**
1. Wow + promise.
2. Purpose (method + testimonials).
3. **Goal** (single choice): lose weight, get stronger, run 5K… *Stored → plan focus, paywall headline.*
4. **Current level** (beginner to advanced, or a quick self-test). *Stored → starting load.*
5. **Constraints:** days per week, minutes per session, equipment or place. *Stored → plan schedule.*
6. **Body or baseline** only if the plan actually uses it (height and weight for calorie targets). Otherwise
   cut it.
7. **What stopped you before?** (multi-select obstacles). *Stored → which features the plan and paywall lead
   with.*
8. **Target date or milestone** (optional): "When do you want to get there?" *Stored → paywall headline and
   plan card.*
9. **Playback / proof:** "Because you train 3× a week at home, we'll…" plus one honest projection with the
   reason behind it (Antonio: show how the estimate was derived; don't overpromise).
10. **Building your plan:** 2–3 seconds, with the checks it is really doing.
11. **Your plan is ready:** the real plan UI with their week, their first session and their milestone.
12. **Notification priming:** "Remind me before Tuesday's session".
13. **Account:** "Save your plan".

Then the **paywall**: goal and target date in the headline, their plan on the plan card, annual first. Then
the **welcome screen** after purchase, then **home**, with today's session ready.

**First test:**
- A longer quiz-led flow against a shorter one, compared on revenue per open.
- Or annual against monthly as the highlighted trial plan.

**Watch:** completion is low in this category by nature. Judge the flow on paid conversion per open, not
completion.

---

## Education: sell the plan (a learning path)

| Median screens | Revenue per open |
|---|---|
| 9 | $0.50 |

**Top apps use:**

| Element | Share |
|---|---|
| Quiz | 78% |
| Sign-up | 74% |
| "Building your plan" | 68% |
| Discount offer | 60% |
| Notification pre-prompt | 60% |
| Testimonials | 54% |
| **Trial timeline** | **50%** (highest of any category) |
| Price per week | 46% |

Plan mix: 54% of apps sell mostly weekly, 15% mostly annual.

**Purpose screen form:** the method plus the outcome. For example, spaced repetition and "speak in 3 months",
with a "Learn more" sheet.

**Recommended sequence (about 9):**
1. Wow + promise.
2. Purpose.
3. **Why are you learning?** (travel, work, exam, family). *Stored → content theme and paywall headline.*
4. **Current level:** self-rated, or a 3-question placement check. The placement check doubles as the first
   win.
5. **Daily goal:** 5 / 10 / 15 / 20 minutes. *Stored → plan pace and reminder.*
6. **Building your path:** show how the level and the minutes set the pace.
7. **Your path is ready:** first lesson unlocked, milestone date.
8. *(Optional)* **First mini lesson:** 30–60 seconds. Activation happens inside onboarding.
9. **Notification priming:** "Daily reminder at your time".
10. **Account:** "Save your progress".

Then the **paywall** with a trial timeline (today → reminder → charge date) and the goal in the headline. Then
the welcome screen, then home on lesson 1 or 2.

**First test:** a trial timeline on the paywall against none, or a placement check against a self-rated level.

---

## Lifestyle: sell a personal result

| Median screens | Revenue per open |
|---|---|
| 8 | $0.47 |

**Top apps use:**

| Element | Share |
|---|---|
| Quiz | 67% |
| **Price per week or day** | **65%** (highest) |
| Discount offer | 59% |
| Sign-up | 49% |
| Testimonials | 43% |
| "Building your plan" | 41% |
| Notification pre-prompt | 39% |
| Before/after | 24% |

Plan mix: 42% mostly weekly, 25% mostly annual.

**Purpose screen form:** the method if there is a real one (expressive writing for journaling). Otherwise a
clear before → after of the user's life with the app.

**Recommended sequence (about 8):**
1. Wow + promise.
2. Purpose.
3. 2 to 4 questions that the result **really uses**: birth date for astrology, diet and household size for
   recipes, intention for journaling.
4. **Playback:** "Here's what that means for you."
5. **Personal result:** your chart, your meal week, your first prompt. Ideally the user completes the first
   action here (writes the first entry, saves the first recipe).
6. **Notification priming** if the habit needs it.
7. **Account:** only if the result must sync. This category is split (49%).

Then the **paywall** with the price shown per day or week, and the goal or result in the headline.

**First test:** price shown per day against per year, or the length of the result screen.

---

## Entertainment: sell the content

| Median screens | Revenue per open |
|---|---|
| 8 | **$0.98** (highest) |

Paid per open: 2.38% (highest, tied with Health & Fitness).

**Top apps use:**

| Element | Share |
|---|---|
| Price per week | 48% |
| Discount offer | 34% |
| Quiz | 30% |
| Notification pre-prompt | 24% |
| "Building your plan" | 20% |
| **Sign-up** | **16%** (lowest) |
| Before/after | 14% |
| Testimonials | 12% |

**Purpose screen form:** a taste of the content. A trailer moment, a story's first lines, a character's first
message. Real social proof can sit underneath.

**Recommended sequence (about 8):**
1. Wow + promise (the content itself is the wow).
2. Purpose: a content taste.
3. **Taste picker:** pick 3 or more genres, characters or moods. *Stored → feed, first recommendation, paywall
   art.*
4. One or two more preferences only if the feed uses them (language, content length, intensity).
5. **Building your feed or library**, with the picks visible.
6. **First content:** the user starts consuming (the first episode minute, the first chat reply, the first
   chapter). This is the first win.
7. **Notification priming:** "New episodes of [their pick]".

Then the **paywall at the moment of desire** (the next episode, the next chapter), showing what they picked.
Skip the account step; let them sign up later.

**First test:** taste picker → content against straight to content, or the paywall's position (end of the
onboarding against after the first content).

---

## Photo & Video: sell the result

| Median screens | Revenue per open |
|---|---|
| 5 | $0.32 |

**Top apps use:**

| Element | Share |
|---|---|
| **Discount offer** | **74%** (highest) |
| **Before/after** | **54%** (highest) |
| Price per week | 54% |
| Sign-up | 40% |
| Quiz | 30% |
| "Building your plan" | 22% |
| Notification pre-prompt | 16% |
| Testimonials | 12% |

Plan mix: 75% mostly weekly.

**Purpose screen form:** proof of the result. Before → after, ideally animated or interactive (a drag slider).

**Recommended sequence (about 5):**
1. Wow + promise (the ad's exact effect, shown).
2. Purpose: before/after.
3. **"What do you want to create?"** (one question). *Stored → which templates or styles appear first, and the
   paywall headline.*
4. **Photo access priming**, then the OS prompt. If denied, continue with a sample photo.
5. **First creation:** the user's own photo becomes the result, or a sample if there's no access. This is the
   first win.

Then the **paywall** with the result visible (their creation, or the before/after), a discount, and the price
per week.

**First test:** first creation before the paywall against the paywall right after the before/after, or weekly
against annual.

---

## Productivity: sell the tool (and the method)

| Median screens | Revenue per open |
|---|---|
| 4 | $0.56 (second highest) |

**Top apps use:**

| Element | Share |
|---|---|
| Sign-up | 54% (sync matters) |
| Price per week | 50% |
| Discount offer | 48% |
| Notification pre-prompt | 34% |
| Testimonials | 28% |
| Quiz | 26% |
| Trial timeline | 18% |
| "Building your plan" | 14% |

Plan mix: 75% mostly weekly, 5% mostly annual.

**Purpose screen form:** the method (Ellie's "Backed by psychology" with the Zeigarnik sheet) or a 3-step "how
it works".

**Recommended sequence (about 4–8):**
1. Wow + promise.
2. Purpose.
3. *(Optional)* **Identity or role** (one tap). It only earns its place if it tailors the Ideas chips.
4. **Guided first action:** "What's the one thing you need to do today?" Then "Anything else?" Then a second
   prompt for another data type. Follow the rules in SKILL.md.
5. **Payoff:** "Your day is ready" in the real UI.
6. **Account:** "Save your plan".

Then the **paywall** with benefits ordered by their pain, then home, already populated.

Ellie runs about 8 screens, longer than the median, because every screen fills the app. Go longer only when
each screen adds data that home will show.

**First test:** with and without the guided first action, or a weekly against a monthly trial.

---

## Utilities: sell the tool, fast

| Median screens | Completion | Revenue per open | Paid per open |
|---|---|---|---|
| 4 | **89.8%** (highest) | **$0.24** (lowest) | 0.87% |

**Top apps use:**

| Element | Share |
|---|---|
| Price per week | 50% |
| Discount offer | 46% |
| Notification pre-prompt | 30% |
| Sign-up | 20% |
| Testimonials | 10% |
| Trial timeline | 10% |
| Quiz | 6% |
| "Building your plan" | 6% |
| Before/after | 2% |

Plan mix: 86% mostly weekly, 3% mostly annual.

**Purpose screen form:** a 3-step "how it works" or a 5-second live demo. Screen 1 and screen 2 may merge into
one.

**Recommended sequence (about 3–4):**
1. Wow + promise, with the purpose merged in or on the next screen.
2. A value carousel of 2–3 cards is fine here, as long as each card is an outcome, not a menu.
3. **Priming for the one permission the core function needs** (camera, VPN profile, Screen Time), then the OS
   prompt.
4. **First result:** the first scan, clean or block happens now.

Then the **paywall**, usually weekly, with a discount common. No quiz and no account.

**First test:** 3 screens against 5 (with one setup question), compared on revenue per open, or a weekly trial
against an annual plan with no trial.

---

## Rules that hold across genres

- **The opening pair is always there.** In Utilities, screens 1 and 2 may merge.
- **One paywall, at the end of the onboarding**, in every genre (14 of 20 top apps). A second paywall is rare
  (4–12%). Entertainment may place it at the moment of desire, which is still the end of the flow.
- **Every question earns its place:**
  - it changes the plan, the feed, the first action or the paywall;
  - its effect is visible within 1–2 screens (a third of quiz apps fail this).

  If not, cut it.
- **Account placement follows the genre.** It comes after value where the category expects it (Health &
  Fitness 84%, Education 74%). Leave it out of the flow where the category doesn't (Entertainment 16%,
  Utilities 20%).
- **Rating warm-up** (37% of top apps): only right after a real moment of value (plan ready, first result).
  Never on screens 1–3. Use the native prompt (SKStoreReviewController or the Play In-App Review API), never a
  custom star gate.
- **Welcome after purchase** (52% of top apps): a short "You're in" screen saying what to do first, then home.
