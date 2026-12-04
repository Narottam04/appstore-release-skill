# App Launch Playbook: Everything Except Your Core Logic

Dec 4, 2026 · @Narucharu

## How to use this playbook

Start the slow-to-approve items 4 to 6 weeks before launch: Apple and Google accounts, D-U-N-S and Google's 14-day closed test. Everything else fits in the last 2 to 3 weeks. Tick each box as you go. Each section ends with a short "Done when" line you can test against.

Recommended order, with weeks counted back from launch day:

1. **T-6 weeks:** Phase 0 accounts and business setup. These wait on other people.
2. **T-5 weeks:** Phase 1 foundations: environments, IDs and secrets.
3. **T-5 to T-3 weeks:** Build the surrounding features: onboarding, sign-in, payments, notifications, analytics.
4. **T-4 weeks:** Start the beta. Google Play's closed test must run 14 days in a row before production access.
5. **T-3 to T-2 weeks:** Quality pass, legal pages, privacy forms, store listing and screenshots.
6. **T-2 weeks:** Release pipeline and first store submission. Leave room for one rejection round.
7. **T-0:** Launch-day runbook.
8. **T+1 week onward:** Operations.

Assumptions: a mobile app on iOS and Android, plus a small website, with a hosted backend (Supabase, Firebase or your own API). Skip what doesn't apply. If you're web-only, skip the store sections.

Store rules change every year. Items marked **(verify)** depend on Apple's or Google's current rules, so check the linked policy page before you rely on them. I wrote this from knowledge current to mid-2026 and haven't re-checked each rule today.

## Phase 0: Accounts and business setup

Open these accounts first. Verification can take days or weeks, and you can't code your way around it.

**Decide: individual or company**

- [ ] Decide whether you publish as yourself or as a company. A company shows its name as the seller on the App Store. An individual account shows your legal name and, in the EU, may show your address and phone number publicly.
- [ ] If you go with a company, register it and open a business bank account first. Every later account needs the legal name, address and tax ID to match exactly.

**Apple**

- [ ] Turn on two-factor authentication on the Apple ID you'll use. Use a dedicated work Apple ID, not a personal one.
- [ ] For a company, get a free D-U-N-S number from Dun & Bradstreet. It takes about 5 to 14 business days. Make the legal name and address match your registration exactly.
- [ ] Enroll in the Apple Developer Program for $99 a year. Approval for individuals is often same-day. Companies can take days because Apple may call to verify.
- [ ] In App Store Connect, open Business and sign the Paid Apps agreement. Add bank details and complete the tax forms: W-9 in the US, W-8BEN or W-8BEN-E outside the US. In-app purchases and paid apps won't work until this is done.
- [ ] Apply to the App Store Small Business Program if you earn under $1M a year. Apple's commission drops from 30% to 15%, but only after you apply.
- [ ] Declare your EU Digital Services Act trader status in App Store Connect. **(verify)** If you skip it, your app can't be listed in EU storefronts. Traders must publish an address, phone and email.
- [ ] Invite any collaborators under Users and Access with the narrowest role they need: Developer, App Manager or Marketing.

**Google**

- [ ] Create a Google Play Console account for a one-time $25 fee. Complete identity verification. Organizations need a D-U-N-S number too.
- [ ] Know the new-account rule. **(verify)** Personal accounts created after November 2023 must run a closed test with at least 12 opted-in testers for 14 days in a row before they can apply for production access. Start this by T-4 weeks. Organization accounts are currently exempt.
- [ ] Set up a payments profile and merchant account if you'll sell anything. Google takes 15% on your first $1M of earnings each year automatically.
- [ ] Create a Google Cloud project for OAuth: Google sign-in, maps and so on. Put a billing alert on it right away.

**Domain, email and identity**

- [ ] Buy your domain from a registrar with free WHOIS privacy, such as Cloudflare, Porkbun or Namecheap. Turn on auto-renew and registrar lock.
- [ ] Set up a real mailbox on your domain, for example support@ and hello@. Google Workspace, Fastmail and Zoho all work. Reviewers and users trust a domain email more than a Gmail address.
- [ ] Create a password-manager vault just for this app and keep every account, recovery code and API key in it.
- [ ] Claim your app's name on social handles you might use, and check the name for trademark conflicts. In the US, search USPTO's trademark search.

**Services you'll need later, so create the accounts now**

- [ ] Hosting and backend: Vercel, Netlify or Cloudflare for the web. Supabase, Firebase or Railway for the backend.
- [ ] Payments: Stripe for the web, and RevenueCat if you'll sell subscriptions inside the app.
- [ ] Email sending: Resend, Postmark or AWS SES.
- [ ] Analytics and crashes: PostHog and Sentry, or Firebase Analytics and Crashlytics.
- [ ] Uptime: Better Stack, UptimeRobot or Checkly.
- [ ] Turn on two-factor authentication on every account above, and put a billing or budget alert on every pay-per-use one.

**Done when:** you can sign in to App Store Connect and Play Console, the Paid Apps agreement shows Active, and the domain email both sends and receives.

## Phase 1: Project foundations

You need two separate environments, development and production, before any real user signs up. Mixing them is the most common cause of "it works for me but not for users".

**Identifiers (permanent, so choose carefully)**

- [ ] Pick a reverse-domain bundle ID, for example `com.yourcompany.appname`. Use the same string for iOS (Bundle Identifier) and Android (`applicationId`). You can never change it after the first upload.
- [ ] Register the App ID in Apple Developer under Certificates, Identifiers & Profiles. Turn on the capabilities you'll need now: Sign in with Apple, Push Notifications, Associated Domains, In-App Purchase.
- [ ] Create the app record in App Store Connect (name, primary language, bundle ID, SKU) and in Play Console. The store name can be up to 30 characters on both stores, and it must be unique on the App Store.
- [ ] Optionally add a dev variant with its own bundle ID, for example `com.yourcompany.appname.dev`, so the dev and prod builds can sit side by side on your phone.

**Environments**

- [ ] Create two backend projects, `appname-dev` and `appname-prod`, each with its own database, auth settings, storage bucket and API keys.
- [ ] Create two sets of third-party keys: Stripe test and live, RevenueCat sandbox and production, Sentry environments, PostHog projects.
- [ ] Keep config in environment files: `.env.development`, `.env.production`, and a committed `.env.example` with names only, no values. Mobile: use Expo `app.config.ts` with EAS environment variables, Xcode build configurations or Android product flavors.
- [ ] Load the prod API base URL, auth redirect URLs and deep-link domain from config. Search the codebase for `localhost`, `127.0.0.1`, `10.0.2.2` and ngrok URLs, and remove any that aren't behind a dev-only flag.

**Secrets**

- [ ] Split keys into two lists. Safe to ship in the app: publishable or anon keys and public analytics keys. Server-only: service-role keys, Stripe secret keys, OpenAI or Anthropic keys, webhook secrets.
- [ ] Make sure no server-only key is in the app bundle or the web bundle. Remember that `NEXT_PUBLIC_`, `VITE_`, `EXPO_PUBLIC_` and `REACT_APP_` variables become public.
- [ ] Move every call that needs a secret key behind your backend or a serverless function.
- [ ] Add `.env*` (except `.env.example`) to `.gitignore`. Run `gitleaks detect` on the full git history. If anything is found, rotate that key. Deleting the commit doesn't make the key safe again.
- [ ] Add a gitleaks pre-commit hook and a gitleaks GitHub Action so it can't happen again.
- [ ] Store production secrets only in your host's secret manager: Vercel, EAS or GitHub Actions secrets.

