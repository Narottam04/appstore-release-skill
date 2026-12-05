# Screen library

Every screen type the genre playbook can call on. For each one:
- **When:** which genres use it, with the share of top 50 US apps from `benchmarks.md`;
- **Copy:** the formula;
- **Stores:** the data it saves;
- **Payoff:** where that data shows up later.

These are content specs. Layout and visuals are the user's design.

## Opening

### 1. Wow + promise (always)
See `first-screen-variations.md`. Buttons: start, and "I already have an account".

### 2. Purpose (always)
See `purpose-screen.md`. One screen in the genre's form, with an optional "Learn more" sheet.

## Questions

### 3. Goal
- **When:** plan-selling genres (quiz in Health & Fitness 86%, Education 78%, Lifestyle 67%).
- **Copy:** "What's your main goal?" Single choice, 4–6 options in the user's words, plus "Something else".
- **Stores:** `goal`.
- **Payoff:** plan focus, the playback screen, the paywall headline ("Your plan to [goal]").

### 4. Identity / role
- **When:** the answer tailors examples, templates or content (Ellie: Student, Teacher, Professional…).
- **Copy:** "What best describes you?" Sub: "We'll tailor your [first day / plan] to it."
- **Input:** a 2-column grid of 6–8 tiles, plus "Something else". Single select.
- **Stores:** `role`.
- **Payoff:** Ideas chips, templates, later emails.

### 5. Pain / obstacles
- **Copy:** "What's going on right now?" or "What's stopped you before?"
- **Input:** multi-select first-person statements ("I feel overwhelmed"), plus "Just curious".
- **Stores:** `pains[]`.
- **Payoff:** which features the plan leads with, and the paywall benefit order. Reflect them back within 1–2
  screens.

### 6. Level / baseline
- **Copy:** "Where are you starting from?" Or a 3-question placement check (Education).
- **Stores:** `level`.
- **Payoff:** starting difficulty and the projection. A placement check can double as the first win.

### 7. Constraints / schedule
- **Copy:** "How many days a week?", "How much time per day?", "Where will you train?"
- **Stores:** `days`, `minutes`, `equipment`.
- **Payoff:** the plan's schedule, reminder times, the plan card on the paywall.

### 8. Target date / milestone (optional)
- **Copy:** "When do you want to get there?" Or "Pick your first milestone."
- **Stores:** `target_date`.
- **Payoff:** the paywall headline ("…by June 14"). Only 9% of top paywalls use a goal or date, so this is an
  easy edge.

### 9. Taste picker
- **When:** Entertainment, content and feed apps.
- **Copy:** "Pick 3 or more you love." A grid of genres, characters or moods.
- **Stores:** `tastes[]`.
- **Payoff:** the first recommendation, feed order, paywall art.

### 10. Context branch (optional)
- **Example:** after 17:00 local time, "It's getting late." Offer "Plan tomorrow" (preselected) or "Plan
  today".
- **Other uses:** weekday or weekend, morning or night workout, first-timer or switching from a competitor.

## Payoff

### 11. Playback / proof
- **When:** after 2 or more questions, in any quiz flow. A third of quiz apps skip this and show nothing
  changing.
- **Copy:** "Because you [answer], we'll [what changes]." Add one honest projection, with the reason behind it.
- **Optional:** one real testimonial from someone with the same goal (testimonials: Health & Fitness 62%,
  Education 54%).

### 12. Building your plan
- **When:** plan genres (Health & Fitness 70%, Education 68%, Lifestyle 41%).
- **Content:** 2–3 seconds of animated checks that name their answers ("3 days a week ✓ · Home workouts ✓ ·
  Beginner-friendly ✓"). Never fake a long wait.

### 13. Plan / result ready
- **Copy:** "[Your plan / your path / your day] is ready."
- **Visual:** the real UI holding their data: the week, the first session, the first lesson, the creation.
  Show how it was derived and give an honest timeline.
- **Button:** "Start my plan", "Show me my day".

### 14. Guided first action (1–4 screens)
- **When:** Productivity, Photo & Video, Utilities, Lifestyle, Education's first lesson.
- **Copy:** "What's the one thing you need to [core verb] today?" Sub: "Just one. We'll build your [thing]
  around it."
- **Input:** a single field shaped like the real item. After it's filled, reveal "Anything else?".
- **Ideas chips:** 3 tailored suggestions ("+ Review the roadmap").
- **Second prompt:** a different data type ("Anything you've been putting off?" fills the backlog). Offer Skip
  here.
- **Stores:** written into the real data model, not a temporary one.
- **Variants by genre:**
  - Photo & Video: the first creation;
  - Utilities: the first scan or clean;
  - Entertainment: the first content.

### 15. Before / after
- **When:** Photo & Video (54%), Lifestyle (24%), Health & Fitness (20%, only with real, consented examples).
- **Content:** the transformation the user will get, ideally on their own input.

### 16. Value carousel
- **When:** Utilities and Productivity tools (feature carousel in 54% of top apps overall).
- **Content:** 2–3 cards, each an outcome ("Scan in one tap"), never a list of menus.
- **Rule:** never in place of the purpose screen in plan genres.

## Mechanics

### 17. Permission priming
- **When:** right before the permission is needed (notification pre-prompt: Health & Fitness 68%, Education
  60%, Utilities 30%).
- **Copy:** benefit first, using their data: "Get a nudge before Tuesday's session." Buttons: Allow, Not now.
- **Rule:** show the OS prompt only after Allow. On denial, continue and ask again later in context.

### 18. Account
- **When:**
  - genre-dependent: Health & Fitness 84%, Education 74%, Productivity 54%, Lifestyle 49%, Photo & Video 40%,
    Utilities 20%, Entertainment 16%;
  - outside the high-share genres, defer sign-up until sync or sharing needs it.
- **Copy:** "Save your plan" or "Save your progress". It protects what they just made.
- **Options:** Sign in with Apple, Google, an email code. Terms and Privacy below.

### 19. Rating warm-up (optional)
- **When:** right after a real moment of value (plan ready, first result). 37% of top apps ask during
  onboarding.
- **Rules:**
  - use the native prompt only (SKStoreReviewController, the Play In-App Review API);
  - never a custom star gate that filters unhappy users;
  - never on screens 1–3.

### 20. Commitment (optional)
- **Copy:** "I commit to [habit] for 7 days", with hold-to-confirm.
- **When:** works in health and wellness. Use only where the plan follows it.

### 21. Social proof / stats
- **Copy:** "Join [N] people who…", only if true and current. Testimonials only from real users.

## Close

### 22. Paywall (one, at the end)
See `paywall-and-trial.md`. The headline and plan card use the answers; the defaults follow the genre.

### 23. Welcome after purchase
- **When:** after a purchase or trial start (52% of top apps).
- **Copy:** "You're in, [name]." Then one sentence on the first thing to do ("Your first session is ready").
  Button: "Let's go".

### 24. Home
Populated with onboarding data. At most one optional coach mark on the most important control. No tour.
