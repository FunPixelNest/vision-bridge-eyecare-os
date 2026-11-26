# Roadmap

## Positioning

Lead with what competitors do not offer — Family view, quality enforced in the workflow, marketing ROI and fair recognition — on top of a proven system of record (ERPNext + Marley Health). Grow into a full hospital system from there.

## Must-have before any real patient data

- [ ] Backend and database (ERPNext / Frappe) — shared data across devices
- [ ] Authentication, server-side roles and branch permissions
- [ ] Encryption in transit and at rest, backups, India-hosted infrastructure
- [ ] DPDP Act 2023: consent records, purpose limitation, data-subject requests, breach process
- [ ] Tamper-evident audit trail (ERPNext version history)
- [ ] Family view over HTTPS with OTP (WhatsApp / SMS) instead of UHID + mobile

## Market-standard features still missing

- [ ] Device integration: auto-refractor, tonometer, OCT, biometry (IOLMaster), perimetry; DICOM / PACS
- [ ] ABDM M1–M3 certification (ABHA creation, linking, health-record sharing)
- [ ] Live insurer / TPA, PM-JAY and NHCX submission; CGHS / ECHS rate cards
- [ ] Real WhatsApp Business / SMS messaging: reminders, recalls, Family view links, glasses-ready alerts
- [ ] Discharge summary and operative notes; printable OPD card
- [ ] Pharmacy: prescription-linked dispensing, Schedule H register
- [ ] Contact lens trials and fitting records
- [ ] Accounting integration (via ERPNext; Tally / Zoho Books export if needed)
- [ ] Payroll and attendance (Frappe HR) feeding recognition

## Nice to have

- [ ] AI scribe for doctors; diabetic retinopathy screening assistance
- [ ] Teleconsultation
- [ ] Offline camp app with later sync
- [ ] Regional languages beyond Hindi for patient-facing prints and Family view

## Suggested sequence

1. ERPNext v16 + Marley Health + India Compliance + Frappe HR on an India-region host.
2. `eyecare_os` Frappe app: ophthalmic exam, OT case, counselling, claims, optical jobs, feedback, kudos doctypes.
3. Point this UI at the Frappe REST API; Family view as a portal page with OTP.
4. WhatsApp integration → ABDM (via Marley or certified partner) → device integration.
