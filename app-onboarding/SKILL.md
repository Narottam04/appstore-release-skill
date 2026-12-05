---
name: app-onboarding
description: Decide what a mobile or web app's onboarding should show, screen by screen, for high trial and paid conversion. It covers a premium "wow + promise" first screen, a purpose screen that explains what the app does and why it works, then a genre-specific sequence backed by Adapty's State of Onboarding 2026 benchmarks (length, questions, plan screen, permissions, sign-up) and a personalized paywall handoff. Design stays the user's. Use when the user asks to create, plan, fix, review, audit or improve onboarding, a first-run experience, a quiz or plan flow, day-1 retention, activation, an onboarding-to-paywall flow, or an empty first screen.
---

# App onboarding

This skill decides **what to show, in what order, and why**, backed by data, for the app's genre. **Design is
the user's.** The skill produces a content spec per screen and leaves layout, typography, color and art to
them. The one design requirement: screen 1 must be a "wow, this is a premium app" moment.

Onboarding has four jobs, in this order:

1. **Wow + promise.** Make the app feel premium and confirm what the user came for.
2. **Purpose.** Show what the app does and why it works, so the user believes before any effort.
3. **First win or personal plan.** Get the user to do the core action, or to answer the questions that build
   their plan. Which one depends on the genre.
4. **A personal handoff.** A paywall that uses their answers, then an app that already holds their data,
   never a blank screen.

Everything else (permissions, account, extra screens) serves those four or gets cut.

**Why it matters:**
- Users who finish the onboarding start trials at **14×** the rate of those who leave.
- Almost nobody sees a paywall without finishing: 94.7% of finishers do, against 1.2% of users who leave.
- **Screen 1 alone loses 10.2%** of sessions, five times any later screen.
- Users who succeed on day one are the ones still there at week one.

Numbers are in `references/benchmarks.md`. The reasoning and the Ellie case are in `references/philosophy.md`.

## The shape of every onboarding