**Versioning**

- [ ] Use semantic versions for users, for example `1.0.0` (iOS `CFBundleShortVersionString`, Android `versionName`).
- [ ] Use a build number that only ever goes up (iOS `CFBundleVersion`, Android `versionCode`). Let CI or EAS auto-increment it. Both stores reject a reused number.
- [ ] Tag every release in git, for example `v1.0.0`, and keep a `CHANGELOG.md`.

**Repo hygiene**

- [ ] Protect the main branch. Do work on branches and merge only after CI passes.
- [ ] Write a one-page README covering how to run dev, how to release, and where each account and key lives (as vault names, never the values).

**Done when:** a fresh clone with `.env.example` filled with dev values runs, a prod build points only at prod services, and gitleaks reports 0 findings.

## Onboarding

Goal: a new user reaches your app's core moment (the "aha") in under 60 seconds, with as few screens, fields and permission prompts as possible before that point.

**Plan it on paper first**

- [ ] Write the aha moment in one sentence, for example "they see their first generated summary". Every onboarding screen must move the user toward it or be cut.
- [ ] List the minimum data you need before that moment. Anything else (profile photo, preferences, notifications) waits until after it.
- [ ] Decide when sign-up happens. Usually it's best after the user has tried the app (guest mode or a sample) and before they save their work. Apple Guideline 5.1.1(v) says you can't force account creation for features that don't need an account. **(verify)**

**Screens to build**

- [ ] Splash and launch screen: the logo only, no text. Show it for under 1 second. Configure it natively (iOS LaunchScreen storyboard or Expo splash config; Android 12+ SplashScreen API) so you don't get a white flash.
- [ ] Welcome screen: one-line value proposition, a primary "Get started" button and a secondary "I already have an account" link.
- [ ] Value carousel: 2 to 3 swipeable cards at most. Each has one benefit, one visual and a Skip button. Skip it entirely if the app can explain itself.
- [ ] Personalization questions: 1 to 3 questions that actually change the experience (goal, level, interests). Show a progress bar. Store the answers locally so they survive the sign-up step.
- [ ] Sign-up or sign-in screen (see the next section).
- [ ] First-run state inside the app. Instead of an empty screen, show sample content, a template, or one clear "Create your first X" button.
- [ ] Contextual tips: 1 to 3 coach marks shown the first time a feature is seen, never all at once. Store a "seen" flag per tip.

**Permissions (each prompt is one-shot on iOS)**

- [ ] Ask for each permission at the moment it's needed: camera when they tap Scan, notifications after their first success. Never ask at launch.
- [ ] Show a priming screen before the system prompt. Explain the benefit with Allow and Not now buttons. Trigger the real OS prompt only if they tap Allow, so a "no" doesn't burn your one system prompt.
- [ ] Handle denial. Show what doesn't work and give a button to Settings (`Linking.openSettings()` or `UIApplication.openSettingsURLString`).
- [ ] On iOS, write a specific purpose string in Info.plist for every permission. "Used to scan receipts so you can track expenses" is fine. "Needs camera access" gets rejected.
- [ ] On Android 13+, request `POST_NOTIFICATIONS` at runtime. Notifications are off by default.
- [ ] Request App Tracking Transparency only if you track users across other companies' apps or sites (ad SDKs, Meta or Google ad attribution). If you do, show it before any tracking SDK starts.

**Paywall (if freemium or subscription)**

- [ ] Choose where the paywall appears: right after onboarding (highest conversion, highest drop-off), at a feature gate, or after N uses. Track all three as experiments later.
- [ ] The paywall must show the price, billing period, what the trial converts into and when, plus Restore Purchases, Terms and Privacy links. Apple rejects paywalls without these. **(verify)**
- [ ] Show a visible close button. If you hide or delay it, you risk rejection and angry reviews.

**Behavior and data**

- [ ] Save onboarding progress so killing the app midway resumes at the same step.
- [ ] Make onboarding show only once per install, plus a way to replay it from Settings or Help.
- [ ] Check that a returning user who signs in on a new device skips onboarding and lands in their data.
- [ ] Instrument every step with analytics events (see the analytics section) so you can see where people drop off.

**Done when:** a stranger on a fresh install reaches the aha moment without help in under 60 seconds, denying every permission still leaves a working app, and the onboarding funnel shows up in analytics.

## Sign in and accounts

Use a managed auth provider (Supabase Auth, Firebase Auth, Clerk or Auth0) rather than writing your own password storage. Most sign-in bugs only show up for real users on store builds, so test every method on a TestFlight or Play internal build, not just in dev.

**Choose methods**

- [ ] Pick 2 to 3 methods. A good default is Sign in with Apple, Google, and email (magic link or one-time code, or password).
- [ ] If you offer Google, Facebook or any other third-party login on iOS, also offer a privacy-focused option. Sign in with Apple satisfies Guideline 4.8. **(verify)**
- [ ] Put the Apple button at least as prominent as the others and follow Apple's button design rules.

**Email sign-in**

- [ ] Set up custom SMTP (Resend or Postmark) on your auth provider. Supabase's default sender is heavily rate-limited and only for testing. See the Notifications and email section for SPF, DKIM and DMARC.
- [ ] Brand the email templates: confirm sign-up, magic link or one-time code, password reset and email change. Use your app name and domain, and a plain-text fallback.
- [ ] Prefer a 6-digit code over a magic link on mobile. Links often open in the wrong browser or device. If you use links, make them universal or app links (see Quality).
- [ ] If you use passwords: minimum 8 characters, check against breached passwords if your provider supports it, and show a show/hide toggle. Mark the fields with `textContentType` or `autofillHints` so password managers and passkeys work.
- [ ] Password reset: send a link or code, have it expire within about 1 hour, and sign out other sessions after a reset.
- [ ] Rate-limit sign-up, sign-in and reset by IP and by email. Add CAPTCHA (Turnstile or hCaptcha) on the web sign-up form.

**Google sign-in**

- [ ] In Google Cloud, configure the OAuth consent screen with app name, logo, support email, privacy policy URL and authorized domains.
- [ ] Publish the consent screen from Testing to In production. In Testing mode only listed test users can sign in, and refresh tokens expire after 7 days. Scopes beyond email and profile need Google verification.
- [ ] Create separate OAuth client IDs for Web, iOS (bundle ID) and Android (package name plus SHA-1).
- [ ] On Android, add the SHA-1 for your debug key, your upload key and the Play App Signing key (Play Console → Setup → App signing). A missing Play key is the classic "Google sign-in works in testing, fails once installed from Play" bug.

**Sign in with Apple**

- [ ] Turn on the capability for the App ID. For the web or Android, create a Services ID and a key and set up the return URLs.
- [ ] Apple sends the user's name only on the very first sign-in. Save it then.
- [ ] Handle "Hide My Email" relay addresses (`@privaterelay.appleid.com`). Register your sending domain in Apple's email relay settings, or your emails to those users will bounce.
- [ ] When a user deletes their account, revoke their Apple token through Apple's REST API. **(verify)**

