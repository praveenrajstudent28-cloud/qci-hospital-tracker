# QCI / NABH Hospital Accreditation Prototype & KPI Dashboard

## Part A — Research & Process Model
- **Constituent Board:** Within the **Quality Council of India (QCI)**, hospital accreditation is handled by **NABH** (*National Accreditation Board for Hospitals & Healthcare Providers*).
- **4 Accreditation Levels:**
  1. **Entry-Level SHCO (HOPE):** <= 50 beds, 2-year stepping-stone certification via the digital HOPE portal.
  2. **Entry-Level HCO (HOPE):** > 50 beds, 2-year stepping-stone certification via HOPE.
  3. **Full SHCO Accreditation:** <= 50 beds, 4-year comprehensive accreditation.
  4. **Full HCO Accreditation (6th Edition):** > 50 beds, 4-year comprehensive accreditation (10 chapters, 639 Objective Elements).
- **What Qualifies a Hospital:**
  - 100% valid statutory licenses (Fire Safety NOC, Bio-Medical Waste, Clinical Establishment, AERB X-Ray).
  - Passing 100% of mandatory **Core** safety elements and >= 80% of **Commitment** elements.
- **Application Lifecycle (Stages 1 to 8):**
  `1. Application (10d)` -> `2. License Check (15d)` -> `3. Pre-Assessment (30d, optional for Full; skipped for HOPE)` -> `4. Final Assessment (30d)` -> `5. NC Gap Closure (90d max cutoff)` -> `6. Committee Review (21d)` -> `7. Accredited` / `8. Rejected`.

## Part B — Stakeholder & KPI Justifications
**Target Stakeholder:** **QCI / NABH Operations Lead (Secretariat)** overseeing daily pipeline movement and bottlenecks.

1. **Active Pipeline:** Shows total live workload currently moving across Stages 1 to 6.
2. **Blocked Applications (NABH vs. Hospital split):** Separates delays caused by applicants (expired Fire NOC, open Core NCs) from internal NABH bottlenecks (assessor shortages, desktop backlog).
3. **SLA Breach Rate (%):** Flags the % of active applications exceeding NABH's official Timeline day limits.
4. **Near 90d NC Cutoff:** Highlights Stage 5 hospitals at 75+ days so coordinators can intervene before mandatory application lapse at 90 days.
5. **Average Cycle Time (Days):** Measures overall turnaround velocity from submission to final decision.

## Tech Stack & How to Run Locally
- **Stack:** Python (`Flask`), `SQLite` (`hospitals.db`), HTML5, CSS3, Vanilla JS, `Chart.js`.
- **Commands:**
  ```bash
  pip install -r requirements.txt
  python database_setup.py
  python app.py
  ```
  Open `http://127.0.0.1:5000` in a browser.