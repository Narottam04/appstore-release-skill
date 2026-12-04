# Store compliance check (App Store and Google Play)

Run this on every set before export. Rules below were read from the official pages on 2026-12-04. Store
rules change: before a real submission, re-check the pages listed under "Sources" and note the date you
checked in `history.md`.

"Must" = the store's requirement or review guideline (a set can be rejected or the listing limited).
"Should" = the store's own recommendation (affects how assets show or get promoted).

## Status bar (the top line with time, signal and battery)

Neither store says the status bar must be removed, but both are strict about what it shows. **Default:
hide it.** Crop the status bar off the capture, or let the UI run to the top of the frame. A rebuilt
component needs no status bar at all. When a slide does show one, make it clean:

- **Both:** no carrier or provider name, no notifications or notification icons, no "Demo data" or debug
  labels. Signal, Wi-Fi and battery icons full. Time 9:41.
- **App Store (must):** show a full network icon (or product designator), full Wi-Fi and a full battery.
  Never an Android status bar in an iPhone set: that counts as another platform's imagery under guideline
  2.3.10. iPhone sets need iOS captures (Simulator:
  `xcrun simctl status_bar booted override --time 9:41 --dataNetwork wifi --wifiBars 3 --cellularBars 4 --batteryState charged --batteryLevel 100`).
- **Google Play (should):** "Edit excess elements in the notification bar". No service providers or
  notifications, full battery, Wi-Fi and cell icons. Emulator demo mode: set the clock to 0941, battery to
  100 and not plugged, Wi-Fi level 4, mobile level 4 with no data type and no carrier, notifications
  hidden. Don't hide the mobile icon: "full" is what's asked for.

## Both stores

- **Show the app in use (must).**
  - Apple: screenshots must show the app in use, "not merely the title art, login page, or splash screen".
    More than half the screenshots for each device must show the app in use. Overlays and marketing text
    are fine, as long as they don't crowd out the app.
  - Google: screenshots "must demonstrate the actual in-app or in-game experience".
  - Components rebuilt in code from the app's own source count as real UI when they match it: same labels,
    colors, shapes and data the app shows. Invented UI never does. Keep a captured screen on some slides.
    On Play, put UI-first slides in the first three positions.
- **Nothing the app can't do.** Every feature shown or named exists in the build being submitted, and the
  UI matches the current version. Apple asks you to update screenshots with each new UI.
- **Fictional data only (must, Apple 2.3.9).** Show fictional account information, never data from a real
  person. Use dummy data (SKILL.md step 7), believable names, no real emails or phone numbers.
- **Rights.** You need the rights to every image, font, photo and character on the slides. No celebrities,
  real people, other brands' logos or third-party characters without permission. Partner logos (Garmin,
  Strava) only for real integrations, and on Apple only as copy or badges, never as device images.
- **Age-appropriate (must).** Apple: screenshots must fit a 4+ rating even if the app is rated higher.
  Google: nothing sexually suggestive, violent or drug-related; language suitable for all audiences.
- **No prices or promotions.** Apple 2.3.7: screenshots must not include prices. Also no discounts, and
  purchases must be marked clearly when featured items need them (2.3.2). Google: no price or promotional
  text ("Free", "10% off", "Sale").
- **Readable.** Captions legible at store thumbnail size. Google: taglines take up no more than about 20%
  of the image; avoid small text and busy backgrounds behind text. Nothing blurry, stretched or skewed.
- **No time-sensitive content (should).** Avoid holiday or dated content that goes stale; if you use it,
  swap it out on time.
- **Localize** captions and any text overlays per market.

## App Store

- **Sizes and counts (must):** 1 to 10 screenshots per device size; `.png`, `.jpg` or `.jpeg`, no alpha or
  transparency.
  - App Store Connect requires at least one screenshot for "iPhone with Dynamic Island (medium display)"
    (1206×2622 or 1179×2556) and, if the app runs on iPad, the 13" iPad (2064×2752 or 2048×2732).
  - `iphone-6.9` (1320×2868) sits in the large class. If the UI is the same across sizes, the highest
    required resolution can be scaled down.
  - Confirm the required classes in App Store Connect before export. Add a renderer target for any
    required size that's missing.
