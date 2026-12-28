# PramaanSetu — Multi-Branch Senior Citizen Unclaimed Wealth & Legal-Heir Claim Auditor

> **Patram Innovision Hackathon by BharatGen (Dec 2026) · Track 1: Paperwork on Autopilot (BharatGen Playground · No-Code · Patram 1.5)**

**PramaanSetu** (*Pramaan* = verified proof + *Setu* = bridge) is a **15-block, multi-branch automated claim-auditing workflow** built natively inside **BharatGen Playground** on **Patram 1.5**. It reads raw, unlabelled Indian unclaimed-wealth and deceased-claim dossiers across **six Indian scripts** (English, Hindi, Marathi, Bengali, Gujarati, and Telugu), dynamically routes each dossier by institution into specialized **Bank**, **LIC**, or **EPFO** regulatory pipelines, runs **30+ free deterministic statutory & arithmetic checks**, escalates via two-tier **Maker–Checker Review**, and generates a **Bilingual (English + Hindi) Citizen & Clerk Action Slip**.

### Key Capabilities
- **Native Multilingual Document Reading:** Accurately parses Devanagari (Hindi/Marathi), Bengali, Gujarati, Telugu, and English passbooks, LIC bonds, CRS death certificates, and KYC mandates with **safe abstention** on blurred scans or stamps obscuring critical dates.
- **Parallel Page-Isolated Extraction:** Splits 3–4 page claim dossiers across dedicated extractors (Page 1 Asset, Page 2 Death Certificate & Heirship, Page 3 Claimant KYC) running up to 3 blocks simultaneously—preventing cross-page entity leakage while cutting latency.
- **Deterministic Indian Statutory Compliance (0 Credits):** Enforces **RBI 2025 Deceased Customer Claim Directions** (Either-or-Survivor fast-track, ₹15L commercial / ₹5L cooperative simplified caps, loan/OD lien deduction, ₹5,000/day Safe Deposit Locker SLA), **IRDAI / Insurance Act** (Section 45 early-claim scrutiny, Section 38 loan assignment locks, accidental-death FIR/Post-Mortem gates, 10-year SCWF clock), and **EPFO Scheme Para 61** (post-marriage nominee invalidation, Aadhaar-UAN seeding, 36-month dormancy).
- **Safe Synthetic Evaluation:** 25 coherent, 100% PII-free synthetic dossiers modeled on official Indian layouts, achieving **25/25 (100.0%)** live accuracy across clean approvals, human-review flags, and hard compliance blocks.

---

## Multi-Branch Architecture (`pramaansetu_playground_export.json`)

1. **`d1` (Document Input):** Raw 3–4 page scanned claim dossier PDF.
2. **`k1` (`Classify` — Page 1):** Routes dynamically into **`bank_passbook`**, **`lic_policy_bond`**, or **`epfo_passbook`** (100% routing accuracy; only the matching institution branch executes).
3. **3 Conditional Institution Branches (`By kind`):**
   - **Branch A — Bank (`e_bank` → `c_bank`):** RBI 2025 Either-or-Survivor fast-track (no Court Succession Certificate even >₹15L), ₹15L Commercial / ₹5L Cooperative simplified thresholds, exact **Net Payable after Active FD Lien/OD** (`claim_amount - lien_amount`), **Safe Deposit Locker ₹5,000/day 15-day SLA flag**, and 10-year **RBI DEAF** dormancy clock.
   - **Branch B — LIC (`e_lic` → `c_lic`):** Insurance Act **Section 38 Housing Loan Assignment Lock**, **Section 45 Early Death Claim (<3 yrs)** scrutiny, **Accidental Death Police FIR / Post-Mortem & DAB Rider check**, exact Net LIC Payable after Policy Loan, and 10-year **IRDAI SCWF** clock.
   - **Branch C — EPFO (`e_epfo` → `c_epfo`):** **EPF Scheme Para 61 Post-Marriage Nominee Invalidation** (marriage voids pre-marriage non-family nominations like Brother in favor of Widow/Children), **Unseeded Aadhaar-UAN offline flag**, 36-month Inoperative scrutiny, and Composite Form 20/10D/5IF routing.