**Redirects and sessions**

- [ ] List every redirect URL in your auth provider: the prod web domain, the app scheme (`myapp://auth/callback`) and the universal link. Remove `localhost` entries from the prod project.
- [ ] Store tokens in secure storage (Keychain or Android Keystore through `expo-secure-store` or `react-native-keychain`), never in AsyncStorage or plain prefs.
- [ ] Refresh sessions silently. Test opening the app after 30 days offline, and make sure an expired session lands on sign-in, not a crash or blank screen.
- [ ] Account linking: decide what happens when the same email arrives through Google and through Apple. Merge accounts, or show a clear message.
- [ ] Make sign-out clear local caches, push tokens and analytics identity (`posthog.reset()`).

**Account management (required by stores)**

- [ ] Settings → Account shows the email, sign-in method and Sign out.
- [ ] Account deletion inside the app is required by Apple for any app that lets users create an account. **(verify)** Make it easy to find, confirm it once, then delete or schedule deletion of all personal data. If deletion isn't immediate, tell the user how long it will take.
- [ ] Google Play also requires a web URL where users can request deletion without reinstalling. Add it in Play Console under Data safety. **(verify)**
- [ ] The deletion job also cancels or warns about active subscriptions. Store subscriptions must be cancelled by the user in the store, so link them there. It also deletes stored files and removes the user from analytics and email lists.
- [ ] Offer email change (with re-verification) and a data export if you serve EU users. GDPR gives them a right to a copy of their data.

**Reviewer access**

- [ ] Create a demo account with realistic data, for example `review@yourdomain.com`. Make it skip email or one-time-code verification, or give a fixed code.
- [ ] Don't delete or reset it while a review is pending.

**Done when:** every method works on a store-installed build on a real iPhone and Android phone, a deleted account can't sign back in and its data is gone, and no prod redirect points at localhost.

## Backend, database and data security

Assume every client-side key is public and every request can be forged. The database itself must refuse anything a user shouldn't see or change.

**Access rules**

- [ ] Supabase: turn on Row Level Security on every table in the exposed schema, and write explicit `select`, `insert`, `update` and `delete` policies tied to `auth.uid()`. A table with RLS off is readable by anyone holding your anon key.
- [ ] Supabase: create views `with (security_invoker = true)` so they respect RLS. Review every `security definer` function, because those bypass RLS.
- [ ] Firebase: replace test-mode rules (`allow read, write: if true` or time-limited rules) with rules that check `request.auth.uid`, and validate the field types and sizes on writes.
- [ ] Storage buckets: private by default, with per-user paths (`/{userId}/...`) and signed URLs that expire.
- [ ] Test the rules as an attacker. With a second test account, try to read, update and delete the first account's rows through the raw REST API with curl. Each attempt must fail.
- [ ] Run your platform's advisor: Supabase Security and Performance advisors, or the Firebase rules simulator. Fix every warning before launch.

**API and server code**

- [ ] Validate every input on the server (zod, pydantic or similar). Never trust a price, role or user ID sent by the client.
- [ ] Check authorization in every endpoint, not just authentication: "is this user allowed to touch this record?"
- [ ] Set CORS to your own domains only.
- [ ] Rate-limit public endpoints, for example 60 requests a minute per user and stricter on auth and expensive routes. Upstash Ratelimit, Cloudflare rules or your gateway can do this.
- [ ] Return generic error messages to clients and log the details server-side. Never return stack traces.
- [ ] Keep dependencies patched. Run `npm audit` or `pip-audit` and turn on Dependabot or Renovate.
- [ ] Add security headers on the web: HTTPS only, HSTS, a sensible Content-Security-Policy, `X-Content-Type-Options` and `frame-ancestors`.

**AI and pay-per-use features (stop a stranger running up your bill)**

- [ ] Call AI providers only from your server, never with a key inside the app.
- [ ] Require sign-in for AI features, and set per-user quotas: requests a day and tokens a month, enforced in your database.
- [ ] Cap `max_tokens` on every call and limit input length.
- [ ] Set hard monthly spend limits in the provider dashboards (OpenAI, Anthropic, Google), plus alerts at 50% and 80%.
- [ ] Make the app behave gracefully when a quota or limit is hit: a clear message, not a crash.
- [ ] Put the same caps and alerts on maps, SMS (Twilio), email and storage egress.
- [ ] If you send personal data to a third-party AI, disclose it in the privacy policy and ask the user's permission in the app before the first send. Apple added explicit rules for this in 2025. **(verify)**

**Hosting and plan limits**

- [ ] Check that your hosting plan allows commercial use. Vercel's Hobby plan is non-commercial only. **(verify)**
- [ ] Know your free-tier sleep rules. Supabase pauses free projects after about 7 days without activity, and some hosts sleep idle servers so the first request is slow. Upgrade the prod project, or accept and monitor the risk.
- [ ] Check connection limits. Use the connection pooler (Supabase Supavisor, PgBouncer) for serverless functions.
- [ ] Add indexes on every column you filter or join on. Run `EXPLAIN ANALYZE` on the slowest 5 queries.

**Backups and recovery**

- [ ] Turn on automated daily backups. Supabase Pro includes them, and point-in-time recovery is an add-on. On Firebase, schedule Firestore exports.
- [ ] Also keep an independent copy: a nightly `pg_dump` or export to a separate cloud bucket you control, with a 30-day retention policy.
- [ ] Restore a backup once, into a scratch project, and confirm the app works against it. Write down the steps and how long it took.
- [ ] Back up user-uploaded files too, or accept and document that risk.
- [ ] Write a one-page incident plan: who gets alerted, how to roll back a deploy, how to restore data, how to rotate a leaked key.

**Done when:** a second test account can't read or change the first account's data through the raw API, AI and SMS spend has hard caps, and you've restored a backup successfully at least once.

## Payments and monetization

The rule that decides everything here: digital content or features used inside an iOS or Android app must be sold through the store's in-app purchase. Physical goods and real-world services (rides, deliveries, bookings) use Stripe or another processor. **(verify)** Since 2025, US App Store apps may also link out to web checkout, and the EU has its own alternatives. Check the current rules for each storefront before you rely on them.

**Choose the model and tools**

- [ ] Pick a model: free, paid upfront, freemium with one-time unlocks, subscription, or ads. For most indie apps, subscription plus a free trial earns the most.
- [ ] Use RevenueCat (or Adapty or Superwall) on top of StoreKit and Google Play Billing. It handles receipt validation, entitlements across platforms, webhooks and paywall experiments, and saves weeks of work.
- [ ] Use Stripe Checkout or Stripe Billing on the web. Link a Stripe customer to the same user ID so entitlements are shared across web and app.

**Store products**

- [ ] App Store Connect: create the in-app purchases or a subscription group with clear names, for example "Pro Monthly" and "Pro Yearly". Use the same price points in every tier.
- [ ] Add a review screenshot and description for each in-app purchase. Submit the in-app purchases with the first app version that uses them, or review fails.
- [ ] Play Console: create subscriptions with base plans and offers. Product IDs can never be reused, so pick a scheme like `pro_monthly_v1`.
- [ ] Set up free trials and introductory offers, and decide what happens when a trial ends.
- [ ] Make sure the Paid Apps agreement (Apple) and merchant account (Google) are active. Products won't load until they are.