- **Device frames.** Apple's marketing guidelines ask for Apple-provided product bezels, used "as is":
  no tilting, cropping, reflections, shadows or added cases. They also forbid 3D renders or illustrations
  that simulate an Apple product.
  - Safest for the App Store set: frameless UI (the screen with rounded corners, no device), or Apple's
    official bezel images unmodified.
  - CSS-drawn iPhones and tilted or cropped devices are common in the store but go against these
    marketing guidelines. Use them knowingly, and keep a frameless version ready.
- **No other platforms (must, 2.3.10).** No Android devices, Android status bars, Google Play badges or
  other app stores' names or imagery.
- **Apple trademarks in captions.** Write "iPhone", "iPad", "Apple Watch" and "App Store" exactly like
  that, never all caps. Say "LOOP for iPhone", not "iPhone LOOP". Don't use Apple product names as puns.
- **Home Screen and notifications.** Don't show a Home Screen except for widgets with no third-party
  content. Show at most one notification, from your own app, on the Lock Screen.
- **Rankings and awards:** "#1", "best", awards and rankings only when true and verifiable. A real Editors'
  Choice or App of the Day can be shown.
- **Should:** if the app supports Dark Mode, include at least one Dark Mode screenshot. The first one to
  three screenshots show in search results, so they carry the hook.

## Google Play

- **Sizes and counts:**
  - Phone (must): 2 to 8 screenshots, PNG or JPEG (24-bit, no alpha), up to 8 MB each, each side 320 to
    3840 px, the long side at most 2.3× the short side. Use 9:16 portrait (`play-phone`, 1080×1920),
    16:9 landscape, or both.
  - Recommendation formats: at least 4 screenshots at 1080 px or more.
  - Tablets and Chromebooks: at least 4 screenshots, 1080 to 7680 px, 16:9 or 9:16 (`play-tablet-10`).
  - Foldables, Wear OS (1:1, at least 384×384, no frames, extra text or backgrounds), TV, Automotive and
    XR have their own rules. Check them before exporting for those devices.
  - The feature graphic (1024×500, no alpha) is a separate asset. Keep its key elements out of the cutoff
    zones.
- **Banned words in screenshots** (screenshots, feature graphic, video):
  - rankings and performance claims: "Best", "#1", "Top", "New", "Million Downloads", "App of the year",
    award icons;
  - price and promotion: "Free", "Discount", "Sale", "10% off";
  - Google Play programs: "Editor's choice";
  - user testimonials and accolades;
  - calls to action: "Download now", "Install now", "Try now".

  Make a **Play variant** of the captions and proof slides without these, even when the App Store set
  keeps a verified "#1", award or testimonial.
- **Device imagery (should):** Google recommends avoiding device imagery, "as this can become obsolete
  quickly or alienate some users". Prefer frameless UI or a generic neutral device, never an iPhone frame.
- **No fingers or hands tapping the device**, unless the app is used off-device.
- **Stylized sets that run UI across several screenshots are allowed** (panoramas), but put clear UI in
  the first three.

## Before export, confirm

- [ ] More than half the slides per device show the app in use, real captures or faithful rebuilds
- [ ] Status bars hidden, or clean: 9:41, full signal, Wi-Fi and battery, no carrier, no notifications
- [ ] iPhone set uses iOS captures only, no Android status bar or device; Play set has no iPhone frame
- [ ] Every proof element has a source line in `brief.md`; the Play variant has no ranking, award,
      testimonial, price or call-to-action words
- [ ] No prices, no real personal data, all assets owned or licensed
- [ ] Device frames: App Store set frameless or Apple bezels as is (or a knowing choice logged in
      `history.md`)
- [ ] Captions at most about 20% of the slide and readable at thumbnail size
- [ ] Exact pixel sizes and RGB without alpha (check with `magick identify -format "%wx%h %[channels]\n" *.png`)

## Sources (read 2026-12-04)

- Apple App Review Guidelines 2.3 (2.3.2, 2.3.3, 2.3.7, 2.3.8, 2.3.9, 2.3.10): https://developer.apple.com/app-store/review/guidelines/
- Apple guideline 2.3.3 help: https://developer.apple.com/help/app-review/guideline-reference/2-3-3-screenshots
- Apple Marketing Resources and Identity Guidelines (status bar, bezels, trademarks): https://developer.apple.com/app-store/marketing/guidelines/
- App Store Connect screenshot specifications: https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications
- Apple product page guidance: https://developer.apple.com/app-store/product-page/
- Google Play preview assets: https://support.google.com/googleplay/android-developer/answer/9866151
- Google Play metadata policy: https://support.google.com/googleplay/android-developer/answer/9898842
