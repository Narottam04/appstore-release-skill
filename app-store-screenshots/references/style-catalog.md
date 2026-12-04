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
| *(planned)* `panorama` | One background spanning slides 1 to 3 | A continuous story across the first row |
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
