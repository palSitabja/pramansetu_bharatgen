# PramaanSetu — Senior Citizen Unclaimed Wealth & Legal-Heir Claim Auditor

> **Patram Innovision Hackathon by BharatGen (18–28 Dec 2026) · Track 1: Paperwork on Autopilot (BharatGen Playground · No-Code · Patram 1.5)**

**PramaanSetu** (*Pramaan* = verified proof + *Setu* = bridge) is an end-to-end automated clerical verification workflow built natively inside the **BharatGen Playground** on **Patram 1.5**. It audits messy, multilingual Indian unclaimed-wealth and deceased-claim dossiers (Bank Passbooks, LIC Policy Bonds, EPFO Passbooks, bilingual CRS Form 6 Death Certificates, Claimant KYC, Cancelled Cheques, and Legal Heir / Succession Certificates) **before submission** — preventing weeks-long bank/LIC/EPFO rejection loops across India's **₹1.1–2.2 lakh crore** unclaimed wealth backlog.

- **100% Outside All 18 Built-In Playground Templates** (verified against `bharatgen.com/blogs/introducing-patram-1-5/`)
- **100% Safe Synthetic Data** (zero real citizen PII; 5 Indian scripts mixed with English: Hindi, Marathi, Bengali, Gujarati, Telugu)
- **Frugal Credit Design:** **20 credits / dossier** (all 26 deterministic Check rules + Maker/Legal Review run at **0 credits**)

---

## Live 20-Case Evaluation Summary (BharatGen Playground)

All 20 test cases (`TC-01`–`TC-20`) and expected outcomes were pre-registered in [`test_cases/expected_outcomes.csv`](test_cases/expected_outcomes.csv) **before** running live in BharatGen Playground. All 20 raw Playground execution JSON logs are archived in [`run_results/`](run_results/).

| Metric | Live Result | Highlights |
| :--- | :---: | :--- |
| **Overall Exact Verdict Match** | **18 / 20 (90.0%)** | **10 / 10 (100.0%)** in Batch 2 (`TC-11`–`TC-20`) after page-isolation upgrade |
| **Clean Auto-Approval (`TC-01`–`TC-06`)** | **5 / 6 (83.3%)** | `TC-04` flagged safely by `r11a_if` catching Patram's `BARB0`→`BARBO` IFSC OCR error |
| **Clerk-Trap Catch Rate (`TC-07`–`TC-20`)** | **13 / 14 (92.9%)** | Caught DEAF >10y, defunct `SYNB0001421` IFSC, coop >₹5L, >₹15L, missing NOC, minor, inoperative EPFO, fraud |
| **Legal / Fraud Escalation (`TC-09, 10, 11, 20`)** | **4 / 4 (100.0%)** | Every high-value no-nominee & DOB/chronology fraud dossier rejected and escalated to Legal Checker |
| **Patram 1.5 Abstention Safety (`TC-16`, `TC-17`)** | **2 / 2 (100.0%)** | Clean `null` abstention on heavy blur (`TC-16`) & 4.2°-skewed Telugu stamp-occluded Date of Death (`TC-17`) |
| **Free Credits Remaining** | **510 / 1,000** | Zero wasted runs; 20 credits per dossier |

See the complete case-by-case table in [`test_cases/RESULTS_TABLE.md`](test_cases/RESULTS_TABLE.md).

---

## Repository Structure & Submission Deliverables

| File / Folder | Purpose |
| :--- | :--- |
| [`pramaansetu_playground_export.json`](pramaansetu_playground_export.json) | **Official exported BharatGen Playground v2 workflow JSON** (import via `Import…` in Playground Studio) |
| [`PramaanSetu_2Page_Writeup.pdf`](PramaanSetu_2Page_Writeup.pdf) | **Submission 2-page write-up PDF** (problem, market gap, architecture, 20-case results, honest failures & next steps) |
| [`test_cases/`](test_cases/) | **20 pre-registered multilingual synthetic claim dossiers** (`TC-01`–`TC-20`, 3–4 pages each) + `expected_outcomes.csv` + `RESULTS_TABLE.md` |
| [`run_results/`](run_results/) | **20 raw BharatGen Playground run-result JSONs** (`TC-01_result.json`–`TC-20_result.json`) for full auditability |
| [`generate_test_cases.py`](generate_test_cases.py) | Reproducible generator script for all 20 synthetic multilingual PDFs |
| [`PRAMAANSETU_HACKATHON_SOLUTION.md`](PRAMAANSETU_HACKATHON_SOLUTION.md) | Detailed competitive gap analysis (RBI UDGAM, Kustodian, ShareSamadhan, UnClaimedX, Yellow) & B2B2G rollout spec |
| [`PLAYGROUND_BUILD_GUIDE.md`](PLAYGROUND_BUILD_GUIDE.md) | Block-by-block Playground configuration & deterministic Check rule reference |
| [`DEMO_VIDEO_SCRIPT_3MIN.md`](DEMO_VIDEO_SCRIPT_3MIN.md) | Timestamped ≤3-minute demo video script |

---

## How to Reproduce in BharatGen Playground (3 Steps)

1. Open [BharatGen Playground Vision Studio](https://playground.bharatgen.com/vision/studio/build) and click **`Import…`**.
2. Select [`pramaansetu_playground_export.json`](pramaansetu_playground_export.json).
3. Upload any synthetic PDF from `test_cases/` into block **`d1` (Claim Dossier)** and click **Run**:
   - Use `e2` pages **`2, 4`** for 4-page dossiers (`TC-02`, `TC-03`, `TC-10`, `TC-11`, `TC-12`, `TC-19`) and **`2`** for 3-page dossiers (`TC-01`, `TC-04`–`TC-09`, `TC-13`–`TC-18`, `TC-20`) to stay within Playground's `chat_max_pages: 2` context limit.
   - Inspect all 26 free Check rules (`c1`), computed statutory routes (`RBI 2025`, `DEAF`, `SCWF`, `EPFO`), `citizen_action_guidance`, and Maker/Legal `Review` queues.

---

## Key Regulatory Rules Implemented (`c1` — 0 Credits)

- **RBI 2025 Deceased Customer Claim Directions:** Fast-track nominee route (no Indemnity/Succession Cert), simplified no-nominee thresholds (**≤ ₹15L Commercial / ≤ ₹5L Cooperative** without court Succession Cert), and mandatory **15-day settlement SLA** notice.
- **10-Year RBI DEAF & IRDAI SCWF Clocks + 36-Month EPFO Inoperative Scrutiny** (Composite Forms 20 / 10D / 5IF).
- **3-Tier Indian Name Reconciliation:** Separates fixable initials/honorific drift (`R. K. Verma` ↔ `Ramesh Kumar Verma` → notarized One-and-Same-Person Affidavit) from unrelated-person fraud.
- **Legacy Merged-PSU-Bank IFSC Trap Detector:** Flags defunct pre-merger prefixes (`SYNB`, `ORBC`, `UTBI`, `ALLA`, `CORP`, `ANDB`, `VIJB`, `BKDN`, `SBBJ`, `SBHY`, `SBMY`, `SBPB`, `SBTR`) that pass standard IFSC regexes yet silently bounce NEFT payouts.
- **Abstention & Chronology Fraud Guards:** Catches blurred amounts/policy numbers, stamp-occluded dates, minor nominees (<18 without Guardianship Cert), missing Co-Heir NOCs, wrong documents (hospital slips/utility bills), missing stamps/signatures, and impossible dates (`Issue Date < Date of Death`).
