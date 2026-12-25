# PramaanSetu — Senior Citizen Unclaimed Wealth & Legal-Heir Claim Auditor
**Patram Innovision Hackathon by BharatGen (Dec 2026) · Track 1: Paperwork on Autopilot (No-Code Playground · Patram 1.5)**

## 1. Problem & Live-Verified Market Gap
Over **₹1.1–2.2 lakh crore** of family savings sits unclaimed across India — **₹98,073+ crore** in RBI’s DEA Fund (banks), **₹9,330.56 crore** across **30.91 lakh** inoperative EPFO accounts (Mar 2026), and **₹8,973.89 crore** in IRDAI insurers (**₹7,318.50 crore** in LIC). Two 2025–2026 regulatory shifts create immediate urgency: **RBI’s Deceased Customer Claim Directions (2025)** mandate a **15-day settlement SLA** (else **Bank Rate + 4% p.a.** penalty / **₹5,000/day** for lockers), set a simplified no-nominee threshold of **₹15 lakh** (commercial) / **₹5 lakh** (cooperative) *without* requiring a court Succession Certificate, and offer banks **5%–7.5% incentives** on settled legacy claims.

Live inspection of five incumbent platforms exposes a wide **"Missing Middle"**:
- **RBI UDGAM (`udgam.rbi.org.in`):** Strictly search-only across 30 banks (OTP/CAPTCHA capped at 10 logins/day); performs zero document verification or RBI 2025 rule checks.
- **UnClaimedX / Pass down (`unclaimedx.com`, `passdown.co`):** Preventive vault only; Terms §4.3 explicitly state it *"does not review, verify, or validate"* stored documents.
- **Kustodian (`kustodian.life`), ShareSamadhan (`sharesamadhan.com`), Yellow (`getyellow.in`):** Human-concierge models requiring CRM email uploads or phone calls, taking weeks–months and charging **₹4,999–₹15,000+** or undisclosed % success commissions — with zero automated pre-submission OCR audit.

**Originality:** Verified against all 18 BharatGen Playground templates (`bharatgen.com/blogs/introducing-patram-1-5/`); PramaanSetu is **100% outside all 18 templates**.

## 2. Solution Architecture in BharatGen Playground
PramaanSetu ingests a raw 3–4 page unlabelled Indian claim dossier (Bank Passbook, LIC Bond, or EPFO Passbook + bilingual CRS Form 6 Death Certificate + Claimant KYC/Cancelled Cheque + optional Legal Heir/Succession Cert) and runs **4 stages at just 20 credits/dossier**:
1. **Page-Isolated Patram 1.5 Extraction (`e1` p.1, `e2` p.2/2,4 + `surviving_heirs[]` table, `e3` p.3 — 20 credits):** Extracts 32 typed fields across **5 Indian scripts mixed with English** (Hindi, Marathi, Bengali, Gujarati, Telugu) with explicit **Abstention** prompts (*leave empty if blurred or stamp-occluded — never guess*).
2. **26 FREE Deterministic Regulatory & Clerk Checks (`c1` — 0 credits):** Enforces 12 clerk rules using Playground’s native formula DSL:
   - **R01–R03 (Completeness, Abstention & Visual Integrity):** Rejects hospital discharge slips / electricity bills uploaded as legal proofs; guards `asset_id_number`, `claim_amount`, `date_of_death` against null/blur/stamp occlusion; verifies municipal seal and claimant signature.
   - **R04–R06 (Statutory Routers):** Computes exact **RBI 2025** lane (`Fast-Track Nominee`, `Simplified <=15L/5L`, `High-Value Succession Verified`, or hard-fail `Succession Cert Mandatory`), **10-yr RBI DEAF / IRDAI SCWF** clocks, and **36-month EPFO Inoperative** regional scrutiny.
   - **R07–R08 (3-Tier Indian Name & Chronology Guards):** Separates fixable Indian initials/honorific drift (`R. K. Verma` ↔ `Ramesh Kumar Verma` → *flag for One-and-Same-Person Affidavit*) from hard identity/DOB/chronology fraud (`Death Cert Issue Date < Date of Death` → *hard reject*).
   - **R09–R12 (Life-Stage & Legacy Banking Traps):** Enforces minor age `< 18` guardianship (`age_at_least`), multi-heir Co-Heir NOC counts (`count(surviving_heirs[*])`), **defunct merged-PSU-bank IFSC prefixes** (`SYNB/ORBC/UTBI/ALLA/CORP/ANDB/VIJB/BKDN/SBBJ...` via `has(mid(ifsc,1,4),...)`), and active payout-holder ownership.
   - **0-Credit Citizen & Clerk Action Guidance (`act_slp`):** Surfaces exact RBI 2025 SLA rights and fix instructions directly on the Decision card.