| Part | What it shows | Where to read |
|---|---|---|
| **Screen 1: Wow + promise** | The one premium moment (a scene, a short animation, the product's own world). The headline confirms the ad or store promise in the user's words. Two buttons: start, and "I already have an account" | `references/first-screen-variations.md` |
| **Screen 2: Purpose** | One screen: what the app does and why it works, in the form the genre calls for (method, before/after, 3-step demo, content taste). An optional "Learn more" sheet | `references/purpose-screen.md` |
| **Body** | The genre's sequence: questions → plan, or straight to the first action. Permissions and account where the genre expects them | `references/genre-playbook.md` |
| **Close** | One paywall, at the end, using their answers. A welcome screen after purchase. Home, already populated | `references/paywall-and-trial.md` |

In Utilities and other short tool apps, screens 1 and 2 may merge into one.

## Workflow

Work through the phases in order. After each phase, show the user what you decided and wait for a yes. Save
decisions to `onboarding-spec.md` in the project root, using `templates/onboarding-spec.md`, so the work can
resume across sessions.

### Phase 0: Recall
If `onboarding-spec.md` exists, read it, summarize where things stand, and continue from the first unfinished
phase.

### Phase 1: Discover (read the code, ask only for what's missing)
Read the README, CLAUDE.md, store listing and screenshots, landing page, ad creatives if any, existing
onboarding, auth and paywall code, and analytics events. Then write down:

- **What it is:**
  - what the app does, in one sentence;
  - who it's for (check analytics or ask);
  - platform and framework.
- **Category:** the primary App Store category and the genre row in `genre-playbook.md`. Mark it as an
  estimate when the genre has no data.
- **Does the product adapt to the user?** If it builds a plan, path, feed or budget from answers, the flow
  runs longer with questions. If not, it stays short.
- **The promise:** what the store screenshots, the top ads and the search keywords promise. Screen 1 must
  confirm it.
- **Traffic and regions:**
  - share of ad traffic vs organic, and the main ad networks;
  - top countries.

  These change completion and the paywall offer (`benchmarks.md` sections 2 and 9).
- **Business:**
  - model and price;
  - current plans and trial (weekly, monthly, annual; card-required or not);
  - the goal: revenue, user growth or user research. The goal changes how much the flow asks.
- **Activation:**
  - **the activation event:** the single action that means "this user got it". It must be doable inside
    onboarding or right after the plan screen;
  - **the success day:** what a successful first day looks like.
- **Baseline:** if analytics exist, find completion, drop-off per screen, trial starts per open, paid per open
  and day-one cancellations. Compare them with the category in `benchmarks.md`.

### Phase 2: The opening pair
- **Screen 1:**
  - Write the headline in the user's own words. It must confirm the promise found in Phase 1.
  - Propose **3 wow concepts** for the user to choose from or design: scene, motion, focal object. Rules and
    concepts by genre are in `first-screen-variations.md`.
  - If store screenshots exist (see the `app-store-screenshots` skill), the wow concept should continue their
    world, so the ad, the store page and screen 1 tell one story.
- **Screen 2:**
  - Pick the purpose form from the table in `purpose-screen.md`.
  - Write the transformation: "Before: ___. After: ___."
  - Pick one honest principle, proof or demo. Never invent science.

### Phase 3: Blueprint (the body, from the genre)
- Start from the category's sequence in `genre-playbook.md`.
- Adjust it to the activation event:
  - add the screens it needs;
  - cut every screen whose data is never used later.
- **Length:** let the product set it. Use the category median as a reference, not a target. If the flow is
  longer than the median, every extra screen must add data the plan, home or paywall shows.
- **Long flows (9 or more screens):** split them into named sections ("Your goal · Your week · Your plan")
  with visible progress. This is where long flows lose users.
- Write one "why" line per screen, with the number that justifies it.

### Phase 4: Screen content (the spec the user designs from)
For every screen, write:
- purpose;
- headline and sub, in the user's voice;
- options or inputs;
- Ideas chips, if there are inputs;
- primary button label;
- back and skip behavior;
- **the data it stores** and **where that data is used later**.

Build the **answer map** (answer → saved variable → where it's used): plan screen, home, paywall headline, plan
card, offer, first notification.

Use real copy. Never lorem ipsum. Screen types and copy formulas are in `references/screen-library.md`.

### Phase 5: Paywall handoff
Set the paywall from `references/paywall-and-trial.md`:
- placed at the end;
- headline and plan card use their answers (goal, name, target date);
- the plan and trial default for the genre;
- price display and discount by genre norm;
- the offer by traffic source if ads matter;
- a welcome screen after purchase.

### Phase 6: Design handoff
Give the user the spec (Phases 2–5) and the 3 screen-1 concepts. They own the design. If they ask for design
help, `references/visual-style.md` and the images in `assets/examples/` show the Ellie bar. Use them as
reference, not as a template.

### Phase 7: Build (only when asked)
Use `references/implementation.md`:
- config-driven steps;
- state persisted after every step;
- answers saved as user attributes the paywall can read;
- onboarding data written into the real app stores, so home is populated;
- analytics on every step;
- remote flags for tests.

### Phase 8: Measure, audit and test
- **Metrics:** judge the flow by **revenue per open** and **paid conversion per open**. Also track trial starts
  per open, trial-to-paid, day-one cancellations, and completion and drop-off per screen.
  - Completion alone misleads: the categories that complete least sell most.
- **Benchmarks:** compare with the category, not the overall median, and read country numbers in context.
- **Audit:** run `references/audit-checklist.md` on a built flow.
- **Testing:**
  - Plan one test at a time, the genre's suggested first test or the weakest benchmark.
  - Test fewer variations, run them long enough for paid conversions, and test the onboarding and the paywall
    together.
  - Only 1 in 6 tests finds a clear winner on paid conversion. A "no winner" usually means not enough data yet.

## Rules for the opening pair
- **Screen 1:**
  - The headline and both buttons are visible from the first frame. Any animation plays around them, settles
    in 1–2 seconds, never blocks a tap, and respects Reduce Motion.
  - The asset ships in the app bundle and loads offline, instantly.
  - The headline confirms the promise that brought the user: the ad, the store screenshots, the search intent.
    A beautiful screen that promises something else loses the 10.2%.
- **Screen 2 is one screen.** Depth goes into an optional "Learn more" sheet, not extra screens.
- Use real testimonials, real counts and real science, or none. No invented statistics, no fake principles.

## Rules for the guided first action
Use these in genres that do the core action inside onboarding: Productivity, Photo & Video, Utilities,
Lifestyle, and Education's first lesson.

- **Never show a blank "list everything" box.** Ask for **one** thing: "What's the one thing you need to get
  done today?"
- **Then quietly offer more:** after the first entry, show an optional "Anything else?" field.
- **A second prompt pulls out a different data type**, for example "Anything you've been putting off?"
- **Tappable "Ideas" chips under every input,** tailored to earlier answers.
- **Adapt to context:** time of day, weekday or weekend.
- **Show the payoff immediately**, in the real UI, holding their items.
- **If an answer is never used, delete the question.**

## Rules for questions and plans
Use these in Health & Fitness, Education, Lifestyle, and plan-building apps in any genre.

- Ask only what the plan, the feed or the paywall uses. Each answer must be visible again within 1–2 screens:
  "Because you said…".
- Every question needs a payoff: a plan-building screen, a playback screen or a plan that changes. A third of
  quiz apps miss this, so users answer and see nothing change.
- On the plan screen, **show how the plan was derived** from their answers, and give honest timelines. Correct
  wrong expectations ("results take a few weeks") instead of overpromising.
- "Building your plan" runs 2–3 seconds and shows real steps. Never fake a long wait.

## Hard rules
- **Each screen:**
  - one primary action;
  - honest, visible progress;
  - back always works.
- **Skip:** offer it only on steps you'd accept the user never doing. Motivation is highest during onboarding;
  don't remove useful friction for its own sake.
- **Permissions:** ask right before they're needed, after a priming screen, and handle denial gracefully.
- **Account:**
  - where the genre expects it, after the user has created something ("Save your plan");
  - offer Sign in with Apple on iOS if you offer other social logins.
- **Paywall:**
  - **one paywall, at the end of the onboarding;**
  - it shows price, period, trial terms, Restore, Terms and Privacy, and a visible close button where store
    rules require it.
- **After purchase:** a short welcome screen, then a populated home. Never a blank screen.
- **Rating:** ask only after a real moment of value, with the native prompt. Never on screens 1–3.
- **Resume and returning users:**
  - resume where the user left off if the app is killed;
  - show onboarding once per install, and let it be replayed from Settings;
  - returning users who sign in skip onboarding and land in their data.
- **Data honesty:** quote benchmarks with their source and caveats. Say "top apps do X" for pattern data and
  "flows like this convert/earn X" only for outcome data.

## Outputs
- `onboarding-spec.md`:
  - discovery;
  - opening pair;
  - blueprint with a "why" per screen;
  - screen content;
  - answer map;
  - paywall setup;
  - metrics and the first test.
- 3 screen-1 concepts for the user to design.
- Screen code in the project's framework, only when asked.
- An analytics event list and a funnel definition.
- An audit report with benchmark comparisons, when reviewing an existing flow.

## References
- `references/benchmarks.md`: every number (funnel, completion, drop-off, length, revenue, elements by
  category, plans and trials, traffic, testing), with source and caveats.
- `references/genre-playbook.md`: what to show after the opening pair, per category, with paywall defaults
  and first tests.
- `references/first-screen-variations.md`: screen 1, wow + promise. Rules, concepts by genre, the Ellie
  example.
- `references/purpose-screen.md`: screen 2. Purpose forms by genre, principles for plan apps, the method sheet.
- `references/screen-library.md`: every screen type, with when to use it, copy formulas and the data it stores.
- `references/paywall-and-trial.md`: placement, personalization, plan and trial defaults by genre, regions,
  the Ellie pricing lessons.
- `references/philosophy.md`: why onboarding beats features; the Ellie case; principles from Antonio
  Ferrara's guide.
- `references/implementation.md`: state, persistence, user attributes, analytics, tests.
- `references/audit-checklist.md`: a scored review.
- `references/visual-style.md`: optional, only when the user asks for design help.
- `assets/examples/`: Ellie's 2026 onboarding, the quality bar for screen 1 and the purpose screen.