**In-app implementation**

- [ ] Gate features on an entitlement ("pro"), never on a product ID. That way you can change prices and products later without touching the code.
- [ ] Check the entitlement at launch, on resume and after purchase. Cache it for offline use.
- [ ] Add a Restore Purchases button on the paywall and in Settings. Apple requires it.
- [ ] Handle every outcome: success, user cancelled, pending (parental approval, slow cards), already owned, network error, and product not loaded.
- [ ] Show localized prices from the store, never hard-coded "$4.99".
- [ ] Add a "Manage subscription" link that opens the store's subscription page.

**Server side and webhooks**

- [ ] Make the server the source of truth. Receive RevenueCat webhooks, App Store Server Notifications V2 and Google Real-time Developer Notifications, and update the user's entitlement in your database.
- [ ] Stripe: create a live-mode webhook endpoint separate from the test one. Verify the signature with the live signing secret and handle `checkout.session.completed`, `customer.subscription.updated` and `deleted`, and `invoice.payment_failed`.
- [ ] Make webhook handlers idempotent by storing event IDs, so retries don't double-grant.
- [ ] Handle refunds and chargebacks by revoking access.

**Testing**

- [ ] Test buy, restore, cancel, renew and expiry in StoreKit sandbox or TestFlight. Sandbox renews monthly subscriptions every few minutes.
- [ ] Add license-tester accounts in Play Console and test the same flows with Play test cards.
- [ ] Test Stripe with test cards, including `4000 0000 0000 0341` (decline after attach) and 3-D Secure cards. Then make one real low-value live purchase and refund it.

**Money admin**

- [ ] Turn on Stripe Tax, or register for sales tax or VAT where required. The app stores collect tax on store sales for you in most regions.
- [ ] Set a statement descriptor in Stripe that users will recognize, to cut down on chargebacks.
- [ ] Write a refund policy and link it from Terms.
- [ ] List every running cost with its free-tier limit and next price step: hosting, database, email, AI, storage, Apple's $99 a year, monitoring. Turn on a budget alert for each one.

**Done when:** a sandbox purchase unlocks pro on both platforms, Restore works on a reinstall, a live-mode webhook updates your database, and every paid service has a budget alert.

## Notifications and email

If emails come from an unauthenticated domain, they go to spam for anyone outside your team, and sign-up silently breaks. Authenticate the domain before launch.

**Transactional email deliverability**

- [ ] Send from a subdomain, for example `mail.yourdomain.com` or `notify.yourdomain.com`, so a reputation problem can't hurt your main inbox.
- [ ] Add the SPF record your provider gives you (one SPF TXT record per domain, with the includes merged).
- [ ] Add the DKIM records (CNAME or TXT) and wait until the provider shows "verified".
- [ ] Add DMARC: start with `v=DMARC1; p=none; rua=mailto:dmarc@yourdomain.com`, then move to `p=quarantine` once reports look clean.
- [ ] Use a real From name and address, for example "AppName <hello@yourdomain.com>", and a Reply-To that a human reads.
- [ ] Send test emails to Gmail, Outlook and iCloud accounts outside your team. Check they land in the inbox and pass SPF, DKIM and DMARC ("Show original" in Gmail).
- [ ] Handle bounces and complaints. Stop sending to hard-bounced addresses, and use your provider's suppression list.
- [ ] Keep transactional email (codes, receipts) separate from marketing email. Marketing needs consent plus an unsubscribe link and a postal address (CAN-SPAM, GDPR).

**Emails to have ready**

- [ ] Verify email or sign-in code.
- [ ] Welcome email with one next action.
- [ ] Password reset or email change.
- [ ] Receipt or subscription confirmation, if you sell on the web. Stripe can send these.
- [ ] Account deletion confirmation.

**Push notifications**

- [ ] iOS: create an APNs Auth Key (.p8) in Apple Developer. One key works for all your apps and doesn't expire. Upload it to your push provider (Expo, Firebase Cloud Messaging or OneSignal).
- [ ] Android: set up Firebase Cloud Messaging, add `google-services.json`, and create notification channels (for example Reminders and Account) with sensible importance levels.
- [ ] Ask for permission after a moment of value, with a priming screen (see Onboarding).
- [ ] Save the push token per device per user on your server. Update it when it changes, and delete it on sign-out.
- [ ] Make tapping a notification deep-link to the relevant screen, including when the app was killed.
- [ ] Add an in-app setting to turn off each notification type.
- [ ] Send in the user's local time zone and cap frequency, for example 1 per day at most. Too many notifications drive uninstalls.
- [ ] Test on a real device with a production build. The simulator and dev builds use different APNs environments.

**Done when:** a sign-up from a fresh Gmail address gets the code in the inbox within 30 seconds, DMARC passes, and a push sent to a killed app opens the right screen.

## Analytics, crash reporting and monitoring

You need three things on day one: product analytics (what users do), crash and error reporting (what breaks), and uptime alerts (when the backend is down). A lean, common stack is PostHog, Sentry and Better Stack or UptimeRobot, and all three have free tiers.

**Product analytics**

- [ ] Pick a tool: PostHog (product analytics, funnels, session replay, feature flags) or Firebase Analytics. For the website, a cookieless tool like Plausible or PostHog with cookieless mode avoids needing a cookie banner. **(verify for your region)**
- [ ] Write a tracking plan before you add code: a short table of event name, when it fires, and its properties. Use `object_action` names, for example `onboarding_step_completed`, `signup_completed`, `paywall_viewed`, `purchase_completed`, `core_action_done`.
- [ ] Track the core funnel: app\_opened → onboarding steps → signup\_completed → first core action (aha) → paywall\_viewed → purchase\_completed.
- [ ] Call `identify(userId)` after sign-in so pre-login and post-login activity join up, and `reset()` on sign-out.
- [ ] Send no personal data in event properties: no emails, names or free-text content. Use your internal user ID.
- [ ] Use separate analytics projects or API keys for dev and prod so testing doesn't pollute the numbers.
- [ ] If session replay is on, mask all text inputs and sensitive screens.
- [ ] Build 4 dashboards: the activation funnel, retention (day 1, 7 and 30 cohorts), revenue (trial starts, conversions, churn, which RevenueCat also covers), and the top error screens.
- [ ] Respect consent where required (EU users, or iOS if you track across apps). Gate SDK start on consent.

**Crash and error reporting**

- [ ] Install Sentry (or Crashlytics) in the app, the web frontend and the backend, with `environment` set to dev or production and `release` set to the app version.
- [ ] Upload source maps (JavaScript) and dSYMs or ProGuard/R8 mapping files (native) in the release pipeline. Without them, stack traces are unreadable.
- [ ] Strip personal data: `sendDefaultPii: false`, and scrub tokens and emails in `beforeSend`.
- [ ] Set alerts for a new issue in production, and for any issue hitting more than 10 users an hour. Send them to email and Slack or Discord.
- [ ] Turn on release health (crash-free sessions). Aim for at least 99.5% crash-free users before you widen a rollout.
- [ ] Add an error boundary or fallback screen so a JavaScript crash shows "Something went wrong, Retry" instead of a white screen.

**Uptime and backend health**