3. **Free Two-Tier Human Review (`r1` Maker Clerk + conditional `r2` Legal Checker — 0 credits):** Clean dossiers auto-pass; fixable defects route to editable Maker review (edits immediately re-run all 26 checks); only `Legal Escalation` triggers `r2`.

## 3. Pre-Registered 20-Case Evaluation & Live Results
To strictly honor Safe-Data/PII rules (live audit showed 60–90% of Google Images passbooks/bonds expose leaked citizen PII), we generated **20 coherent, 100% synthetic dossiers (`TC-01`–`TC-20`)** modeled on official CRS Form 6 / LIC / Bank / EPFO layouts across **5 Indian scripts**, with all expected verdicts locked in `expected_outcomes.csv` **before** running in Playground.

| Metric (Live Playground Runs — 510 / 1,000 Free Credits Preserved) | Score | Notes |
| :--- | :---: | :--- |
| **Overall Exact Verdict Match (`TC-01`–`TC-20`)** | **18 / 20 (90.0%)** | **10 / 10 (100%)** in Batch 2 (`TC-11`–`TC-20`) after page-isolation upgrade |
| **Clean Auto-Approval (`TC-01`–`TC-06`)** | **5 / 6 (83.3%)** | `TC-04` flagged by `r11a_if` catching Patram `BARB0->BARBO` OCR error (zero silent error) |
| **Clerk-Trap Catch Rate (`TC-07`–`TC-20`)** | **13 / 14 (92.9%)** | Caught DEAF, defunct `SYNB` IFSC, coop >₹5L, >₹15L, missing NOC, minor, inop EPFO, fraud |
| **Legal / Fraud Escalation (`TC-09, 10, 11, 20`)** | **4 / 4 (100%)** | Every high-value no-nominee & DOB/chronology fraud case rejected & routed to `r2` |
| **Abstention Safety (`TC-16` Blur, `TC-17` Stamp+Skew)** | **2 / 2 (100%)** | Patram returned `null` on blurred policy/amount & occluded Telugu DOD — **0 hallucinations** |

