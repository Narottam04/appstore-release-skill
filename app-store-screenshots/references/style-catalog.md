# Style catalog

Mix one item from each group per set. Keep the same choices across the set, and change the effect per slide.

## Layouts (renderer `layout` values)
| Layout | Looks like | Use for |
|---|---|---|
| `device-bottom` | Device rises from the bottom and bleeds off the edge, caption above | Default for most slides. Shows a lot of UI |
| `device-center` | Whole device floating, room around it | Loupes, calm or premium feel |
| `tilted` | Device rotated about 8° | Energy, breaking a monotonous set, a testimonial slide |
| `two-devices` | Two counter-rotated phones, back one slightly blurred | Before/after, two related screens, multi-platform |
| `caption-only` | A big statement, no device | Brand opener or closer, an awards slide |
| `panorama` *(HTML generator, not render.py yet)* | The whole set built as one wide canvas (slides × width), then sliced. Background, clouds and a tilted device run across slide boundaries | One world across the set; the strongest way to make a set feel designed. See "Device staging" below |
| *(planned)* `multi-platform` | Phone, tablet and laptop group | "Works everywhere" |
| *(planned)* `full-bleed` | UI fills the canvas with no frame | Modern minimal sets |

## Backgrounds (`background.type`)
| Family | Example | Fits |
|---|---|---|
| Soft gradient | Lavender to peach (Ellie's onboarding palette) | Calm productivity, wellness |
| Painted or illustrated scene | Watercolor sky and meadow, painted irises, woodblock prints | Premium and editorial, matches a painterly onboarding hero |
| Photographic, blurred | Meadow or aerial photo with `finish: "blur"` | Lifestyle, travel, fitness |
| Solid brand color | Duolingo green, Headspace orange | Strong brands, playful |
| Texture | Paper, linen, grain | Journaling, notes |
| Living environment with depth | A generated sky with a cloud sea, changing from sunrise to night across the set; frosted-glass cards on top; a cut-out cloud bank in front of the devices | Health, sleep, wellness, any "your day" story. Premium without looking AI-made |
| Flat black or white | Pure black or white, huge type, one accent color, giant numbers | Trackers and pro tools. A clean base to copy, then add depth |

Sources: your own art, public-domain paintings (Met Open Access, Rijksmuseum, Art Institute of Chicago CC0), Unsplash (check its licence), or images generated with agy in one consistent style (see `asset-generation.md`).

## Finishes (`background.finish`, plus `grain`)
`blur`, `soft`, `mono`, `warm`, `cinematic`, and `grain: true`. These are planned: risograph, halftone, one-bit dither, oil or watercolor restyle, fluted glass. Finishes apply to the background only. **The UI is never restyled.**

## Effects (per slide)
| Effect | Field | Purpose |
|---|---|---|
| Lift | `lift` | Float one row or card off a dimmed screen, larger. "This is the thing." |
| Loupe | `loupe` | A round magnifier on a small detail (time chip, flag, streak count) |
| Testimonial card | `testimonial` | Social proof on the slide |
| Highlight | `==text==` in a caption | A marker highlight on one word (matches the onboarding style) |
| Accent word | `**text**` in a caption | Brand-color emphasis |
| Mascot | `mascot` | Character placed near the caption for warmth |
| Objects | `objects` | Generated characters, props and stickers overlapping the device or the slide edge ("break the frame"), in front or behind |
| Badge | `badge` | A small uppercase eyebrow, for example "NEW · WIDGETS" |
| *(planned)* Annotations | | Numbered steps, arrows, outlines (help-center sets) |
| *(planned)* Focus blur | | One row sharp, the others blurred |
| *(planned)* Break-out card | | A card extending past the device edge |

## Devices
iPhone (Dynamic Island), Android (punch-hole), and iPad / tablet are drawn in CSS at any size. Planned: MacBook, browser window, Apple Watch.

## Ready-made looks (good starting points for the 5 variations)
1. **Calm editorial:** serif caption, soft gradient, `device-bottom`, marker highlight.
2. **Painted scene:** painting background with `finish: soft`, `device-center`, white caption over a scrim.
3. **Bold brand:** solid brand color, heavy sans caption, `tilted`.
4. **Proof-led:** pale gradient, testimonial card plus rating, `tilted`.
5. **Minimal:** off-white solid, small caption, `device-center` with a large loupe.

## Device staging (how strong fitness and health sets place devices)

A straight, centred phone on every slide looks clean but static. Mix these across the set, at most one or
two straight phones:

- **Tilt:** rotate phones 6° to 16°, alternating direction from slide to slide.
- **Crop with the edge:** let a big phone bleed off the side or bottom of the slide, so the slide feels
  larger than its frame.
- **Span the boundary:** in a panorama, lay one big tilted phone across the line between two slides, half on
  each. Use it once or twice per set, on slides that belong together (for example "log the workout" →
  "see the progress"). Keep each slide's caption and key card fully inside its own slide.
- **Pop components out:** glass cards and chips rebuilt from the app's components float in front of the
  phone, overlapping its edge, slightly rotated (−4° to 4°), larger than they are on screen.
- **Rise out of the scenery:** a foreground layer (clouds, water, terrain) covers the bottom of the phone,
  so the device sits inside the world instead of on top of it.
- **No device at all:** some slides show only rebuilt components (giant numbers, a hero ring, a chat answer).
- **Pair devices:** phone plus watch, or two counter-tilted phones, for "works everywhere" or before/after.

**Store limits on devices:**
- Apple's marketing guidelines ask for Apple bezels used "as is": no tilt, crop or shadow, and no drawn
  or 3D iPhones.
- Google recommends avoiding device imagery.

The strongest compliant move is therefore often a frameless screen or a rebuilt component. Tilting the
screen itself (no bezel) is a gray area. Drawn tilted phones are common in both stores but go against
Apple's guidelines: keep a frameless version of the App Store set ready (`references/store-compliance.md`).

Don't use every pattern everywhere. A full panorama is one structure, not the default: offer it next to a
mixed set (see "Set structures" in SKILL.md step 8), and choose each slide's placement from what that slide
says.

Check each slide on its own after slicing: in the store it's often seen alone. Captions and proof cards must
never be split by a boundary; only devices, scenery and decoration cross it.