- [ ] Add a `/health` endpoint that checks the database connection and returns 200 only when it's healthy.
- [ ] Monitor the website, `/health`, and the auth endpoint every 1 to 5 minutes from at least 2 regions.
- [ ] Alert by email plus push or SMS to your phone. Test the alert once by taking the health check down.
- [ ] Optionally publish a public status page (Better Stack or Instatus) and link it from your support page.
- [ ] Monitor scheduled jobs (backups, renewals, digests) with heartbeat checks that alert when a job doesn't run.
- [ ] Keep logs searchable with your host's logs or Better Stack Logs or Axiom, with at least 7 days' retention, and no tokens or passwords in log lines.

**Done when:** a test event appears in the prod analytics dashboard from a store build, a forced test crash shows a readable stack trace in Sentry, and stopping `/health` pages your phone within 5 minutes.

## Quality: performance, accessibility, offline, deep links and localization

Reviewers and first users judge the app in its first 2 minutes. Crashes, blank screens and broken links count against you far more than missing features.

**Performance**

- [ ] Cold start under 2 seconds on a mid-range Android phone, for example a 3 to 4 year old Samsung A-series. Defer non-critical SDK setup until after the first screen.
- [ ] Lists stay smooth at 60 fps. Use virtualized lists (FlashList or `ListView.builder`), and don't re-render whole screens on each keystroke.
- [ ] Images are resized and cached, served as WebP or AVIF from a CDN.
- [ ] App size: check the download size in App Store Connect and Play Console. Remove unused assets and fonts, and turn on R8 shrinking on Android.
- [ ] Web: Lighthouse score of 90 or more for performance, accessibility and SEO on the landing page. Largest Contentful Paint under 2.5 seconds.

**States every screen needs**

- [ ] Loading state (skeleton or spinner), empty state (with a next action), error state (with a retry), and success state.
- [ ] Offline: detect it and show a banner. Queue or block writes clearly, and never show a spinner that spins forever. Set every network request to time out after 10 to 15 seconds.
- [ ] Make double-taps on Submit or Buy safe by disabling the button while a request runs.
- [ ] Handle app backgrounding and resume. Long tasks should survive it, and stale data should refresh.

**Accessibility**

- [ ] Every button and icon has an accessibility label. Test with VoiceOver and TalkBack for the onboarding and core flows.
- [ ] Supports Dynamic Type or font scaling up to 200% without cut-off text.
- [ ] Text contrast of at least 4.5:1, and touch targets of at least 44×44 pt on iOS or 48×48 dp on Android.
- [ ] Don't use color alone to show state. Respect Reduce Motion.
- [ ] Supports dark mode, or locks to one mode deliberately with no unreadable combinations.

**Devices and layouts**

- [ ] Test the smallest supported phone (iPhone SE size), the largest (Pro Max), and Android phones with display cutouts, gesture navigation and 3-button navigation.
- [ ] iPad: if the iOS app supports iPad (the default for many frameworks), it must work properly there, because reviewers test it. Otherwise set the app to iPhone only. Rotation must not break layouts. **(verify)**
- [ ] Keyboard never covers inputs. Use keyboard-avoiding views, and make Return move to the next field.
- [ ] Safe areas respected: nothing hidden under the notch, Dynamic Island or home indicator.

**Deep links**

- [ ] iOS universal links: host `/.well-known/apple-app-site-association` (JSON with no file extension, served over HTTPS) and add the Associated Domains entitlement `applinks:yourdomain.com`.
- [ ] Android app links: host `/.well-known/assetlinks.json` with your package name and the SHA-256 of the Play App Signing key, and set `autoVerify="true"` on the intent filter.
- [ ] Test links from email, Messages, Notes and a browser, with the app installed and not installed. Not installed should open the web page or the store.
- [ ] Auth callbacks, password reset, invite links and notification taps all route to the right screen.

**Localization (even if English-only at launch)**

- [ ] Put all user-facing strings in a strings file. Use locale-aware date, number and currency formatting.
- [ ] Make layouts tolerate 30% longer text. If you'll support Arabic or Hebrew later, avoid hard-coded left and right.
- [ ] Decide your launch countries and languages. Each store listing language means translated text and screenshots.

**App behavior**

- [ ] Add a force-update check: the server returns a minimum supported version, and older apps show an "Update required" screen with a store link. You'll need it the first time you ship a breaking backend change.
- [ ] Add a remote kill switch or feature flags for risky features (PostHog flags or Firebase Remote Config).
- [ ] Ask for a store rating through the native prompt (`SKStoreReviewController` or Play In-App Review), only after a success moment, at most 3 times a year.
- [ ] Settings screen: account, notifications, Restore Purchases, privacy policy, terms, contact support, app version and build number.

**Done when:** the core flow works on the smallest and largest phones, offline and with VoiceOver, every deep link opens the right screen from a cold start, and the force-update screen appears when you raise the minimum version.

## Testing and beta

Start the beta at T-4 weeks. A Google Play personal account can't even request production access until its closed test has run with 12 or more opted-in testers for 14 days in a row. **(verify)**

**Automated tests (minimum useful set)**

- [ ] Unit tests for money and permission logic: pricing, entitlement checks, quota counting.
- [ ] Tests for your database rules or RLS policies: one user can't read another's data. Supabase can test policies with pgTAP. Firebase has the rules emulator.
- [ ] 3 to 5 end-to-end smoke tests of the critical path: launch → onboarding → sign up → core action → paywall. Use Maestro or Detox for mobile and Playwright for the web.
- [ ] Run all tests in CI on every pull request, and block merging when they fail.

**iOS beta (TestFlight)**

- [ ] Upload a build. Internal testers (up to 100 members of your App Store Connect team) get it without review.
- [ ] For external testers (up to 10,000), create a group, fill in Test Information (what to test, feedback email, privacy policy URL, and sign-in details if needed), and submit for the first Beta App Review. It usually takes under a day.
- [ ] Turn on a public TestFlight link if you want to recruit testers on social media.
- [ ] Read crash reports and screenshot feedback in App Store Connect → TestFlight.

**Android beta**

- [ ] Internal testing track: up to 100 testers by email, available within minutes. Use it for your own team.
- [ ] Closed testing track: create an email list or Google Group of 12 or more real testers (aim for 20 to allow for dropouts). Share the opt-in link and make sure each tester actually opts in and installs the app.
- [ ] Keep those testers opted in for 14 continuous days. Ship 1 or 2 updates during the test and collect feedback, because Google's production-access form asks what you learned and changed.
- [ ] After 14 days, apply for production access in Play Console (Dashboard). Answer the questions specifically. Approval usually takes about 7 days. **(verify)**
- [ ] Review the pre-launch report (automatic robo-tests on real devices) for crashes, accessibility and security warnings.

**Manual QA script (run before every store submission)**

- [ ] Fresh install → complete onboarding → sign up with each method.
- [ ] Sign out → sign in on a second device and check the data is there.
- [ ] Deny every permission and check the app still works. Then grant them from Settings.
- [ ] Buy, restore and cancel in sandbox (see Payments).
- [ ] Airplane mode in the middle of the core action, then reconnect.
- [ ] Kill the app during onboarding and during a purchase, then reopen.
- [ ] Open from a push notification and from a deep link while the app is killed.
- [ ] Biggest font size, dark mode, and one screen-reader pass.
- [ ] Delete the account and check you can't sign back in.
- [ ] Install over the previous version (upgrade path) and check data and session survive.

