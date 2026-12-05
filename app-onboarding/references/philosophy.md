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
- **It opens with a wow that keeps the promise.**
  - Screen 1 makes the app feel premium and confirms what the user came for.
  - It is the costliest screen: 10.2% of sessions end there.
- **It builds belief before effort.**
  - Screen 2 shows what the app does and why it works, so the user comes out fired up to succeed.
  - Health and wellness apps do this best, so study them.
- **It doesn't tour features.**
  - A screen-after-screen feature list ("connect your calendar, email forwarding, templates...") is the
    classic beginner mistake.
  - Exception: tool apps may show 2–3 outcome cards.
- **It gets the first action done, or builds the plan from honest questions,** without overwhelming the user.
- **It carries the user's answers all the way to the paywall**, then ends in a populated app that already looks
  meant for them.

## What the data says (Adapty, State of Onboarding 2026)
Full numbers and caveats are in `benchmarks.md`.
- **Finishing predicts paying.**
  - Finishers start trials at 14× the rate of users who leave.
  - Almost nobody who leaves early ever sees a paywall.
- **Each genre sells a different promise.** Health & Fitness and Education sell the plan, Photo & Video sells
  the result, Utilities sells the tool. That's why the body of the flow comes from `genre-playbook.md`.
- **Let the product set the length.**
  - Long, question-led flows complete less and start fewer trials.
  - But their trials convert better (about 30% against 19.7%), cancel less on day one, and earn the most per
    open.
- **Personalization rarely reaches the paywall.**
  - 52% of top apps personalize the onboarding, but only 9% of paywalls use the user's name, goal or date.
  - Only 1 in 5 apps saves the answers at all.
- **Judge by revenue, not completion.** The categories that complete least sell most.
- **Most apps never test.** Most tests that do run are too small to find a winner on paid conversion.

## Principles from Antonio Ferrara's guide (2024)
From "The Ultimate Guide to Onboarding in B2C Subscription-Based Apps". Only the free part was read; the
case studies are for subscribers.
- **Aim for the aha moment, not speed.** The goal is activation, not getting users through as fast as
  possible.
- **Increase value:**
  - deliver an immediate reward, or show benefits arriving soon when the real result takes weeks (Noom,
    Headspace);
  - make claims trustworthy with social proof and research;
  - customize to the user;
  - let them build their own version, because the IKEA effect creates attachment.
- **Reduce cognitive friction:**
  - split long flows into chunks with clear progress;
  - start with low-friction questions;
  - use visuals instead of heavy text.
- **Build a mental model:**
  - shift wrong expectations ("results take time");
  - show how an estimate was derived;
  - don't overpromise;
  - introduce features only as needed.
- **Mistakes to avoid:**
  - **Removing friction no matter what.** Motivation peaks during onboarding, so don't offer Skip on a step you
    want everyone to do.
  - **Giving information instead of driving action.**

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
