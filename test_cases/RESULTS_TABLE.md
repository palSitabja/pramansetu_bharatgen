# PramaanSetu — Live 20-Case BharatGen Playground Evaluation Results

> **Pre-Registration & Safe-Data Compliance:** All 20 synthetic dossiers (`TC-01`–`TC-20`) and expected outcomes were pre-registered before live execution. Official workflow export: `pramaansetu_playground_export.json`. All 20 live Playground run logs archived in `run_results/`.

## Quantitative Scorecard (Live Playground Runs — 510 / 1,000 Free Credits Preserved)
- **Overall Exact Verdict Match:** **18 / 20 (90.0%)** across all 20 cases (**10 / 10 = 100.0%** in Batch 2 after page-isolation upgrade)
- **Clean Packet Auto-Approval Rate (`TC-01`–`TC-06`):** **5 / 6 (83.3%)** (`TC-04` flagged due to Patram `0->O` IFSC misread caught safely by `r11a_if` — zero silent payout errors)
- **Clerk-Trap Catch Rate (`TC-07`–`TC-20`):** **13 / 14 (92.9%)** (**100%** on all 10 Batch-2 traps `TC-11`–`TC-20`)
- **Legal / Fraud Escalation Precision & Recall (`TC-09`, `TC-10`, `TC-11`, `TC-20`):** **4 / 4 (100%)**
- **Abstention Safety Rate (`TC-16`, `TC-17`):** **2 / 2 (100%)** — zero silent guessing on heavy blur or Telugu stamp-occluded dates
- **Cost per Dossier:** **20 credits** (`e1`: 5, `e2`: 5+5, `e3`: 5; **all 26 Check rules + Maker/Legal Review = 0 credits**)

| ID | Script Mix | Asset | Expected Verdict | Actual Verdict (P/F/R) | Triggered Rules | Match | Notes / Honest Findings |
| :---: | :--- | :---: | :--- | :--- | :--- | :---: | :--- |
| `TC-01` | Hindi + English | BANK | READY TO SUBMIT | **READY TO SUBMIT (26P/0F/0R)** | `NONE` | PASS | Exact match |
| `TC-02` | Telugu + English | BANK | READY TO SUBMIT | **READY TO SUBMIT (26P/0F/0R)** | `NONE` | PASS | Exact match |
| `TC-03` | Hindi + English | BANK | READY TO SUBMIT | **READY TO SUBMIT (26P/0F/0R)** | `NONE` | PASS | Exact match |
| `TC-04` | Gujarati + English | LIC | READY TO SUBMIT | **MAKER REVIEW (25P/1F/0R)** | `r11a_if` | FINDING | Honest Patram OCR quirk: BARB0NAVRAN read as BARBONAVRAN (0->O); caught safely by r11a_if (patched with digit-0 hint in v2). |
| `TC-05` | Bengali + English | LIC | READY TO SUBMIT | **READY TO SUBMIT (26P/0F/0R)** | `NONE` | PASS | Exact match |
| `TC-06` | Hindi + English | EPFO | READY TO SUBMIT | **READY TO SUBMIT (26P/0F/0R)** | `NONE` | PASS | Exact match |
| `TC-07` | Hindi + English | EPFO | MAKER REVIEW | **READY TO SUBMIT (26P/0F/0R)** | `NONE` | FINDING | Honest Batch-1 finding: under pages:all Patram harmonized Page 1 Sunita Sharma with Page 3 Sunita Devi Sharma; fixed via Page-1 isolation in v2. |
| `TC-08` | Hindi + English | LIC | MAKER REVIEW | **MAKER REVIEW (25P/1F/0R)** | `r07b_dr` | PASS | Exact match |
| `TC-09` | Hindi + English | BANK | LEGAL / FRAUD ESCALATION | **LEGAL / FRAUD ESCALATION (22P/1F/3R)** | `r07a_hd, r08a_db, risk_gr, r07b_dr` | PASS | Exact match |
| `TC-10` | Hindi + English | BANK | LEGAL / FRAUD ESCALATION | **LEGAL / FRAUD ESCALATION (23P/1F/2R)** | `r04a_rt, risk_gr, r11a_if` | PASS | Exact match |
| `TC-11` | Marathi + English | BANK | LEGAL / FRAUD ESCALATION | **LEGAL / FRAUD ESCALATION (24P/0F/2R)** | `r04a_rt, risk_gr` | PASS | Exact match |
| `TC-12` | Bengali + English | BANK | MAKER REVIEW | **MAKER REVIEW (25P/1F/0R)** | `r10_noc` | PASS | Exact match |
| `TC-13` | Hindi + English | BANK | MAKER REVIEW | **MAKER REVIEW (25P/1F/0R)** | `r11b_mg` | PASS | Exact match |
| `TC-14` | Gujarati + English | LIC | MAKER REVIEW | **MAKER REVIEW (25P/1F/0R)** | `r09_min` | PASS | Exact match |
| `TC-15` | Hindi + English | EPFO | MAKER REVIEW | **MAKER REVIEW (23P/3F/0R)** | `r05_06, r12a_st, r12b_hl` | PASS | Exact match |
| `TC-16` | Hindi + English | LIC | MAKER REVIEW | **MAKER REVIEW (23P/3F/0R)** | `r02a_id, r02b_am, r02c_bl` | PASS | Patram 1.5 cleanly abstained (null) on blurred policy_no & claim_amount — zero hallucination! |
| `TC-17` | Telugu + English | BANK | MAKER REVIEW | **MAKER REVIEW (20P/6F/0R)** | `r02d_dd, r02e_oc, r08b_ch, r08c_op, risk_gr, act_slp` | PASS | Patram 1.5 cleanly abstained (null) on stamp-occluded Date of Death on 4.2 deg skewed Telugu scan! |
| `TC-18` | Hindi + English | BANK | MAKER REVIEW | **MAKER REVIEW (17P/9F/0R)** | `r01a_dc, r01b_wd, r02d_dd, r03a_st, r08a_db, r08b_ch, r08c_op, risk_gr, act_slp` | PASS | Exact match |
| `TC-19` | Hindi + English | BANK | MAKER REVIEW | **MAKER REVIEW (25P/1F/0R)** | `r04b_lh` | PASS | Caught Missing Legal Heir Cert via r04b_lh (routed to Maker Review); has_wrong_doc returned false on mixed p.2+p.4. |
| `TC-20` | Marathi + English | BANK | LEGAL / FRAUD ESCALATION | **LEGAL / FRAUD ESCALATION (22P/2F/2R)** | `r08b_ch, risk_gr, r03a_st, r03b_sg` | PASS | Exact match |
