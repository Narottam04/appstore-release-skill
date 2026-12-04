---
name: app-onboarding
description: Design, audit or rebuild a mobile or web app's onboarding so new users succeed on day one: belief-first welcome, personalization, a guided first action that fills the app, permissions, paywall and trial. Use when the user asks to create, fix, review or improve onboarding, a first-run experience, day-1 retention, activation, or an empty first screen.
---

# App onboarding

Onboarding's job is not to tour features. It has three jobs, in this order:

1. **Belief.** Get the user in the right mindset: why this app works and why it's for them.
2. **First win.** Get them to do the core action once, inside onboarding.
3. **A full first screen.** Land them in an app that already holds their own data, never a blank screen.

Everything else (personalization, permissions, account, paywall) serves those three or gets cut.

Why this matters: users who succeed on day one are far more likely to still be there at week one. If day-1 drop-off is high, more features and more marketing won't help. That's pouring water faster into a leaking bucket. Fix onboarding first. See `references/philosophy.md` for the full reasoning and the Ellie case study.

## Workflow

Work through these phases in order. After each phase, show the user what you decided and wait for a yes before moving on. Save decisions to `onboarding-spec.md` in the project root, using the template in `templates/onboarding-spec.md`, so the work can resume across sessions.

### Phase 0: Recall
If `onboarding-spec.md` exists, read it, summarize where things stand, and continue from the first unfinished phase.

### Phase 1: Discover (read the code, ask only for what's missing)
- Read README, CLAUDE.md, store listing text, landing page copy, existing onboarding, auth and paywall code, and analytics events.
- Write down:
  - what the app does, in one sentence
  - who it's for (check analytics or ask: professionals, students, parents...)
  - platform and framework
  - business model (free, trial, subscription)
- **Define the activation event:** the single action that means "this user got it". For Ellie it's "planned their first day". It must be something the user can do inside onboarding.
- **Define the success day:** what a successful first day looks like.
- If analytics exist, find where users drop off: day-1 retention, the onboarding funnel, and how much the free tier is actually used. Let data choose the priority, not your feature wishlist.

### Phase 2: The method and the belief
- Find the *why it works* idea behind the app. Usually it's a psychology principle, a method, or a clear before-and-after. Examples: the Zeigarnik effect for a planner, habit stacking for a habit app, progressive overload for fitness. Use `references/belief-principles.md` to pick one.
- Write the transformation: "Before: ___. After: ___."
- Write the welcome headline in the user's own words. A good pattern: "A [category] for people who say '[their exact frustration]'".

### Phase 3: Blueprint
Choose the shape:
- **Consumer or mobile app:** a linear full-screen sequence (the default).
- **Desk SaaS:** drop the user into the real product with a checklist beside it, and at most one personalization screen.

Then lay out the screen sequence using the screen library in `references/screen-library.md`. Default consumer sequence:

1. **Welcome / hero:** a premium first screen. See `references/first-screen-variations.md`.
2. **Belief:** "Backed by [principle]", social proof, and an optional "Learn more" sheet.
3. **Identity:** "What best describes you?" (role), which tailors examples later.
4. **Pain:** "What's going on right now?" (multi-select feelings or problems).
5. **Guided first action:** 1 to 4 tiny screens that make the user do the core action (see the rules below).
6. **Payoff:** "Your [thing] is ready", showing their own data.
7. **Permissions:** primed, only for what's needed next.
8. **Account:** after value, so it feels like saving their work.
9. **Paywall / trial:** see `references/paywall-and-trial.md`.
10. **Home:** already populated.

Cut any screen that doesn't move the user toward the activation event. Aim for 6 to 12 screens, each answerable in about 5 seconds.

### Phase 4: Screen content
For every screen, write: headline, subtext, options or inputs, a placeholder "Ideas" list, the primary button label, skip/back behavior, what data is stored, and where that data is used later. Use real, specific copy in the user's voice. Never use lorem ipsum.

### Phase 5: Design
Match the app's design system. Follow the visual rules in `references/visual-style.md`. Look at the reference images in `assets/examples/` before designing. They show the bar to hit.

### Phase 6: Build
- Implement using the guidance in `references/implementation.md`: state machine, persistence, analytics events, A/B flags.
- Write the onboarding data into the real app stores (today list, brain dump, profile) so home is populated.
- Instrument every step with analytics.

### Phase 7: Audit and iterate
Run `references/audit-checklist.md` on the built flow. Ship it, read the funnel after about 1 to 2 weeks, and change one screen at a time. Onboarding is never finished.

## Rules for the guided first action (the most important part)

- **Never show a blank "list everything" box.** People freeze and churn. Ask for **one** thing: "What's the one thing you need to get done today?"
- **Then quietly offer more:** after the first entry, show an optional "Anything else?" field. Many users will keep typing.
- **Use a second prompt to pull out deeper data**, for example "Anything you've been putting off?" This fills a secondary area of the app (Ellie's brain dump).
- **Offer tappable "Ideas" chips under every input,** tailored to the role picked earlier, so nobody stares at an empty field.
- **Adapt to context:** after about 5 PM, offer "Plan tomorrow" or "Plan today" instead of assuming today.
- **Show the payoff immediately:** "Tomorrow is ready", with their items laid out in the real UI.
- **Make every answer feed the app.** If a question's answer is never used, delete the question.

## Hard rules
- One primary action per screen. Make progress visible and honest. Always offer back, and offer skip on optional steps.
- Show the payoff of any preference within 1 to 2 screens.
- Ask for a permission only right before it's needed, after a priming screen, and handle denial gracefully.
- Put the account step after the user has created something. Offer Sign in with Apple on iOS if you offer other social logins.
- The paywall shows price, period, trial terms, Restore, Terms and Privacy, plus a visible close button where store rules require it.
- Resume where the user left off if the app is killed. Show onboarding once per install, and let it be replayed from Settings.
- Returning users who sign in skip onboarding and land in their data.

## Outputs
- `onboarding-spec.md` (decisions, sequence, copy, events)
- Screen code in the project's framework
- An analytics event list and a funnel definition
- An audit report when you're reviewing an existing flow

## References
- `references/philosophy.md`: why onboarding matters more than features, and the Ellie case study
- `references/first-screen-variations.md`: the premium welcome screen and 8 variations
- `references/screen-library.md`: every screen type with copy formulas
- `references/belief-principles.md`: psychology principles by app category
- `references/paywall-and-trial.md`: pricing, free tier, card-required trials, reminders, discounts
- `references/visual-style.md`: the visual bar
- `references/implementation.md`: SwiftUI, React Native/Expo and Flutter structure, state and analytics
- `references/audit-checklist.md`: a scored review
- `assets/examples/`: reference images (Ellie's 2026 onboarding)
