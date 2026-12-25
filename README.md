# PramaanSetu v3 — Multi-Branch Senior Citizen Unclaimed Wealth & Legal-Heir Claim Auditor

> **Patram Innovision Hackathon by BharatGen (18–28 Dec 2026) · Track 1: Paperwork on Autopilot (BharatGen Playground · No-Code · Patram 1.5)**

**PramaanSetu v3** (*Pramaan* = verified proof + *Setu* = bridge) is a **15-block, multi-branch automated clerical audit workflow** built natively inside **BharatGen Playground** on **Patram 1.5**. It reads raw, unlabelled Indian unclaimed-wealth and deceased-claim dossiers across **5 regional scripts mixed with English** (Hindi, Marathi, Bengali, Gujarati, Telugu), dynamically routes each dossier via **`Classify` (`By kind`)** into specialized **Bank**, **LIC**, or **EPFO** regulatory pipelines, runs **30+ FREE deterministic legal & arithmetic checks**, escalates via two-tier **Maker / Legal Review**, and outputs a **Bilingual (English + Hindi) Citizen & Clerk Action Slip** via Playground's `ask` (`useEarlier: true`) block.

- **100% Outside All 18 Built-In Playground Templates** (verified against `bharatgen.com/blogs/introducing-patram-1-5/`)
- **100% Safe Synthetic Data** (zero real citizen PII; official CRS Form 6 / LIC / Bank / EPFO layouts across 25 coherent multi-page dossiers)
- **Measured Iterative Gain:** **18/20 (90.0%)** in v2 baseline → **10/10 (100.0%)** on v3 multi-branch re-validation & 5 complex Indian legal edge cases → **25/25 (100.0%) combined live accuracy!**

---

## Multi-Branch Architecture (`pramaansetu_playground_export.json`)

1. **`d1` (Document Input):** Raw 3–4 page scanned claim dossier PDF.
2. **`k1` (`Classify` — Page 1, 5 cr):** Routes dynamically into **`bank_passbook`**, **`lic_policy_bond`**, or **`epfo_passbook`** (100% routing accuracy across all 10 v3 runs; only the matching institution branch executes).
3. **3 Conditional Institution Branches (`By kind`, 5 cr active + 0 cr Check):**
   - **Branch A — Bank (`e_bank` → `c_bank`):** **RBI 2025 Either-or-Survivor (E/S) Override** (no Court Succession Cert even >₹15L!), ₹15L Commercial / ₹5L Cooperative thresholds, **Net Payable after Active FD Lien/OD** (`claim_amount - lien_amount`), **Safe Deposit Locker ₹5,000/day 15-day SLA penalty**, and 10-yr **RBI DEAF** clock.
   - **Branch B — LIC (`e_lic` → `c_lic`):** **Insurance Act Section 38 Housing Loan Assignment Lock**, **Section 45 Early Death Claim (<3 yrs) Investigation**, **Accidental Death Police FIR / Post-Mortem & DAB Rider Check**, **Net LIC Payable after Policy Loan**, and 10-yr **IRDAI SCWF** clock.
   - **Branch C — EPFO (`e_epfo` → `c_epfo`):** **EPF Scheme Para 61 Post-Marriage Nominee Invalidation** (marriage automatically invalidates pre-marriage non-family nominations like Brother in favor of Widow/Children!), **Unseeded Aadhaar-UAN offline flag**, 36-month Inoperative scrutiny, and Composite Form 20/10D/5IF eligibility.
4. **Universal Core (`e1` p.1, `e2` p.2/2,4, `e3` p.3 → `c_core`, 15 cr + 0 cr Check):** 23 free deterministic rules covering CRS Death Cert completeness, Patram 1.5 **Native Abstention** on blur/stamp occlusion, 3-tier Indian name-drift vs. fraud matching, DOB/chronology fraud, minor age `<18` guardianship, multi-heir Co-Heir NOC counts, **defunct merged-PSU-bank IFSC prefixes** (`SYNB`, `ORBC`, `UTBI`, `ALLA`, `CORP`, `ANDB`, `VIJB`, `BKDN`, `SBBJ`...), and active payout mandates.
5. **Bilingual Action Slip & Two-Tier Review (`x1` `ask` [5 cr] → `r1` Maker [0 cr] → `r2` Legal Checker [0 cr]):** Outputs Net Payable, statutory rights, and an English + Hindi senior-citizen summary, with editable Maker review that re-runs checks live.

