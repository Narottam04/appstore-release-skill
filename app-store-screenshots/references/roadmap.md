# Roadmap

Modeled on what agent-first screenshot studios (Moon Jar) offer, mapped to what this skill does today.

| Capability | Moon Jar | This skill now | Next step |
|---|---|---|---|
| Ask in plain English, agent does the work | Yes | Yes (workflow + spec) | — |
| Capture from simulator, web or Mac | Yes, agent drives it | Commands documented | Script `capture.sh` for simctl, adb and Playwright flows |
| Five variations, "more like this" | Yes | Manual (5 spec copies) | `variations.py`: auto-generate 5 looks from the style catalog |
| Learned preferences per product | Yes | `preferences.md` | — |
| Time Machine (version history) | Yes | `v001/`, `v002/` folders + `history.md` | — |
| Library by product | Yes | `screenshots/<app>/` | — |
| Lift, loupe, multi-device | Yes | Lift, loupe, two phones | Mac and browser frames, break-out card, focus blur |
| Painted or photo backgrounds plus finishes | Yes | Gradient, image, blur and grain | Riso, halftone, dither and watercolor via image filters |
| Annotations and redaction | Yes | — | Numbered steps, arrows, blur boxes (for help-center sets) |
| Help-center, changelog and social sets | Yes | — | Extra targets: 1600×900, 1080×1350, 1200×630 |
| Recordings and video cuts | Yes | — | Later: simctl recordVideo plus ffmpeg zooms |
| Inspiration library | Inspiration page | Done: 708 shots in 18 folders (incl. 63 before-after), paged contact sheets, reference-board playbook | Per-folder vibe index; grow via the runbook in `inspiration-library-plan.md` (maintenance only) |

## Separate skill (planned): website-screenshots
Use the same renderer and approach for websites: Playwright captures of key pages at desktop and mobile widths, framed in a browser window or phone, for landing pages, Product Hunt, social and docs. Shares `style-catalog.md` and `preferences.md`. Build after the inspiration library.
