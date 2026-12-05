# Screen 2: purpose

One screen that tells the user **what the app does and why it works**, before they put in any effort. This is
Ellie's "belief first" idea, kept in every app. Its **form** changes with the genre, because "backed by
psychology" only fits apps that really run on a method.

**Why one screen:**
- Screen 2 loses about 1.8% of sessions (`benchmarks.md` section 4). It's worth that cost when it makes the
  rest of the flow feel justified.
- Depth goes into an optional **"Learn more" sheet**, which costs nothing for users who don't open it.

## Pick the form by genre

| Genre (see `genre-playbook.md`) | Form | What it shows |
|---|---|---|
| Health & Fitness, Education, habit, sleep, planner | **Method** | "[App] is a different kind of [category]." A highlighted "Backed by [principle]." One sentence on how the app applies it. 2–3 real testimonials. A "Learn more about the [App] method" sheet |
| Lifestyle | **Method or transformation** | A real method if there is one (expressive writing). Otherwise "Before: ___ → After: ___" in their words |
| Photo & Video, AI tools | **Proof of the result** | A before → after, ideally interactive (a drag slider) or animated once. One line on what makes it work |
| Productivity tools | **Method or 3 steps** | Ellie-style method, or "How it works" in 3 short steps with tiny visuals |
| Utilities | **3-step demo** | "Point → tap → done" or a 5-second live demo. May merge into screen 1 |
| Entertainment | **Content taste** | A moment of the content itself (a scene, a story's first lines, a character's first message) plus real social proof |
| Finance *(estimate)* | **Method** | Pay yourself first, envelope budgeting. One sentence, then the "Learn more" sheet |
| Dating / social *(estimate)* | **Proof** | Real (consented) success numbers or how matching works in 3 steps |

The forms share one rule: **a user who reads only the headline knows what the app does for them.**

## Principles for method apps
Pick the one principle the app genuinely runs on and cite the original source.

| Category | Principle | One-line explanation | How the app applies it |
|---|---|---|---|
| Planner / to-do | Zeigarnik effect (Bluma Zeigarnik, 1927) | Unfinished tasks keep nagging your mind until they're written down. | A brain dump captures everything, then you pick a few for today. |
| Planner / focus | Implementation intentions (Gollwitzer, 1999) | "When and where" plans make action much more likely. | Give every task a time. |
| Habits | Habit stacking / cue-routine-reward (Duhigg, Clear) | New habits stick when tied to an existing cue. | "After coffee, I will..." setup. |
| Habits | Small wins (Amabile & Kramer) | Visible progress fuels motivation. | Streaks and progress rings. |
| Nutrition | Self-monitoring | Tracking intake raises awareness and supports change. | Low-friction logging such as photo AI. |
| Fitness | Progressive overload | Small, steady increases drive results. | An auto-adjusting plan. |
| Fitness / recovery | Training load and recovery (readiness) | Training hard when recovered, and easing off when not, drives progress without burnout. | A daily readiness score that adjusts the session. |
| Finance | Mental accounting (Thaler) / pay yourself first | Naming jars for money changes behavior. | Envelope or jar budgets. |
| Language | Spaced repetition (Ebbinghaus forgetting curve) | Reviewing just before forgetting locks memory in. | A smart review schedule. |
| Journaling | Expressive writing (Pennebaker) | Writing about thoughts reduces rumination. | Guided prompts. |
| Sleep | Cognitive offloading / wind-down routines | Writing worries down before bed helps you fall asleep. | An evening "unload" prompt. |

## The "Learn more" method sheet
- **Title:** "The psychology of the [App] method", or "How [App] works".
- **Principle:** its name, and 3 to 4 plain sentences with a cited source.
- **Steps:** "The [App] method turns that into N steps", shown as small step cards.
- **Close:** a "Done" button returns to screen 2. The sheet never adds a step to the flow.

Reference: `assets/examples/ellie-belief-and-method-sheet.png`. It shows "Backed by psychology", the
testimonial row, and the Zeigarnik sheet with four steps.

## Rules
- **One principle, proof or demo.** Explain it in 3 to 4 plain sentences at most, and tie it to a feature the
  user is about to use.
- **Honest only:**
  - If no principle genuinely fits, use the transformation or the proof form instead of forcing science.
  - Never invent statistics.
  - Testimonials and counts must be real and current.
- **Set expectations:** if results take time, say so here or on the plan screen. Overpromising raises day-one
  cancellations and refunds.
- **One screen.** Depth goes into the sheet, not into extra screens.
