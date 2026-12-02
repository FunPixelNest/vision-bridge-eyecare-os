# Vision Bridge · EyeCare OS

**Nothing but the best.** An eye-hospital operating system that joins the patient journey, clinical care, quality, growth and people in one place — built mobile-first, packaged as a single web page and an Android app.

> ⚠️ **Demo build — fictional data only.** This version stores data in the browser (`localStorage`) and has no server, login or encryption. Do not enter real patient information. See [Roadmap](docs/roadmap.md) for the production path on ERPNext.

<p>
  <img src="docs/screenshots/phone-dashboard.png" width="200" alt="Dashboard on a phone">
  <img src="docs/screenshots/phone-ot.png" width="200" alt="Theatre schedule with safety checks">
  <img src="docs/screenshots/phone-family-login.png" width="200" alt="Family view login">
  <img src="docs/screenshots/phone-family-view.png" width="200" alt="Family view live surgery progress">
</p>

## What makes it different

| | |
|---|---|
| **Family view** | Attendants log in with UHID + mobile and follow their loved one live — visit steps, surgery stages (*In surgery → Recovery → Discharged*), spectacle orders and bills — then leave feedback. |
| **Quality built into the workflow** | A surgery cannot be completed without valid consent and the WHO safety checklist; IOL serial numbers are captured at sign-out; 20+ NABH indicators are calculated live from daily operations. |
| **Marketing ROI** | Every patient is traced from campaign / promo code / referral to consultations, surgery, optical and pharmacy revenue. No referral-fee fields for doctors (prohibited under NMC rules). |
| **Fair recognition** | Points from patient compliments, manager and peer kudos and training compliance — not revenue — so nurses, housekeeping, accounts and front office are recognised equally. |
| **Modern, mobile-first UI** | Bottom navigation, bottom-sheet forms, card lists on phones, sidebar on desktop, dark mode. |

## Modules

| Area | Highlights |
|---|---|
| Dashboard | Day and range filters, appointments, check-ins, OT cases, collections, branch activity |
| Patients | UHID, demo ABHA, payer, family link, duplicate merge, source / campaign / referral, marketing consent |
| Appointments & Token queue | Booking with clash checks, tokens, 10-stage patient flow, SLA timers, TV display |
| Clinical workspace | Structured per-eye exam (vision, refraction, IOP + method, anterior / posterior segment), ICD-10 diagnosis with laterality, plan, medicines, IOP trend, bilingual (English / Hindi) printed prescription |
| Counselling | Surgery advice arrives automatically; package comparison; decision tracking; booking with IOL reservation; conversion rate |
| Surgery / OT | Theatre schedule, consent + WHO checklist gate, family updates, IOL & implant stock with serial-level traceability |
| Pharmacy & Optical | Batch / expiry stock, counter sales, transfers, spectacle lab jobs (Ordered → Delivered) |
| Billing & Finance | Invoices, split payments, configurable GST rate table (rate frozen per line), branch reconciliation |
| Insurance & TPA | Pre-auth → query → approval → claim → settlement / short-paid / rejected, document checklist, ageing |
| Marketing | Campaigns & offers, leads funnel, lead → patient conversion, referral leaderboards, ROI per campaign |
| Feedback & recognition | Ratings and NPS by touchpoint, concerns auto-raise complaints, leaderboard, badges, awards, staff directory |
| NABH quality | Indicators by chapter (6th edition structure), incidents with RCA / CAPA rules, infection control, consents, equipment & licences, complaints, training |
| Family view | Patient / attendant portal (see above) |
| Audit log & Access | Every change logged with role and branch; role / branch permissions editor; ERPNext export & connection test |