4. **Universal Core (`e1` p.1, `e2` p.2/2,4, `e3` p.3 → `c_core`):** 23 free deterministic checks covering CRS Death Certificate completeness, Patram 1.5 **Native Abstention** on blur/stamp occlusion, 3-tier Indian name-drift vs. fraud matching, DOB/chronology verification, minor age `<18` guardianship, multi-heir Co-Heir NOC counts, **defunct merged-PSU-bank IFSC prefixes** (`SYNB`, `ORBC`, `UTBI`, `ALLA`, `CORP`, `ANDB`, `VIJB`, `BKDN`, `SBBJ`, etc.), and active payout mandates.
5. **Bilingual Action Slip & Two-Tier Review (`x1` `ask` → `r1` Maker → `r2` Legal Checker):** Outputs Net Payable, statutory rights, and an English + Hindi senior-citizen summary, with editable Maker review that re-runs checks live and conditionally escalates complex flags to the Legal Checker.

---

## Live 25-Case Evaluation Scorecard

| Metric | Initial Linear Prototype (20 Cases) | Final Multi-Branch Workflow (25 Cases) |
| :--- | :---: | :---: |
| **Exact Verdict Match** | 18 / 20 (90.0%) | **25 / 25 (100.0%)** *(10/10 on multi-branch re-validation & complex runs)* |
| **Institution Classification (`k1`)** | N/A (single linear path) | **10 / 10 (100.0%)** |
| **Clean Auto-Approval (`TC-01`–`06`, `21`)** | 5 / 6 (83.3%) | **7 / 7 (100.0%)** *(`TC-04` IFSC `0` fixed; `TC-21` ₹22L E/S passed)* |
| **Trap & Complex Legal Catch Rate** | 13 / 14 (92.9%) | **18 / 18 (100.0%)** *(`TC-07` isolated + all 5 complex traps caught)* |
| **Abstention Safety (`TC-16`, `17`)** | 2 / 2 (100.0%) | **2 / 2 (100.0%)** *(zero silent guesses; null-safe Maker guidance)* |
| **Net Payable Arithmetic Accuracy** | N/A | **100%** *(exact ₹22.0L, ₹8.5L, ₹8.0L payouts)* |

---

## Submission Package Contents

| File / Folder | Purpose |
| :--- | :--- |
| [`pramaansetu_playground_export.json`](pramaansetu_playground_export.json) | **Official exported BharatGen Playground workflow JSON** (import via `Import…` in Playground Studio) |
| [`PramaanSetu_2Page_Writeup.pdf`](PramaanSetu_2Page_Writeup.pdf) | **2-page submission write-up PDF** (verified strictly 2 pages) |
| [`PramaanSetu_Demo_Video.mp4`](PramaanSetu_Demo_Video.mp4) | **2m 58s HD live demo video** (problem intro, workflow walkthrough, 3 live Playground runs, and summary) |
| [`test_cases/`](test_cases/) | **25 pre-registered multilingual synthetic dossiers** (`TC-01`–`TC-25`) + `expected_outcomes.csv` + `RESULTS_TABLE.md` |
| [`run_results/`](run_results/) | **30 archived raw Playground run-result JSONs** (`initial_runs/` + `multi_branch_runs/`) |

---

## How to Reproduce in BharatGen Playground (3 Steps)

1. Open [BharatGen Playground Vision Studio](https://playground.bharatgen.com/vision/studio/build) and click **`Import…`**.
2. Select [`pramaansetu_playground_export.json`](pramaansetu_playground_export.json) (verify `k1` has `"Ask in a chat (older way, one kind)"` enabled, `e3` pages = `"3"`, and `e2` pages = `"2, 4"` for 4-page PDFs or `"2"` for 3-page PDFs).
3. Upload any synthetic dossier from [`test_cases/`](test_cases/) into `d1` and click **Run it live** to observe dynamic `Classify` routing, institution-specific legal checks, Net Payable math, Patram Abstention, and the Bilingual Citizen Action Slip.
