# Screen 1: wow + promise

The first screen has two jobs at once:
1. **Wow.** In the first second the user should think "oh, this is a premium app".
2. **Promise.** The headline confirms what made them tap: the ad, the store screenshots, the search.

**Why both matter:**
- **It is the costliest screen.** It loses 10.2% of sessions, five times any later screen
  (`benchmarks.md` section 4).
- **It is where intent is kept or lost.** Ad users arrive with intent, and Meta users finish 10.7 points more
  often than organic users. If screen 1 doesn't confirm the ad, they leave before the onboarding starts.

The design is the user's. This file gives the content, the rules, and concepts to choose from.

## What's on it
| Element | Content rule |
|---|---|
| Wow layer | One evocative scene or a short motion moment that belongs to the product's world (see concepts below). Full-bleed |
| Brand mark | Small and quiet. The headline is the hero |
| Headline | Confirms the promise in the user's words. One or two lines |
| Subtext (optional) | One sentence stating the method or outcome |
| Primary button | "Get started" or a verb tied to the promise ("Build my plan", "Try it on my photo") |
| Secondary button | "I already have an account". Visible, never hidden |

Keep it under about 25 words in total.

## Rules
- **Instant:**
  - the headline and both buttons show from the first frame;
  - animation plays around them, settles in 1–2 seconds, loops gently or stops, and never delays a tap;
  - no splash-then-intro sequence and no video that must finish.
- **Bundled:** the asset ships in the app and loads offline. Prefer vector, Lottie or Rive, code-driven
  animation, or compressed WebP/HEIC images. Never a network fetch on screen 1.
- **Reduce Motion:** show a still frame of the same scene.
- **Readable:** contrast of 4.5:1 or more behind the headline (add a soft scrim if needed). Test the largest
  text size; let it wrap, never truncate.
- **One promise:**
  - If the main ad says "turn your selfie into anime", screen 1 shows that and says that.
  - With several campaigns, route each to its own headline variant (remote config keyed by campaign or source).
- **One world:** continue the visual world of the store screenshots and the icon, so the store page and the
  first screen feel like one product.

## Headline formulas
1. "A [category] for people who say '[frustration]'." (Ellie)
2. "[Outcome], without [pain]."
3. "Your [thing], finally [adjective]."
4. "For the [identity] who [struggle]."
5. "[Number] minutes a day to [outcome]." Only if true.
6. "[The ad's promise, word for word]." For campaign variants.

## Wow concepts by genre
Offer the user 3 concepts. Each one is a scene, a motion and a focal object. These are starting points; build
from the product's own world.

| Genre | Concept ideas |
|---|---|
| Fitness / training | A galaxy or night sky that resolves into the app's activity ring. A dawn mountain trail with light rising. A pulse line that becomes the horizon |
| Sleep / meditation | Moon over still water with a slow ripple. A slow star field. Clouds drifting at dusk |
| Nutrition | A painted market still life. A sunlit kitchen table with steam rising |
| Habits | A sunrise over hills with a winding path. Footprints appearing one by one |
| Education / language | A watercolor skyline of the target country. Letters that settle into a word |
| Lifestyle (astrology, journaling, recipes) | Constellations connecting. Rain on a window over a notebook. A table being set |
| Entertainment | The content itself: a living key-art scene, a character's idle loop, a cinematic still with motion |
| Photo & Video | The ad's effect playing once on a real-looking photo (before → after wipe) |
| Productivity / planner | A painterly sky and meadow (Ellie). Paper with a soft shadow and a single task checking itself |
| Utilities | A clean, confident demo of the result in one motion (a document flattening into a scan, storage freeing up) |
| Finance | A calm ocean horizon at dusk. Coins settling into a jar |

**Background sources:**
- your own art;
- public-domain paintings (Met Open Access, Rijksmuseum, Art Institute of Chicago CC0);
- Unsplash with a painterly finish;
- images generated in one consistent style (agy);
- code-driven animation (shaders, particles, Rive).

## Reference: Ellie's first screen
See `assets/examples/ellie-welcome-screen.png`.

| Layer | Ellie |
|---|---|
| Wow | Full-bleed painterly sky, clouds, green meadow; the hamster mascot at a laptop in the lower third |
| Promise | "A daily planner for people who say '**I have so much to do.**'" |
| Subtext | "Everything out of your head, a few things on today, each one with a time." |
| Buttons | Get started (solid), I already have an account (pale) |

**Why it works:**
- generous space;
- an editorial serif over an artful scene, so it reads as premium rather than template;
- a headline in the user's voice, so the user thinks "that's me";
- under 25 words.

**Don't copy:** the art, mascot or wording.

## Test it first
The headline is the cheapest, highest-impact variable. Test headline variants, or campaign-matched headlines
against one generic headline, before you touch anything else in the flow. Judge the result on paid conversion
per open, not only on screen-1 drop-off.
