# Implementation (only when the user asks to build)

## Architecture
- **A config-driven step list.** Model onboarding as an array of step IDs with conditions (genre branch, time
  of day, traffic source). That lets you reorder, A/B test or skip steps without rewriting screens.
- **One state object.** Keep the answers generic so any genre fits:
  `{ step, answers: { goal, role, pains[], level, days, minutes, target_date, tastes[], ... }, items[], source, variant, permissions{}, completedAt }`.
- **Persist after every step** (AsyncStorage/MMKV, UserDefaults/SwiftData, or shared_preferences), so a
  killed app resumes.
- **Hold user-entered items locally until the account exists,** then write them to the real data store and
  sync. Never lose what they typed.
- **Gate with `hasCompletedOnboarding`,** stored both locally and on the user profile. A returning user who
  signs in on a new device skips onboarding.

## Save answers where the paywall can read them
- **Write each answer as a user attribute** as soon as it's given: the subscription or paywall SDK
  (RevenueCat, Adapty, Superwall), analytics (PostHog, Amplitude, Firebase) and the profile.
  - Only 19.2% of apps do this, and it is what lets the paywall match the user.
- **Read the traffic source at first launch** (attribution SDK, Apple Search Ads attribution, campaign deep
  link), store it as `source` and `campaign`, and use it to pick:
  - the screen-1 headline variant;
  - the paywall offer.
- **Fill paywall copy from variables with a fallback:** "Your plan to {goal|get stronger}". Never render an
  empty variable.

## Screen 1 performance
- Bundle the hero asset. No network on screen 1.
- **Animation:**
  - code-driven, Lottie or Rive;
  - starts behind visible text and buttons;
  - settles in 1–2 seconds;
  - stops or loops gently.
- **Reduce Motion:** a still frame (`UIAccessibility.isReduceMotionEnabled`,
  `AccessibilityInfo.isReduceMotionEnabled`, `MediaQuery.disableAnimations`).
- **Measure time-to-interactive** of screen 1 on a low-end device.

## Framework notes
- **SwiftUI:**
  - a `NavigationStack` with a path enum, or a `TabView(.page)` with swipe disabled;
  - `@Observable` for the onboarding model;
  - `.sensoryFeedback` on selections;
  - the hero goes in a `.ignoresSafeArea()` layer.
- **React Native / Expo:**
  - an Expo Router group `app/(onboarding)/` with one route per step, or a single screen with a step index and
    Reanimated transitions;
  - `expo-haptics`;
  - handle the keyboard with `KeyboardAvoidingView` or `react-native-keyboard-controller`.
- **Flutter:** a `PageView` with `NeverScrollableScrollPhysics`, and a Riverpod or Bloc onboarding notifier.
- **Web:** a URL per step (`/welcome/goal`) so the back button works. Store state in localStorage until
  sign-up.

## Analytics events (minimum)
| Event | Properties |
|---|---|
| `onboarding_started` | variant, source, campaign, country |
| `onboarding_step_viewed` | step_id, index, section, variant |
| `onboarding_step_completed` | step_id, index, value summary (no personal text) |
| `onboarding_item_added` | source: typed / chip, step_id |
| `onboarding_skipped` | step_id |
| `onboarding_completed` | items_count, duration_s, variant |
| `paywall_viewed` | placement, variant, personalized: true/false |
| `trial_started` / `purchase_completed` | product, plan length, trial length, price, variant |
| `trial_cancelled` | hours_since_start (to compute day-one cancellations) |
| `activation` | the activation event, fired in-app |

## Funnel and metrics
- **Funnel:** `onboarding_started` → each step → `onboarding_completed` → `paywall_viewed` → `trial_started` or
  `purchase_completed` → paid (after the trial) → day-1 return → day-7 return.
- **Main metrics:** revenue per onboarding open and paid conversion per open.
- **Also track:** completion, drop-off per screen, trial starts per open, trial-to-paid, day-one cancellations.
- **Break down by:** variant, traffic source and country.

## A/B tests
- Put the step order, copy variants, the screen-1 headline and the paywall setup behind remote config or flags
  (PostHog, Firebase Remote Config, Statsig, or the paywall SDK's flow builder), so tests ship without a
  release.
- **Test the onboarding and the paywall together.** The paywall result depends on the flow before it.
- **Size for paid conversion:**
  - 2 variants, not 5;
  - estimate how long it takes to collect enough paid conversions per variant;
  - the median test variation collects only 43, which is why only 1 in 6 tests finds a winner.
- **Keep a "no winner" test running** longer before you drop the idea, and log every test and result in the
  spec.

## Time-aware branch
Use the device's local time: `hour >= 17` means preselect "Plan tomorrow". Let the user override it.

## Accessibility
- Every tile and chip has a label and a selected trait.
- Headlines reflow at large text sizes.
- The primary button stays reachable when the keyboard is open.