**Feedback loop**

- [ ] Give testers one place to report issues: TestFlight feedback, a short form, or a Discord channel.
- [ ] Triage weekly into Must fix before launch, Fix after launch, and Won't fix.

**Done when:** CI is green, 12 or more Play testers have been opted in for 14 days and production access is granted, and the manual QA script passes on one iPhone and one Android phone with a release build.

## Legal and privacy

Your privacy policy, Apple's privacy labels, Google's Data safety form and the privacy manifest must all describe the same data, including what your SDKs collect. A mismatch is a common rejection reason. This section is a checklist, not legal advice. Get a lawyer if you handle health, finance or children's data.

**Build a data inventory first (one table, used for everything below)**

- [ ] List every piece of data the app or its SDKs collect: email, name, user ID, device ID, purchase history, usage events, crash logs, location, photos, contacts, and content sent to AI.
- [ ] For each, record why it's collected (app functionality, analytics, ads), whether it's linked to the user, whether it's used for tracking, who receives it (Supabase, PostHog, Sentry, RevenueCat, OpenAI and so on), and how long you keep it.
- [ ] Read each SDK's privacy page or manifest. Analytics, crash and ad SDKs collect device and usage data even if your own code doesn't.

**Documents**

- [ ] Privacy policy covering: who you are, with contact details; what you collect and why; third parties and processors; retention; user rights (access, deletion, export, and opt-out of sale or sharing where that applies); how to delete the account; children's policy; international transfers; and the effective date.
- [ ] Terms of service covering: acceptable use, the user-content licence, subscription billing, renewal and refunds (pointing to store policies), disclaimers, limitation of liability, governing law, and how terms change.
- [ ] For subscription apps on iOS, either link Apple's standard licence agreement (EULA) or provide your own, and link it in the App Store description or EULA field. **(verify)**
- [ ] Host both at stable URLs on your domain, for example `/privacy` and `/terms`, as public web pages anyone can open without signing in. Don't use a PDF or a Google Doc.
- [ ] Link both from the app's Settings, the sign-up screen ("By continuing you agree to..."), the paywall, the website footer and both store listings.
- [ ] Generators like Termly or iubenda, or Claude with the rshankras privacy-policy skill, give you a starting point. Edit the result to match your data inventory exactly.

**Apple**

- [ ] App Store Connect → App Privacy: answer the data-type questions using the inventory, including SDK data. Add the privacy policy URL.
- [ ] Privacy manifest (`PrivacyInfo.xcprivacy`): declare the "required reason" APIs you use (UserDefaults, file timestamps, system boot time, disk space) and your tracking domains. Third-party SDKs must ship their own manifests, so update old SDKs. **(verify)**
- [ ] App Tracking Transparency: needed only if you track across other companies' apps or sites. If you do, add `NSUserTrackingUsageDescription` and don't start tracking before the user allows it.
- [ ] Age rating questionnaire: answer it honestly. Apple updated the age ratings in 2025 (4+, 9+, 13+, 16+, 18+) with new questions about user-generated content, chat and AI. **(verify)**
- [ ] If users can post content others see, you need reporting, blocking and a moderation process, plus a published contact method. That's Guideline 1.2.

**Google**

- [ ] Play Console → App content: privacy policy URL, ads declaration, app access (demo login), content rating (IARC questionnaire), target audience and content, news app status, and health and financial declarations if relevant.
- [ ] Data safety form: collected and shared data types, purposes, encryption in transit, a deletion-request mechanism and its URL.
- [ ] If your target audience includes under-13s, the Families Policy applies, with stricter SDK and ad rules. Avoid this unless you mean it.

**Regional rules**

- [ ] EU and UK (GDPR): have a lawful basis for each use of data, sign processor agreements (DPAs) with your vendors (most have click-through DPAs), get consent for non-essential analytics and marketing, and honor data requests within 30 days.
- [ ] Website cookies: if you use only essential or cookieless analytics, you may not need a banner. Otherwise use a consent banner that blocks scripts until the visitor accepts. **(verify for your region)**
- [ ] California (CCPA/CPRA): add a "Do not sell or share" notice if you use ad tracking. India (DPDP Act): consent and grievance contact requirements apply if you serve Indian users. **(verify)**
- [ ] Keep a record of how and when consent was given.

**Done when:** the privacy policy, Apple App Privacy answers, Google Data safety form and privacy manifest all match the data inventory; `/privacy` and `/terms` load publicly; and both are linked from Settings, sign-up, the paywall and both listings.

## Store listing, screenshots and ASO

Your first 3 screenshots and your icon decide most installs, because many people never scroll or read the description. Treat the screenshots as an ad, not as UI documentation.

**Asset specs (verify in each console before you export)**

| Asset | Apple App Store | Google Play |
| --- | --- | --- |
| App icon | 1024×1024 px PNG, no transparency, no rounded corners (Apple masks it) | 512×512 px 32-bit PNG, up to 1 MB. The adaptive launcher icon is set separately in the app |
| Phone screenshots | 6.9-inch iPhone set required: 1320×2868 or 1290×2796 portrait. 1 to 10 images. Smaller sizes are scaled down from it | 2 to 8 images, each side 320 to 3840 px, aspect ratio at most 2:1. 1080×1920 or 1080×2400 is typical |
| Tablet screenshots | 13-inch iPad set (2064×2752 or 2048×2732) required if the app supports iPad | 7-inch and 10-inch tablet sets, needed for tablet featuring |
| Preview video | Up to 3 app previews per size, 15 to 30 seconds, captured from the app | YouTube URL, 30 seconds to 2 minutes recommended, with ads off |
| Feature graphic | None | 1024×500 px JPG or PNG, required |
| Name | 30 characters | 30 characters |
| Subtitle / short description | Subtitle, 30 characters | Short description, 80 characters |
| Description | 4,000 characters, not indexed for search | 4,000 characters, indexed for search |
| Keywords | Hidden keyword field, 100 characters, comma-separated | No field. Keywords come from the title and descriptions |
| Promo text | 170 characters, changeable without a new version | None |

**Screenshot workflow**

- [ ] Pick the 5 to 6 moments that sell the app: the aha result first, then the main features, and social proof or pricing last.
- [ ] Write one benefit-led caption per screenshot, 3 to 6 words, for example "Turn receipts into budgets", in large type readable at thumbnail size.
- [ ] Capture clean app states with realistic demo data, not lorem ipsum or "Test User". On iOS, set a clean status bar with `xcrun simctl status_bar booted override --time 9:41 --batteryLevel 100`. On Android, use the System UI demo mode.
- [ ] Design the frames in Figma, or with a screenshot tool like AppScreens, Screenshots.pro or Previewed. Device frames are optional, and full-bleed UI often converts better.
- [ ] Keep the first 3 consistent in style, with no store badges, prices you might change, Apple or Google device trademarks misused, or claims like "#1" you can't prove.
- [ ] Optional: automate captures with fastlane `snapshot` (iOS) and `screengrab` (Android) or Maestro, so every new version and language regenerates them.
- [ ] Export at the exact pixel sizes in the table, and check the upload in the console's preview.
- [ ] Localize the captions for each listing language.

**Preview video (optional but valuable)**

