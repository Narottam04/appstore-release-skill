# Store compliance check (App Store and Google Play)

Run this on every set before export. Store rules change: before a real submission, check the current
App Store Review Guidelines (section 2.3, accurate metadata), App Store Connect screenshot specifications,
and the Google Play metadata policy and screenshot requirements. Note the date you checked in `history.md`.

## Both stores

- **Show the app in use.** Most slides must show real app UI captured from the build (or a faithful
  composite of real screens). No title-card-only sets, no splash screens as the main content, no UI drawn
  or generated to look like the app. Components rebuilt in code from the app's own source count as real
  UI when they match it: same labels, colors, shapes and data the app shows. Invented UI never does. Keep a
  captured screen on some slides as well.
- **Nothing the app can't do.** Every feature shown or named exists in the build being submitted.
- **Proof must be real and current:** ratings, review counts, user numbers, awards, press logos, testimonials.
  Keep the source of each in `brief.md`. Generated people are never presented as real users or reviewers.
- **No other brands' marks** unless the app really integrates with them and use is allowed (partner logos
  like Garmin or Strava only for real integrations). No celebrities or real people without permission.
- **Age-appropriate.** The screenshots must fit the app's age rating.
- **Readable text.** Captions legible at store thumbnail size; demo data free of real personal info.

## App Store

- Sizes: at least the 6.9" iPhone set (`iphone-6.9`, 1320×2868) and, if the app runs on iPad, the 13" iPad
  set (`ipad-13`, 2064×2752). 1 to 10 screenshots per size. PNG or JPEG, flattened RGB, no transparency.
- Apple device frames are fine. Don't show Android devices or mention other platforms.
- "#1", "best", awards and rankings only when true and verifiable (an actual Editors' Choice or App of the
  Day can be shown).

## Google Play

- Phone: 2 to 8 screenshots, PNG or JPEG (24-bit, no alpha), each side 320 to 3840 px, the long side at most
  twice the short side; at least 1080 px on the short side is recommended (`play-phone`, 1080×1920).
  Tablets: `play-tablet-10` (1600×2560). The feature graphic (1024×500) is a separate asset.
- Text in graphic assets must avoid: rankings or performance claims ("#1", "Best", "Top", award-style
  claims not from Google Play), prices and promotions ("Free", "50% off", "sale"), calls to action
  ("Download now", "Install"), and misleading badges. Make a **Play variant** of the captions and proof
  slides without these, even when the App Store set may keep a verified "#1" or award.
- Don't use iPhone frames on Play. Use a neutral Android frame, a frameless screen, or a generic device.

## Before export, confirm

- [ ] Each slide's screen is a real capture listed in `captures/`
- [ ] Every proof element has a source line in `brief.md`
- [ ] Play caption variant has no ranking, price or call-to-action words
- [ ] Device frames match the store
- [ ] Exact pixel sizes and RGB without alpha (check with `magick identify -format "%wx%h %[channels]\n" *.png`)