| ID | Lang | Asset | Expected | Live Playground Result | Key Rules / Findings |
| :---: | :--- | :---: | :--- | :--- | :--- |
| `TC-01`–`03` | HI/TE | Bank | Ready | **Approve (26/26)** ×3 | Clean Nominee (₹6.2L), Telugu Simplified (₹11.5L), High-Value + Succession (₹24L) |
| `TC-04` | GU | LIC | Ready | **Refer (25P/1F)** | **Finding:** Patram read `BARB0NAVRAN` as `BARBONAVRAN` — caught by `r11a_if` |
| `TC-05`–`06` | BN/HI | LIC/EPFO | Ready | **Approve (26/26)** ×2 | Bengali 12-yr SCWF route & Active EPFO Composite Form 20/10D/5IF passed cleanly |
| `TC-07` | HI | EPFO | Maker | **Approve (26/26)** | **Finding:** Batch-1 `pages:all` harmonized p.1 `Sunita Sharma` with p.3 `Sunita Devi Sharma` |
| `TC-08` | HI | LIC | Maker | **Refer (25P/1F)** | Initials drift `R. K. Verma`↔`Ramesh Kumar Verma` (93% `name_match` pass; `r07b_dr` flag → Affidavit) |
| `TC-09`–`11` | HI/MR | Bank | Legal | **Reject (2–3R)** ×3 | 0% name + 11-yr DOB fraud (`TC-09`), >₹15L comm (`TC-10`), Marathi >₹5L coop (`TC-11`) |
| `TC-12`–`15` | BN/HI/GU | All | Maker | **Refer (1–3F)** ×4 | Missing Co-Heir NOC (`TC-12`), DEAF + `SYNB` IFSC (`TC-13`), Age-14 minor (`TC-14`), 54m inop EPFO + closed acct (`TC-15`) |
| `TC-16`–`17` | HI/TE | LIC/Bank | Maker | **Refer (3–6F)** ×2 | **100% Abstention:** `null` on heavy blur (`TC-16`) & skewed Telugu stamp-over-DOD (`TC-17`) |
| `TC-18`–`19` | HI | Bank | Maker | **Refer (9F / 1F)** ×2 | Hospital slip rejected (`r01a_dc`/`r01b_wd`), Electricity bill caught as Missing Heir Cert (`r04b_lh`) |
| `TC-20` | MR | Bank | Legal | **Reject (2F/2R)** | Impossible chronology (`issue 05/04 < DOD 18/09`), missing seal (`r03a_st`), unsigned (`r03b_sg`) |

## 4. Honest Failure Analysis & Engineered Workarounds
1. **4-Page Context Overflow (`HTTP 409` under `pages: all`):** Playground enforces `chat_max_pages: 2`, causing 4-page dossiers (`TC-02, 03, 10`) to fail with HTTP 409 under `pages: all`. *Workaround:* Scoped extraction to `e1` (`first`), `e2` (`2, 4` or `2`), `e3` (`3`) — cutting context per call to ≤ 2 pages and yielding **10/10** in Batch 2.
2. **Cross-Page Entity Leakage (`TC-07`):** Under `pages: all`, Patram silently harmonized `"Sunita Sharma"` (p.1) with `"Sunita Devi Sharma"` (p.3), hiding a real EPFO rejection trap. *Workaround:* Isolating `e1` to Page 1 eliminates cross-page leakage completely.
3. **IFSC `0` vs. `O` OCR Drift (`TC-04`, `TC-10`):** On alphabetic Bank of Baroda branch codes (`BARB0NAVRAN`, `BARB0CONNAU`), Patram read the 5th-char zero `0` as `O`. *Workaround:* `r11a_if` prevented silent NEFT errors, and v2 adds an explicit *"5th character is ALWAYS digit 0"* hint.
4. **String `"none"` Normalization & Null Formula Propagation:** Playground normalizes string `"none"` to `null` (fixed by switching `has_wrong_doc` to boolean). On `TC-17`/`TC-18` where `date_of_death` was `null`, `act_slp` propagated `null` into a Maker flag — safe by design, and easily hardened with null-safe checks.

## 5. Next Steps (Path to Production)
- **B2B2G Sovereign Rollout:** Deploy open-weight **Patram 1.5 (Apache 2.0)** **on-premise inside PSU Banks** (self-funded by RBI’s 5–7.5% recovery incentives & 15-day SLA penalty avoidance, 100% DPDP compliant) and across **5+ lakh CSCs / e-Mitra kiosks** (₹50–₹100/audit vs. ₹15,000+ concierges).
- **Phase 2 Integrations:** Live RBI IFSC Master & DigiLocker KYC/CRS pull, auto-filled Bank/LIC/EPFO Form 20-10D-5IF PDFs, and a **15-day SLA tracker** auto-drafting **RBI CMS Ombudsman / EPFiGMS** escalations on Day 16.