- [ ] Record 15 to 30 seconds of real app footage from the simulator or a device (`xcrun simctl io booted recordVideo`, or `adb shell screenrecord`).
- [ ] Show the core value in the first 3 seconds, and make it work without sound by adding captions.
- [ ] Apple accepts only captured in-app footage, with no hands or people around the device. **(verify)**

**Text and keywords (ASO)**

- [ ] Research keywords with AppFigures, Astro or Sensor Tower's free tools, and with App Store search autocomplete. Aim for relevant terms with moderate competition.
- [ ] Name: brand plus a keyword, for example "Lumen: Habit Tracker".
- [ ] Apple subtitle: a second keyword phrase. Apple keyword field: no spaces after commas, no words already in the name, singular forms, no competitor brand names.
- [ ] Description: open with a 2 to 3 line hook, then a feature list, then subscription terms (price, period, auto-renewal, how to cancel), then privacy and terms links.
- [ ] Category: pick a primary and a secondary category where you can realistically rank.
- [ ] Support URL, marketing URL and privacy policy URL all live on your domain.
- [ ] Copyright line, for example "2026 Your Company Ltd". Contact email and phone as required, especially for EU trader status.

**Pricing and availability**

- [ ] Choose countries or regions. Launching worldwide is fine unless you have legal or localization reasons not to.
- [ ] Set prices with the store's price tiers, and check how they look in INR, EUR and GBP.
- [ ] Optionally set up pre-orders (Apple) or pre-registration (Google) to collect interest before launch day.

**Done when:** both consoles show no missing-asset warnings, the screenshots read clearly at thumbnail size on a phone, and the description includes subscription terms plus privacy and terms links.

## Build, signing and release pipeline

A release should be one command or one git tag, so builds come out the same every time. Building by hand on your laptop is how wrong environment files and forgotten build numbers ship.

**Pick the pipeline for your stack**

- [ ] Expo / React Native: EAS Build plus EAS Submit, with `eas.json` profiles for `development`, `preview` and `production`, and `autoIncrement` turned on.
- [ ] Native iOS or Android, or Flutter: fastlane lanes (`beta`, `release`) run in GitHub Actions or Xcode Cloud, or Codemagic for Flutter.
- [ ] Web and backend: git-push deploys on Vercel, Netlify or Cloudflare, with a preview deploy for each pull request and production only from `main`.

**iOS signing**

- [ ] Let EAS or fastlane `match` manage the distribution certificate and provisioning profiles, so you don't depend on certificates that live only on one laptop.
- [ ] Create an App Store Connect API key (Users and Access → Integrations) for CI uploads instead of your Apple ID password. Store it in CI secrets.
- [ ] Build with the Xcode or iOS SDK version Apple currently requires for submissions. **(verify)** Apple raises the minimum every spring.
- [ ] Set export compliance once in Info.plist: `ITSAppUsesNonExemptEncryption = NO` if you only use standard HTTPS. That stops the per-build question.

**Android signing**

- [ ] Use Play App Signing. Google holds the app signing key, and you keep an upload key. Back up the upload keystore and its passwords in your vault. If you lose them, you'll need a support request to reset the key.
- [ ] Build an Android App Bundle (`.aab`), not an APK, for Play.
- [ ] Target the API level Play currently requires (a yearly deadline, usually in August). **(verify)**
- [ ] Turn on R8 minify and shrink for release, and upload the `mapping.txt` file to Play and Sentry.
- [ ] Register the Play App Signing SHA-1 and SHA-256 fingerprints wherever needed: Google sign-in, Firebase, `assetlinks.json`.

**CI pipeline steps (in this order)**

1. Install dependencies from the lockfile (`npm ci`, `pod install`).
2. Lint and type-check.
3. Unit and rules tests.
4. Secret scan (gitleaks).
5. Build with production config. Fail if any required environment variable is missing.
6. Upload symbols and source maps to Sentry with the release name.
7. Upload to TestFlight and the Play internal track.
8. Post the build number and changelog to Slack or Discord.

**Over-the-air updates (Expo, CodePush successors, Shorebird for Flutter)**

- [ ] Use them only for JavaScript or Dart bug fixes, never to add features that change what reviewers approved.
- [ ] Use runtime-version or channel rules so an update never reaches a native binary it's incompatible with.
- [ ] Test every update on the preview channel before production, and have a rollback command ready.

**Release mechanics**

- [ ] Write "What's new" notes for every version in plain user language.
- [ ] iOS: choose manual release (you press Release after approval) for launch so you control the timing. Use phased release (7 days) for updates.
- [ ] Android: use a staged rollout (for example 10% → 50% → 100%), and halt it if crash-free users drop below 99.5%.
- [ ] Deploy backend changes before the app versions that need them, and keep the backend backward-compatible with the previous app version for at least one release cycle.
- [ ] Tag the git commit, and keep a release checklist issue template so each release follows the same steps.

**Done when:** pushing a tag produces signed builds on TestFlight and the Play internal track without manual steps, symbols reach Sentry, and the upload keystore is backed up outside your laptop.

## App Review submission and common rejections

Submit at T-2 weeks and plan on one rejection round. Apple reviews often take about a day. Google can take several days for a new app. Most rejections are checklist misses, not judgments on your idea.

**Apple submission form**

- [ ] Select the build, and fill in the version's What's New (for updates), promo text, description, keywords, support URL and marketing URL.
- [ ] App Review Information: contact name, phone and email, the demo account username and password, and notes that explain anything non-obvious. For example: "Pro features: use the demo account, already subscribed in sandbox", hardware needed, or region-locked content.
- [ ] Attach a short screen recording in the notes if a feature is hard to reach, such as hardware pairing or location-based content.
- [ ] Submit the in-app purchases or subscriptions together with this version.
- [ ] Choose manual release for launch.

**Google submission**

- [ ] App content: every declaration shows a green tick (privacy, ads, app access with login details, content rating, target audience, data safety, government apps, financial and health features).
- [ ] Create the production release from the tested build, add release notes, and pick the rollout percentage.
- [ ] Send changes for review, from the Publishing overview page.

**Rejection reasons to pre-empt (Apple guideline numbers in brackets)**

| Check | What to confirm | Guideline |
| --- | --- | --- |
| Crashes or broken flows | Release build tested on a real device on the current iOS, with no placeholder screens or "coming soon" buttons | 2.1 |
| Reviewer can't sign in | Demo account works, needs no email or code verification, and has data in it | 2.1 |
| Incomplete metadata | Screenshots show the real app, and the description matches the features | 2.3 |
| iPad layout broken | Test on an iPad simulator, or make the app iPhone-only | 2.4.1 / 4.0 |
| Too simple or a web wrapper | The app does something native or useful beyond a website in a frame | 4.2 |
| Copycat or spam | An original name, icon and concept. Not one of many near-identical apps | 4.1 / 4.3 |
| Third-party login without a privacy option | Sign in with Apple, or an equivalent option, is offered | 4.8 |
| Digital goods bought outside in-app purchase | Unlocks go through in-app purchase, or follow the current external link rules | 3.1.1 |
| Unclear subscription terms | Paywall shows price, period, trial terms, Restore, Terms and Privacy | 3.1.2 |
| No in-app account deletion | Deletion is reachable from Settings | 5.1.1(v) |
| Vague permission strings | Every Info.plist purpose string names a specific use | 5.1.1 |
| Privacy labels don't match | App Privacy answers include SDK data | 5.1.1 / 5.1.2 |
| User content with no moderation | Report, block, filtering and a contact method are in place | 1.2 |
| AI data sharing without consent | The user is told and agrees before personal data goes to a third-party AI | 5.1.2 **(verify)** |

