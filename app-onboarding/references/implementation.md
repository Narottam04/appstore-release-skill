# Implementation

## Architecture
- Model onboarding as a **step list driven by config** (an array of step IDs with conditions). That lets you reorder, A/B test or skip steps without rewriting screens.
- Keep one state object: `{ step, role, pains[], planDay: 'today'|'tomorrow', firstItems[], backlogItems[], permissions{}, completedAt }`.
- Persist state after every step (AsyncStorage/MMKV, UserDefaults/SwiftData, or shared_preferences) so a killed app resumes.
- Hold user-entered items locally until the account exists, then write them to the real data store and sync. Never lose what they typed.
- Gate the flow with a `hasCompletedOnboarding` flag stored both locally and on the user profile. A returning user who signs in on a new device skips it.
- Put the step order and copy variants behind remote feature flags (PostHog, Firebase Remote Config, Statsig) so you can test without a release.

## Framework notes
- **SwiftUI:** a `NavigationStack` with a path enum, or a `TabView(.page)` with swipe disabled. Use `@Observable` for the onboarding model. Use `.sensoryFeedback` on selections. The hero background goes in a `.ignoresSafeArea()` image.
- **React Native / Expo:** use an Expo Router group `app/(onboarding)/` with one route per step, or a single screen with a step index and Reanimated transitions. Use `expo-haptics`. Handle the keyboard with `KeyboardAvoidingView` or `react-native-keyboard-controller`.
- **Flutter:** a `PageView` with `NeverScrollableScrollPhysics`, and a Riverpod or Bloc onboarding notifier.
- **Web:** URL per step (`/welcome/role`) so the back button works. Store state in localStorage until sign-up.

## Analytics events (minimum)
| Event | Properties |
|---|---|
| `onboarding_started` | variant |
| `onboarding_step_viewed` | step_id, index, variant |
| `onboarding_step_completed` | step_id, index, value summary (no personal text) |
| `onboarding_item_added` | source: typed / chip, step_id |
| `onboarding_skipped` | step_id |
| `onboarding_completed` | items_count, duration_s, variant |
| `activation` | the activation event, fired in-app |

Build a funnel from `onboarding_started` → each step → `onboarding_completed` → `trial_started` → day-1 return → day-7 return. Compare variants.

## Time-aware branch
Use the device's local time: `hour >= 17` means preselect "Plan tomorrow". Let the user override it.

## Accessibility
Every tile and chip needs a label and a selected trait. Headlines must reflow at large text sizes. The primary button stays reachable when the keyboard is open.
