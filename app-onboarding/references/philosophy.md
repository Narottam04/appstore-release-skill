# Philosophy: onboarding beats features

## The leaking bucket
If many users leave after day one, you have two options:
- **Pour faster:** more features, more marketing. This doubles signups and also doubles the users you lose.
- **Fix the hole:** make the first day successful.

Always check which one the data supports before building. A useful question to ask your analytics, or an analytics agent, is "What would move the needle on revenue?" In the Ellie case the answer was **not** features and **not** marketing. It was day-1 drop-off.

## Success starts before onboarding
The user's expectations are set by everything they see before the first screen:
- **Store listing and screenshots.** Are they modern, calm, on-brand, and about benefits?
- **Landing page.** Does it match the store listing and the new brand?
- **Branding and icon.** Who do they attract? A playful mascot draws students and parents and may push away professionals. Check who your users actually are before going all-in. Ellie's users were about 80% working professionals, so the mascot stayed secondary and a calmer logo (a forget-me-not flower) became the icon.
- **Price.** Price sets perceived value. $1 a month reads as cheap. $10 a month says "a serious tool you commit to".

Onboarding continues the story these set. Fix them together.

## What good onboarding does
- **It doesn't list features.** A screen-after-screen feature tour ("connect your calendar, email forwarding, templates...") is the classic beginner mistake.
- **It builds belief and motivation.** The user should come out fired up to succeed with the product. Health and wellness apps do this best, so study them.
- **It gets the first action done** in a way that doesn't overwhelm.
- **It ends in a populated app** that already looks like it's meant for them.

## Case study: Ellie (daily planner, 2026 rebuild)
Before: no onboarding at all. Sign-up dropped users onto a blank planner.

After (see `assets/examples/ellie-flow-overview.png`):
1. **Welcome.** "A daily planner for people who say 'I have so much to do.'" Subtext: "Everything out of your head, a few things on today, each one with a time." A painterly sky-and-meadow background, the mascot at the bottom, then Get started and I already have an account. See `ellie-welcome-screen.png`.
2. **Belief.** "Ellie is a different kind of planner." A highlighted "Backed by psychology." line, a "Learn more about the Ellie method" sheet explaining the Zeigarnik effect, a testimonial carousel, and "Let's get started". See `ellie-belief-and-method-sheet.png`. The sheet teaches the method in four steps (Write it down, Pick a few, ...) and cites Bluma Zeigarnik's 1927 finding. Unfinished tasks keep nagging the brain until they're written down, which is the reason the brain dump exists.
3. **Identity.** "What best describes you?" Student, Teacher, Professional, Founder, Freelancer, Creator, Parent, Something else. The answer tailors the example chips.
4. **Pain.** "What's going on right now?" I feel overwhelmed, I keep forgetting things, I start the day without a plan, I put things off, I want to see my whole week, Just curious. Multi-select.
5. **Time-aware branch.** After 5 PM: "It's getting late." Plan tomorrow or Plan today.
6. **First action.** "What's the one thing you need to get done today?" One field, then an "Anything else?" field, then role-based Ideas chips.
7. **Second action.** "Anything you've been putting off?" This fills the brain dump. "Show me my day", with Skip available.
8. **Payoff.** "Tomorrow is ready." The real day view shows their tasks with times, plus a count of brain-dump items. "Save my day".

Author's notes on why it works:
- It starts with *why* the method works, so users buy in before touching anything.
- Asking for *one* task avoids freezing. The optional "anything else" turned out to collect several tasks per user (seen in analytics).
- When the user reaches home, today or tomorrow and the brain dump are already filled. The app isn't blank, so it feels made for them.
- It took about a week and many versions. It's still being tested. Expect to iterate.

## Related non-feature levers (same rebuild)
- **New screenshots and listing:** about 7% more downloads with no extra marketing.
- **Removed the free tier:** under 5% of users used it, and successful users were already paying.
- **Card-required trial:** the biggest short-term revenue jump. It needs trial-ending reminder emails and watching refunds. See `paywall-and-trial.md`.
- **Lesson:** brand, messaging, pricing, audience fit and onboarding move revenue more than shipping 150 small updates.