**If you're rejected**

- [ ] Read the full message in Resolution Center. It names a guideline and often includes screenshots.
- [ ] Fix every point raised, not just the first. Reply in Resolution Center explaining what changed, then resubmit.
- [ ] If you believe the reviewer misunderstood, reply politely with evidence. You can request a call or appeal to the App Review Board.
- [ ] For a metadata-only rejection, fix the listing. You don't need a new build.
- [ ] Google rejections and policy emails: fix the issue in the Policy status page, then resubmit. Repeated violations can suspend the account, so take them seriously.

**Done when:** both stores show Ready for Sale (Pending Developer Release) or Approved, with the launch release held for you to press go.

## Web presence: landing page, support and links

The stores need a working support URL and privacy URL, and your deep links need your domain. A simple 5-page site covers everything.

**Pages to build**

- [ ] `/` landing page: headline (what it does, for whom), 3 benefit sections with screenshots, App Store and Google Play badges (use the official badge artwork and link rules), social proof once you have it, a short FAQ, and a footer.
- [ ] `/support`: a contact email or form that reaches you, an FAQ (sign-in trouble, restoring purchases, cancelling a subscription, deleting the account), and a response-time promise, for example "within 2 business days".
- [ ] `/privacy` and `/terms` (see Legal).
- [ ] `/delete-account`: steps or a form to request deletion without the app. Google Play asks for this URL.
- [ ] Optional `/press`: icon, screenshots, a one-paragraph description and a founder contact.

**Domain and hosting**

- [ ] Point the apex and `www` at your host. Redirect one to the other, and force HTTPS.
- [ ] Serve `/.well-known/apple-app-site-association` and `/.well-known/assetlinks.json` with the `application/json` content type and no redirects (see Quality).
- [ ] Add Apple's Smart App Banner meta tag (`<meta name="apple-itunes-app" content="app-id=...">`) so iPhone visitors get a native install banner.
- [ ] Set up a 404 page and redirects for any old URLs.

**SEO and sharing**

- [ ] Set a unique `<title>` and meta description on every page.
- [ ] Open Graph and Twitter card tags with a 1200×630 share image, so links look good in WhatsApp, X, LinkedIn and iMessage.
- [ ] A favicon, plus an Apple touch icon (180×180).
- [ ] Generate `sitemap.xml` and `robots.txt`. Verify the site in Google Search Console and submit the sitemap.
- [ ] Add the website URL to both store listings, and the store links to the site.

**Tracking installs from the web**

- [ ] Use Apple campaign links (`?pt=...&ct=...`) and Google Play referrer UTM parameters on store links, so App Store Connect and Play Console show which source drove installs.
- [ ] Use a cookieless analytics tool on the site (see Analytics).

**Done when:** every listing URL loads on mobile, the support email gets a reply from you within a day, both `.well-known` files validate (Apple's AASA validator and Google's Digital Asset Links tester), and link previews show your share image.

## Launch day runbook

Release early on a Tuesday to Thursday in your main market's morning, never on a Friday. Keep the whole day free to watch dashboards and reply to people.

**The day before (T-1)**

- [ ] Both builds are approved and held: Pending Developer Release on iOS, and the production release ready on Play.
- [ ] The backend is on a paid plan that won't sleep. Raise database and serverless limits if you expect a spike.
- [ ] Live payments: Stripe in live mode with the live webhook, RevenueCat production keys, store products approved.
- [ ] Re-check spend caps and alerts on AI, SMS and email.
- [ ] Run the manual QA script one more time against production.
- [ ] Delete test users and test data from production, except the reviewer demo account.
- [ ] Write the launch posts: Product Hunt, X, LinkedIn, Reddit (follow each subreddit's rules), Hacker News Show HN, an email to your waitlist, and relevant communities.
- [ ] Prepare canned replies for support: sign-in trouble, refunds, restoring purchases, a known issue.

**Launch morning (T-0)**

1. Press Release on App Store Connect. The app can take up to 24 hours to appear in every storefront, often 1 to 4 hours.
2. Start the Play production rollout. 100% is fine for a brand-new app with no existing users.
3. Install from both stores on clean devices, then sign up, do the core action and test a real purchase. Refund it afterwards.
4. Check that the store links on your website and posts open the live listings.
5. Publish the launch posts and send the waitlist email.
6. Watch these every hour: Sentry new issues, crash-free rate, analytics signups and funnel, backend CPU and database connections, uptime, payment webhooks, support inbox.
7. Reply to every comment, review and email that day.

**Stop conditions (decide in advance)**

- [ ] Crash-free users below 99%, or a crash in sign-up or payment: halt the Play rollout and ship a fix. An OTA update is fine if it's JavaScript-only. On iOS, request an expedited review for critical fixes.
- [ ] A backend outage: post on the status page and socials, fix or roll back the deploy, and follow the incident plan.
- [ ] Runaway costs: trip the kill switch or feature flag on the expensive feature.

**Done when:** the app installs from both public stores, a real purchase completes end to end, and launch-day errors are triaged.

## After launch: operations

After launch, the work becomes a routine: daily checks for the first two weeks, then a weekly and monthly rhythm. Put these on your calendar as recurring events.

**Daily (first 2 weeks)**

- [ ] Triage new Sentry issues and keep the crash-free rate above 99.5%.
- [ ] Read and reply to new store reviews. Both consoles allow public replies, and a fixed issue plus a reply often earns an updated rating.
- [ ] Answer the support inbox.
- [ ] Glance at signups, activation and spend.

**Weekly**

- [ ] Review the funnel and day-1 and day-7 retention. Pick one drop-off to improve.
- [ ] Ship a small update every 1 to 2 weeks at first, with real fixes and clear What's New notes.
- [ ] Merge dependency update pull requests after CI passes.
- [ ] Check costs against budget for each service.

**Monthly**

- [ ] Restore a backup into a scratch project to prove backups still work.
- [ ] Review the reviewer demo account, test and production keys, and who has access to every console. Remove anyone who no longer needs it.
- [ ] Revisit ASO: keyword rankings, conversion rate from page view to install, and screenshot A/B tests (Apple Product Page Optimization, Google store listing experiments).
- [ ] Run a paywall or pricing experiment, one variable at a time.
- [ ] Make sure the privacy policy and data forms still match the app after any new SDK or feature.

**Yearly and deadline-driven**

- [ ] Renew the Apple Developer membership ($99, auto-renew) and the domain.
- [ ] Raise Android's target API level before Google's yearly deadline, and rebuild with Apple's newly required Xcode and SDK each spring. **(verify the dates each year)**
- [ ] Test every new major iOS and Android beta in June to September, so launch-day OS updates don't break you.
- [ ] Re-answer the age rating and content questionnaires whenever the stores change them.
- [ ] Renew push certificates if you use legacy .p12 certificates instead of a .p8 key, and check Apple Services ID and Sign in with Apple keys.

**Done when:** these checks run on a calendar, not from memory.