<p>
  <img src="docs/screenshots/desktop-dashboard.png" width="49%" alt="Desktop dashboard">
  <img src="docs/screenshots/desktop-eye-exam.png" width="49%" alt="Eye examination">
  <img src="docs/screenshots/desktop-prescription.png" width="49%" alt="Bilingual prescription">
  <img src="docs/screenshots/desktop-counselling.png" width="49%" alt="Counselling desk">
  <img src="docs/screenshots/desktop-nabh.png" width="49%" alt="NABH quality overview">
  <img src="docs/screenshots/desktop-marketing.png" width="49%" alt="Marketing ROI">
  <img src="docs/screenshots/desktop-recognition.png" width="49%" alt="Recognition leaderboard">
</p>

## Quick start

**Browser** — download `index.html` and open it in Chrome or Edge. That's it.

**Web app (installable, works offline)** — `node web/build-web.mjs` creates `dist/`, ready for GitHub Pages, Netlify, Cloudflare Pages, Vercel, cPanel or Docker. On GitHub, set *Settings → Pages → Source: GitHub Actions* and the included workflow deploys every push to `main` at `https://<your-user>.github.io/<repo>/`. Full guide: [web/README.md](web/README.md).

**Try the roles** — open the settings (sliders) icon and switch *Role*: Network admin, Front desk, Clinician, Optometrist, Counsellor, OT nurse, Billing officer, TPA desk, Pharmacy / Optical counter, Branch manager, CMO, CFO, Quality manager, Marketing executive, Auditor, or **Patient / attendant** (Family view — the login screen shows a demo UHID and mobile).

**Reset** — *Access & demo → Reset demo data* restores the sample records.

## Android app

The Android app is a thin WebView wrapper around `index.html`.

- **Download** the signed APK from the [Releases](../../releases) page.
- **Build it yourself** — see [android/README.md](android/README.md) (Android Studio, or the no-SDK repackaging script in [tools/](tools/README.md)).

> Releases are signed with the Vision Bridge demo key. Keep the key out of Git (already in `.gitignore`) — losing it means users must uninstall before installing a new build.

## Project structure

```
index.html                 The whole app: HTML, CSS and JavaScript in one file
android/                   WebView wrapper project (Gradle, Java)
web/                       Web build: PWA manifest, icons, offline worker, host configs, Dockerfile
web/build-web.mjs          Builds dist/ (no dependencies)
tools/build_apk.py         Repackage + v2-sign an APK with an updated index.html
tests/smoke.js             Playwright smoke test: loads every module, fails on JS errors
docs/screenshots/          Images used in this README
docs/erpnext-mapping.md    How the data maps to ERPNext / Marley Health doctypes
docs/roadmap.md            Gaps and the production plan
CHANGELOG.md               Release history
```

## Tech notes

- **Single file app.** The web build only adds a manifest, icons, an offline service worker and host headers. Vanilla JavaScript, CSS custom properties, Poppins / system fonts. No external network calls except the optional ERPNext connection test.
- **State** lives in `localStorage` (`vision-bridge-eyecare-v2`) with versioned migrations; every module seeds fictional sample data on first run.
- **Money** is stored in paise; GST is computed per line from the rate table and frozen on the invoice.
- **Accessibility**: native `<dialog>`, labelled controls, focus rings, keyboard search (Ctrl + K).

Run the smoke test:

```bash
npm i -D playwright && npx playwright install chromium
node tests/smoke.js index.html
```

## Compliance notes

- **NABH** indicators, checklists and targets are configurable demo rules aligned to the Hospital Standards 6th edition chapter structure — verify definitions against the official NABH guidebook. Not medical advice.
- **GST** defaults reflect our reading of the September 2025 rate changes — confirm every rate and HSN / SAC code with your CA.
- **Data protection**: production use requires authentication, encryption, India-hosted storage and DPDP Act 2023 compliance (see roadmap).
- **Brand**: run a trademark search for "Vision Bridge" before public launch.

## Roadmap

ERPNext v16 + Marley Health as the system of record; EyeCare OS as the experience layer. Details in [docs/roadmap.md](docs/roadmap.md) and [docs/erpnext-mapping.md](docs/erpnext-mapping.md).

## License

No license has been chosen yet, so all rights are reserved by the owners. Add a `LICENSE` file before accepting outside contributions or open-sourcing.
