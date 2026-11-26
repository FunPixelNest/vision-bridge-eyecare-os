# ERPNext / Marley Health mapping

Target stack: **ERPNext v16** + **Marley Health** (healthcare app on Frappe) + **India Compliance** (GST) + **Frappe HR**. EyeCare OS becomes the user-facing experience layer; ERPNext is the system of record.

Generate a full export from the app: *Access & demo → ERPNext / Marley Health bridge → Export migration pack*. Fields prefixed `custom_` need Custom Fields in ERPNext.

| EyeCare OS data | ERPNext / Marley doctype | Key fields | Notes |
|---|---|---|---|
| Patients | Patient | first_name, last_name, sex, dob, mobile, custom_uhid, custom_abha, custom_branch, custom_payer_category, custom_source_channel, custom_campaign, custom_marketing_consent | ABHA linking via Marley ABDM (M2 / M3 still in development as of mid-2026) |
| Appointments + token history | Patient Appointment | appointment_date, appointment_time, practitioner, appointment_type, status | Token stages → custom child table or Healthcare Service Unit flow |
| Eye examination | Patient Encounter | encounter_date, practitioner, diagnosis (code, laterality), drug_prescription, custom_eye_exam_od / os (JSON or child doctype) | Recommend a custom **Ophthalmic Exam** doctype linked to the encounter |
| Invoices & receipts | Sales Invoice, Payment Entry | items, item_tax_template, payments, custom_branch | GST via India Compliance; branch as accounting dimension |
| Catalogue (pharmacy, optical) | Item, Batch | item_code, item_group, has_batch_no, gst_hsn_code | Batch / expiry native in ERPNext Stock |
| GST rate table | Item Tax Template | title, gst_rate, custom_hsn_sac | |
| IOL stock | Item (has_serial_no) + Serial No + Batch | serial_no, batch_no, warranty_expiry_date, custom_surgery, custom_patient | Consignment via separate warehouse |
| OT cases, checklist, family updates | Clinical Procedure + custom **OT Case** | procedure, eye, theatre, checklist phases, live stages | |
| Counselling | custom **Counselling Case** | patient, procedure, package, stage, reason, call-back | Packages as Item / Product Bundle |
| Insurance claims | custom **Insurance Claim** (or partner app) | payer, pre-auth no, status, claimed / approved / settled, documents | NHCX / PM-JAY submission needs an integration partner |
| Optical lab jobs | custom **Optical Job** (or Work Order) | rx snapshot, frame, lens spec, status | |
| Leads & campaigns | Lead, Campaign | lead_name, source, campaign_name, status | ERPNext CRM |
| Staff | Employee | employee_name, designation, branch, date_of_joining | Frappe HR |
| Kudos, awards | custom **Kudos**, **Award** (or Employee Appreciation) | | |
| Feedback | custom **Patient Feedback** | rating, nps, touchpoint, staff, comment | |
| Incidents, CAPA | Quality Action / Non Conformance | | ERPNext Quality module |
| Equipment & licences | Asset, Asset Maintenance | | Calibration schedules |
| Training | Training Event / Training Result | | Frappe HR |

## Connecting the app

*Access & demo → Connection settings* stores a site URL and API key / secret in the browser and calls `GET /api/method/frappe.auth.get_logged_user`. For browser access the site must allow the app's origin (`allow_cors` in `site_config.json`). Use a test site and a restricted API user. Two-way sync is the next build step.
