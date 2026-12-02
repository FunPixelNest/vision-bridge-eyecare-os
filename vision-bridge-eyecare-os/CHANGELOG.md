# Changelog

All versions are demo builds with fictional data. Android `versionCode` in brackets.

## v1.6 (7) — Sign-in, module logos and Kanban boards
- **Sign-in screen** for staff (demo account `anil` / `Anil@123`), "Keep me signed in", sign out from the sidebar or header. Patients and families can still open Family view from the sign-in screen.
- **Home**: greeting for the signed-in user, today's numbers, a box for every module with its own logo, live count and board progress, and "Assigned to you".
- **Kanban boards**: one board per module (To do → In progress → Review → Done) with drag and drop (mouse, touch handle on phones), arrow buttons, priorities, assignees, due dates, branch, linked patient and tags. Board shortcut on every module page.
- **Module logos**: a colour logo for each module in the sidebar, module boxes, menus and boards.
- **Realistic sample data**: Indian patient, doctor and staff names, 10-digit mobiles, ABHA-format numbers, Bengaluru addresses, generic drug and product names, real-world TPA/payer names. Mobile and ABHA fields now validate real formats.
- Audit log records the signed-in user. Clean white theme by default.
- Storage key moved to `vision-bridge-eyecare-v3`, so sample data reloads once.

## v1.5.1 — Web build
- Installable web app (PWA): web manifest, Vision Bridge icons (standard, maskable, Apple touch), favicon, *Install app* button.
- Offline support via service worker; cache refreshed automatically on every build.
- `web/build-web.mjs` builds `dist/`; deploy configs with security headers for GitHub Pages (Actions workflow), Netlify, Cloudflare Pages, Vercel, Apache / cPanel and nginx / Docker.
- Branded 404 page; demo kept out of search engines.

## v1.5 (6) — Clinical depth, revenue cycle and Vision Bridge branding
- **Brand**: Vision Bridge logo (bridge arch over an eye), wordmark and "Nothing but the best" tagline across sidebar, header, Family view, TV display and printed letterhead.
- **Clinical workspace**: structured per-eye examination — UCVA / BCVA / near, refraction (SPH / CYL / AXIS / ADD), IOP with method, anterior and posterior segment, ICD-10 diagnosis with laterality, plan, medicines, previous visits and IOP trend chart.
- **Prescription print**: bilingual English / Hindi spectacle and medicine prescription on letterhead; *Send to optical lab*.
- **Counselling desk**: auto-created from "Surgery advised"; package master and comparison; decision / reason / call-back; book surgery with IOL reservation; conversion metrics.
- **IOL & implant stock**: serial / lot / expiry, owned vs consignment, reserved → implanted at checklist sign-out (traceability).
- **Insurance & TPA**: claim lifecycle with document checklist, validation rules and ageing buckets.
- **Optical lab jobs**: Ordered → At lab → Quality check → Ready for pickup → Delivered; shown on Family view.
- **GST**: configurable rate table by tax class; rate frozen on each invoice line (replaces the fixed 18%).
- **ERPNext bridge**: migration pack export mapped to 16 doctypes; connection settings and test.

## v1.4 (5) — Family view, feedback and recognition
- Patient / attendant role with UHID + mobile verification; live visit and surgery timelines; bills and upcoming appointments; feedback with staff thanks; concerns create NABH complaints automatically.
- OT *Family update* stages with safety rule (no "Recovery" before completion).
- Feedback analytics (rating, NPS, touchpoints), recognition leaderboard (non-revenue points), badges, suggested branch stars, awards and staff directory.
- Patient satisfaction and NPS added to NABH indicators.

## v1.3 (4) — Marketing attribution
- Source channel, campaign, promo code, referring patient / doctor and marketing consent captured at registration.
- Campaigns with spend, offer cost and ROI; leads funnel with lead → patient conversion; referral leaderboards.

## v1.2 (3) — NABH quality
- NABH module: indicators by chapter, incidents with RCA / CAPA rules, hand hygiene, sterilisation log, post-op infection surveillance, consent register, equipment / licences, complaints, training.
- WHO surgical safety checklist and consent gate before OT completion; IOL lot capture.
- Quality manager role.

## v1.1 (2) — Redesign
- New design system: neutral surfaces with a single teal brand colour, semantic status colours, SVG icons, dark mode.
- Phone layout: slim app bar, bottom navigation, card lists instead of tables, floating action button, bottom-sheet forms.

## v1.0 (1) — First working demo
- Roles and branch scoping, patients, appointments, token queue, basic clinical notes, OT booking, pharmacy and optical stock, billing, finance and audit log.