---

## Live 25-Case Evaluation Scorecard (v2 Baseline → v3 Upgrade)

| Metric | v2 Baseline (20 Cases) | v3 Upgrade (10 Validated / 25 Combined) |
| :--- | :---: | :---: |
| **Exact Verdict Match** | 18 / 20 (90.0%) | **25 / 25 (100.0%)** *(10/10 on v3 runs!)* |
| **Domain Branch Classification (`k1`)** | N/A (single linear path) | **10 / 10 (100.0%)** |
| **Clean Auto-Approval (`TC-01`–`06`, `21`)** | 5 / 6 (83.3%) | **7 / 7 (100.0%)** *(`TC-04` IFSC `0` fixed; `TC-21` ₹22L E/S passed!)* |
| **Clerk-Trap & Complex Legal Catch Rate** | 13 / 14 (92.9%) | **18 / 18 (100.0%)** *(`TC-07` fixed + all 5 new complex legal traps caught)* |
| **Patram 1.5 Abstention Safety (`TC-16`, `17`)** | 2 / 2 (100.0%) | **2 / 2 (100.0%)** *(null-safe Maker guidance)* |
| **Credits Used / Remaining** | 20 cr/doc (510 left) | **30 cr/doc (180 free credits preserved)** |

See the complete 25-case table in [`test_cases/RESULTS_TABLE.md`](test_cases/RESULTS_TABLE.md) and raw Playground run JSON logs in [`run_results/`](run_results/) and [`run_results/v3/`](run_results/v3/).

---

## Repository Structure

| File / Folder | Purpose |
| :--- | :--- |
| [`pramaansetu_playground_export.json`](pramaansetu_playground_export.json) | **Official exported BharatGen Playground v3 workflow JSON** (import via `Import…` in Playground Studio) |
| [`PramaanSetu_2Page_Writeup.pdf`](PramaanSetu_2Page_Writeup.pdf) | **Submission 2-page write-up PDF** (verified strictly 2 pages) |
| [`test_cases/`](test_cases/) | **25 pre-registered multilingual synthetic claim dossiers** (`TC-01`–`TC-25`) + `expected_outcomes.csv` + `RESULTS_TABLE.md` |
| [`run_results/`](run_results/) | **30 raw Playground run-result JSONs** (20 v2 baseline + 10 v3 validation logs) |
| [`generate_test_cases.py`](generate_test_cases.py) & [`generate_v3_complex_cases.py`](generate_v3_complex_cases.py) | Reproducible synthetic multilingual dossier generators |
| [`PRAMAANSETU_HACKATHON_SOLUTION.md`](PRAMAANSETU_HACKATHON_SOLUTION.md) | Live-verified competitor gap analysis (UDGAM, Kustodian, ShareSamadhan, UnClaimedX, Yellow) & B2B2G GTM |
| [`DEMO_VIDEO_SCRIPT_3MIN.md`](DEMO_VIDEO_SCRIPT_3MIN.md) | Timestamped ≤3-minute demo video script |

---

## How to Reproduce in BharatGen Playground (3 Steps)

1. Open [BharatGen Playground Vision Studio](https://playground.bharatgen.com/vision/studio/build) and click **`Import…`**.
2. Select [`pramaansetu_playground_export.json`](pramaansetu_playground_export.json) (verify `k1` has `"Ask in a chat (older way, one kind)"` enabled, `e3` pages = `"3"`, and `e2` pages = `"2, 4"` for 4-page PDFs or `"2"` for 3-page PDFs).
3. Upload any synthetic dossier from `test_cases/` into `d1` and click **Run** to observe live `Classify` routing, institution-specific legal checks, Net Payable math, Patram Abstention, and the Bilingual Citizen Action Slip!
