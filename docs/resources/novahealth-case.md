# NovaHealth: fictional privacy audit dossier

**All organizations, records and people below are invented.** Do not enter real personal data in the templates. This is an educational scenario rather than a representation of any actual business or legal determination.

## Background

NovaHealth is a fictional digital-health appointment and symptom-logging platform established in France. It plans services aimed at consumers in California and China. It is not yet established whether its future California activities meet CCPA coverage thresholds; its regulated healthcare status, covered entities, legal obligations and local healthcare laws are unresolved. Assume these require separate jurisdiction-specific analysis.

Operations include registration, appointment scheduling, symptom logs, customer service, analytics and optional newsletter. It plans an AI feature to suggest appointment categories. Staff currently make the actual appointment decisions, but management is exploring automated eligibility decisions. Some customers are minors; age ranges, age verification, geographic locations and guardian workflows are not documented.

## Evidence A: draft data inventory

| Process | Example fields | Purpose stated by team | Storage / sharing |
|---|---|---|---|
| Registration | Account ID, name, email, country, age range | Sign in | App database, hosting processor |
| Appointment | Appointment ID, chosen clinic, schedule | Scheduling | Clinic, vendor hosting |
| Symptom log | Account ID, notes about symptoms, dates | User health journal | Restricted database |
| Support | Ticket ID, email, message text | Help resolve issues | Support team |
| Newsletter | Email, optional interest categories | Updates | Mailing vendor |
| Analytics | Page category, time block, device identifier | Product improvement | Analytics team |
| AI pilot | Candidate input includes symptoms and appointment history | Rank possible appointment types | Internal pilot; access not finalized |

The team has no complete retention schedule. The cloud hosting location is unclear and a vendor mentions potential access from another country. The vendor contract exists but subprocessor locations and incident-assistance provisions have not been reviewed by the team.

## Evidence B: excerpt from fictional signup design

- Full name and email are required.
- Precise location and birth date are requested by default, even for ordinary browsing.
- Newsletter and an optional third-party advertising preference are bundled into a single preselected toggle.
- The draft notice states that information may be used to "improve the service and for future business needs" without explaining specific purposes, grounds, recipients or retention.
- The privacy settings page is not yet keyboard-tested. The unsubscribe link is hard to find.

## Evidence C: incident report

A marketing employee reports that a bulk update intended for customers exposed a list of fictional customer contact addresses through the CC header. No medical information is believed included, but this has not been verified. The employee reports the error promptly. The time of controller awareness, distribution count, recipients, potential forwarding, containment, and any further disclosure are not yet established. The privacy team must preserve an accurate record, assess risks to rights and freedoms, decide notification thresholds and deadlines, and improve the workflow. Do not assume that a breach always or never requires authority or individual notification.

## Evidence D: rights request queue

| Ticket | Fictional request | Questions for the privacy officer |
|---|---|---|
| R-001 | "Show me the personal data you hold and how it is used." | Scope, identity verification, search, timing, others' rights |
| R-002 | "My email address is wrong. Correct it." | Verification and recipient notification |
| R-003 | "Stop using my information for direct marketing." | Applicable objection/opt-out duties |
| R-004 | "Delete everything now." | Conditions, exceptions, retention and notice |
| R-005 | "Send eligible account data to another service." | Portability conditions and secure delivery |

## Evidence E: AI pilot

The pilot currently proposes suggestions for appointment categories. Its team has not documented whether symptoms, age ranges, or past histories are required; where training data came from; whether an Article 9 condition applies; or how quality and potentially different effects across groups will be evaluated. If the pilot later determines eligibility automatically, there may be significant effects for individuals. The team should analyze whether human review is meaningful, whether Article 22 applies, and whether additional law, DPIA, fairness review or prior consultation is required.

## Assignment

Produce the eleven downloadable CSV templates as a privacy portfolio. Add written narratives for the notice, DPIA, incident report and decision logic when appropriate. For every conclusion, distinguish a documented fact from an assumption, cite relevant law or current regulator guidance, identify gaps, and justify controls. Do not imply legal compliance where facts are unresolved.

Suggested workflow: inventory → classification → processing lawful grounds → rights and notice → ROPA → DPIA and AI review → breach response → international comparison → remediation roadmap. Use the course's rubric to self-assess accuracy, completeness, reasoning and feasibility.
