# The first screen (welcome / hero)

This screen decides whether the app feels premium. Reference: `assets/examples/ellie-welcome-screen.png`.

## Anatomy of the reference screen
| Layer | Ellie example | Rule |
|---|---|---|
| Background | Full-bleed painterly sky, clouds, green meadow | One evocative, calm scene. Illustrated or painted, not stock-photo cheesy. It fills the whole screen behind the status bar. |
| Brand mark | Small logo and wordmark, top left | Small and quiet. The headline is the hero, not the logo. |
| Headline | "A daily planner for people who say" plus "**'I have so much to do.'**" in an accent color | A serif display face, large (about 30 to 36 pt), and left-aligned. The second line quotes the user's own frustration. |
| Subtext | "Everything out of your head, a few things on today, each one with a time." | One sentence that states the method or promise. Smaller and lower contrast. |
| Character / object | Mascot at the bottom center, working on a laptop | One focal object in the lower third gives the screen warmth. Optional. |
| Primary button | "Get started", a solid brand-blue pill | Full width with comfortable side margins, about 52 to 56 pt tall. |
| Secondary button | "I already have an account", a translucent or pale pill | Clearly secondary but visible. Returning users must never hunt for it. |

Why it feels premium:
- Generous negative space, with only 2 lines of copy plus subtext and 2 buttons.
- A serif headline over an artful background reads as editorial, not template.
- The headline is written in the user's voice, which creates instant recognition ("that's me").
- Nothing to read beyond about 25 words.

## Headline formulas
1. "A [category] for people who say '[frustration]'."
2. "[Outcome], without [pain]."
3. "Your [thing], finally [adjective]."
4. "For the [identity] who [struggle]."
5. "[Number] minutes a day to [outcome]."

## Variations for other apps (keep the anatomy, change the scene)
| App type | Background scene | Headline example | Focal object |
|---|---|---|---|
| Planner / to-do | Sky and meadow, morning light | "A daily planner for people who say 'I have so much to do.'" | Mascot at a laptop |
| Calorie / nutrition | A sunlit kitchen table or a market still life, painted | "Eat well for people who say 'I hate counting calories.'" | Bowl or plate |
| Habit tracker | A sunrise over hills with a winding path | "Small steps for people who say 'I always fall off.'" | Footprints or a character on the path |
| Finance / budgeting | Calm ocean horizon, dusk | "Money calm for people who say 'Where did it all go?'" | A small boat or jar |
| Sleep / meditation | Night sky, moon over water | "Rest for people who say 'My mind won't switch off.'" | Moon reflection |
| Journaling | Paper texture with a window and rain | "A journal for people who say 'I never know what to write.'" | Notebook and pen |
| Fitness | A mountain trail with dawn gradient | "Training for people who say 'I don't know where to start.'" | Runner silhouette |
| Language learning | A watercolor city skyline of the target country | "Fluency for people who say 'I've tried apps before.'" | Speech bubble or character |

Background sources: commission an illustrator, use public-domain paintings (Met Open Access, Rijksmuseum), Unsplash photos given a painterly finish, or generate one in a consistent style. Keep it calm and low-detail where the text sits. Add a subtle gradient scrim behind the headline if contrast is below 4.5:1.

## Technical notes
- Draw the background edge to edge (ignore safe areas for the background, respect them for content).
- Supply @2x and @3x or vector assets. Use WebP for large paintings.
- Animate gently: a slow cloud drift or a 2 to 4 second idle loop for the mascot. Respect Reduce Motion.
- Test the headline at the largest Dynamic Type size, and let it wrap rather than truncate.
- A/B test the headline first. It's the cheapest, highest-impact variable.
