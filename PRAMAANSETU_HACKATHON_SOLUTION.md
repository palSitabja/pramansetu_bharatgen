# PramaanSetu — Complete Hackathon Solution Documentation

**Event:** Patram Innovision Hackathon by BharatGen (18–28 December 2026)  
**Track:** Track 1 — *Paperwork on Autopilot* (BharatGen Playground · No-Code · Patram 1.5)  
**Tagline:** *India’s Sovereign Pre-Submission Document & Regulatory Clerk for Senior Citizen Unclaimed Wealth and Legal-Heir Claims*  
**Status:** Tentative Hackathon Solution & MVP Specification (v1.0)

---

## 1. Executive Summary

Across India, between **₹1.1 lakh crore and ₹2.2 lakh crore** of hard-earned family savings sits locked in dormant bank deposits, unclaimed LIC policies, and inoperative EPFO accounts. Senior citizens and grieving legal heirs are trapped between **search-only government portals** (like RBI UDGAM) and **expensive, slow, human-heavy recovery agencies** (charging ₹4,999–₹15,000+ or undisclosed % commissions over weeks or months).

**PramaanSetu** (*Pramaan* = प्रमाण / verified proof + *Setu* = bridge) is an end-to-end automated clerical workflow built natively inside the **BharatGen Playground** powered by **Patram 1.5**. Given a raw, unlabelled multi-page bundle of legacy Indian documents (old bank passbooks, LIC policy bonds, EPFO slips, municipal death certificates, claimant KYC, payout mandates, and legal-heir certificates), PramaanSetu:
1. **Splits and classifies** every document in the packet,
2. **Extracts** structured fields and runs targeted **visual verification** on stamps, signatures, and blank nominee boxes,
3. **Executes 12 free deterministic regulatory & clerk checks** enforcing **RBI’s 2025 Deceased Customer Claim Directions**, **IRDAI 10-year SCWF rules**, **EPFO 36-month inoperative rules**, **3-tier Indian name-drift vs. fraud detection**, and **legacy merged-PSU-bank IFSC traps**,
4. **Routes intelligently** — approving clean dossiers immediately, isolating fixable defects for 60-second Maker/Clerk review (with safe **Patram 1.5 Abstention** on blurred/illegible scans), and escalating high-risk/fraud/court-bound cases to Legal Checkers, and
5. **Generates a plain-language Citizen & Clerk Action Slip** complete with statutory SLA rights and **auto-drafted, pre-filled Affidavit / Co-Heir NOC text** — all at zero extra credit cost.

**Track 1 Originality Guarantee:** Verified directly against all **18 ready-made templates** published on `bharatgen.com` (`kyc-pack`, `loan-file`, `health-claim`, `discharge-lab`, `contract-review`, `property-title`, `scheme-check`, `notice-action`, `p2p-match`, `vendor-onboarding`, `tax-filing`, `passport-papers`, `rent-agreement`, `salary-offer`, `health-policy-compare`, `vehicle-check`, `scholarship-check`, `pharmacy-bill`). **PramaanSetu is 100% outside all 18 templates.**

---

## 2. Problem Statement

### 2.1 The National Scale of India’s Unclaimed Wealth Crisis (2025–2026 Data)

| Institution / Fund | Unclaimed Volume (2025–2026) | Dormancy Trigger & Statutory Rule |
| :--- | :--- | :--- |
| **RBI DEA Fund (Banks)** | **₹98,073+ crore** *(SBI alone ₹18,600–₹20,040 Cr; PNB ~₹6,500–₹7,500 Cr; Canara/BoB ₹5,000–₹6,800 Cr each)* | Savings/current/FD accounts untouched for **10+ years** transfer to RBI’s Depositor Education & Awareness (DEA) Fund. |
| **EPFO (Inoperative Accounts)** | **₹9,330.56 crore** across **30.91 lakh accounts** *(as of March 2026)* | Accounts with **36+ months** of no contributions/withdrawals become inoperative and require heightened Regional Office scrutiny. |
| **IRDAI / Life & Non-Life Insurers** | **₹8,973.89 crore** *(LIC alone **₹7,318.50 crore**: ₹5,564.55 Cr dues + ₹1,753.95 Cr accrued interest)* | Unclaimed payouts held for **10 continuous years** transfer to the **Senior Citizens’ Welfare Fund (SCWF)**; claimable for **25 years** post-transfer. |
| **Total Across RBI, LIC, EPFO, IEPFA & MFs** | **₹1.1 lakh crore to ₹2.2+ lakh crore** | Multi-agency national *"Aapki Poonji, Aapka Adhikar"* campaign launched to return funds to citizens and legal heirs. |

### 2.2 The Real-World Paperwork Bottleneck (Why Money Stays Stuck)

Even when a senior citizen or grieving family locates a forgotten account or pulls a faded 1998 passbook/LIC bond from a family trunk, **claims repeatedly fail in the "pre-submission black box"**:

1. **Silent Indian Name & Demographic Mismatches:** Decades-old bank/EPFO/LIC records say `"Sunita Sharma"` or `"R. K. Verma"` while modern Aadhaar/PAN says `"Sunita Devi Sharma"` or `"Ramesh Kumar Verma"`. Clerks blindly reject the entire file weeks later instead of flagging a simple notarized *One-and-Same-Person Joint Affidavit* upfront.
2. **Legacy Merged-PSU-Bank IFSC Failures:** Millions of senior passbooks issued before India’s 2017–2020 PSU bank mega-mergers carry defunct IFSC prefixes (`SYNB` Syndicate → Canara, `ORBC`/`UTBI` → PNB, `ALLA` → Indian Bank, `CORP`/`ANDB` → Union Bank, `VIJB`/`BKDN` → Bank of Baroda, `SBBJ`/`SBHY`/`SBMY` → SBI). NEFT claim payouts bounce silently.
3. **Nomination & Succession Confusion:** Families are routinely told by misinformed clerks to obtain a court **Succession Certificate** (costing ₹30,000–₹1,00,000 and 1–2 years in civil court) even when it is legally unnecessary under new RBI regulations—or conversely, they queue for months missing a mandatory Co-Heir NOC or Minor Guardianship Certificate.
4. **Fragmented Institutional Rules:** A single senior leaves behind a bank account, an LIC bond, and an old PF slip—each governed by completely different thresholds, forms (Bank Claim vs. LIC SCWF vs. EPFO Composite Form 20/10D/5IF), and timelines.
5. **Degraded Legacy Paperwork & Digital Exclusion:** Faded thermal/carbon prints, rubber stamps overlapping dates, blank/crossed-out nominee boxes, and worn senior fingerprints make manual portal forms unusable for 70+ citizens.

### 2.3 The Urgent 2025–2026 Regulatory Catalyst

Three recent regulatory changes make **2026 the exact inflection point** for PramaanSetu:
- **RBI (Settlement of Claims in respect of Deceased Customers of Banks) Directions, 2025:**
  - **Simplified No-Nominee Threshold:** Up to **₹15 lakh** for commercial banks (**₹5 lakh** for cooperative banks), banks **cannot** force families to get a court Succession Certificate or Probate—only a standard Claim Form, Death Certificate, KYC, Indemnity Bond, Legal Heir/Affidavit, and Co-Heir NOC are required.
  - **Nominee / Survivorship Fast-Track:** For registered nominees/survivors, banks **cannot** demand an indemnity bond or succession certificate.
  - **Strict 15-Day SLA + Financial Penalties:** Banks must settle complete claims within **15 calendar days** or pay **Bank Rate + 4% p.a.** penalty interest (and **₹5,000/day** for safe-deposit locker delays).
- **RBI Bank Payout Incentive Scheme (Late 2025):** RBI incentivizes banks with **5% to 7.5%** of successfully settled long-pending unclaimed claims—creating an immediate, self-funded B2B budget for PSU banks to deploy automated claim pre-audit tools!
- **DPDP Act & Sovereign Data Privacy:** Banks and families cannot send sensitive identity, death, and financial documents to foreign cloud APIs—making BharatGen’s sovereign, open-weight **Patram 1.5** uniquely qualified.

---

## 3. Current Market Landscape & Live-Verified Gap Analysis

We inspected the live websites, terms of service, workflows, and pricing of the five leading platforms operating in India today:

| Existing Solution | Type & Target User | Current Capabilities | Cost / Friction | Live-Verified Gaps & Limitations |
| :--- | :--- | :--- | :--- | :--- |
| **RBI UDGAM** (`udgam.rbi.org.in`) | Govt Search Portal (Depositors & Heirs) | Centralized **search-only** portal across **30 participating banks** for 10+ yr dormant DEAF deposits. | Free, but OTP + CAPTCHA gated; capped at **10 logins/day × 10 searches**. | Explicitly *"search-only"*: does **not** verify identity/heirship, audit documents, enforce RBI 2025 ₹15L rules, or cover EPFO/LIC/IEPFA. Forces blind offline branch visits. |
| **Kustodian** (`kustodian.life`) | Human-Concierge Recovery + DIY Wills | Authorised human representative for EPF, banks, PPF, IEPF, insurance, and deceased claims; Calendly intake; ₹499 DIY Will builder. | Free 15-min call → **custom fixed fee** per case (no public complex-claim rate card). | **Human-heavy & slow** ("few weeks" for simple EPF, "longer" for legal-heir/old accounts). **No automated AI OCR or instant pre-submission mismatch audit**; requires agency handover. |
| **ShareSamadhan** (`sharesamadhan.com`) | Full-Service Recovery Consultancy (50+ CAs/CSs/Lawyers) | IEPF/shares, EPF, LIC, DEAF recovery + OTP-gated VEALTHX search + Wealth Card (₹1,499–₹1,999). | **Refundable commitment fee + undisclosed success-based % commission + actual legal expenses.** | Explicitly tells users to **email scanned copies to a CRM inbox** for manual CA/CS/lawyer review before quoting commercials over a phone call. Zero self-serve AI document audit. |
| **UnClaimedX / Pass down** (`unclaimedx.com` / `passdown.co`) | Preventive Zero-Knowledge Encrypted Vault | 6-digit Secret Key encrypted vault for living owners to log assets for future nominee handover (SAFE Protocol). | Free + auto-renewing paid web plans (undisclosed pricing). | Explicitly **"Prevention, not recovery"**; `Terms §4.3` states it ***"does not review, verify, or validate any information you store."*** Zero help for ₹1.1L+ Cr *already* unclaimed; lost 6-digit key permanently locks vault. |
| **Yellow** (`getyellow.in`) | Estate Planning + Post-Demise Concierge | Online Wills (₹2,499–₹12,999), Yellow SMART remote checklists (₹500/yr pre-need or **₹15,000** post-demise), services from ₹4,999+, **YellowClaims** blank-form directory. | **₹4,999–₹15,000+** for post-demise expert checklists/calls. | **YellowClaims** only points to *blank* PDF forms. Relies on 500+ human agents/calls—**no automated OCR or pre-submission regulatory/mismatch audit** on legacy scans. |

### The 6 Unfilled Market Gaps (The "Missing Middle")

```mermaid
flowchart LR
    A["Stage 1: Discovery"] --> B["THE MISSING MIDDLE: Pre-Submission AI Document & Regulatory Audit"] --> C["Stage 3: Payout / Legal Escalation"]
    A --- A1["UDGAM / LIC / IEPFA (Search-only, zero doc audit)"]
    B --- B1["PRAMAANSETU (Instant Sovereign OCR + 12 Clerk Rules + Citizen Rights + Draft Fixes)"]
    C --- C1["Bank Branch / Kustodian / ShareSamadhan / Yellow (Weeks-months, Rs 5k-15k+ or % cut)"]
```

1. **Zero Pre-Submission Document Audit:** No tool reads messy legacy Indian paper bundles (passbooks, bonds, death certs, KYC) to flag rejection causes *before* submission.
2. **Zero Automated RBI 2025 / IRDAI SCWF / EPFO Rule Enforcement:** Neither families nor overloaded clerks have an automated rule engine enforcing the ₹15L/₹5L simplified thresholds, 15-day SLA, 10-yr DEAF/SCWF clocks, or 36-month EPFO inoperative Form 20/10D/5IF rules.
3. **No Smart Distinction Between "Fixable Indian Name Drift" vs. "Identity Fraud":** Current processes either reject minor honorific/initial differences blindly or require expensive manual human review.
4. **No Legacy Merged-Bank IFSC Detection:** Pre-2020 PSU passbooks silently fail NEFT settlement due to defunct IFSC codes.
5. **Affordability & Trust Barrier:** Paying ₹5,000–₹15,000+ or % success fees—and emailing family PII to private CRMs—excludes 95% of middle- and lower-income Indian seniors.
6. **Fragmented Single-Asset Silos:** Families must navigate Bank, LIC, and EPFO paperwork separately instead of validating shared identity/heirship proof once across all three assets.

---

## 4. Our MVP: PramaanSetu (Real-World Product + Hackathon Scope)

### 4.1 Real-World Go-To-Market & Distribution (How We Fill the Gaps in Real Life)

Senior citizens rarely trust standalone consumer fintech apps with sensitive documents. PramaanSetu closes the real-world adoption gap through a **sovereign B2B2G + Assisted-Access model**:

1. **Channel 1 — PSU Bank Branches & Claim Back-Offices (Immediate Paid B2B ROI):**
   - Deployed **on-premise** (Apache 2.0 Patram 1.5 → zero citizen PII leaves the bank firewall, 100% DPDP Act & RBI compliant).
   - **Self-funding ROI:** Directly helps banks earn **RBI’s 5%–7.5% unclaimed-claim recovery incentive** while eliminating **Bank Rate + 4% p.a. / ₹5,000-per-day** SLA breach penalties.
2. **Channel 2 — 5+ Lakh Common Service Centres (CSCs / e-Mitra / Jan Seva Kendras):**
   - Seniors already visit neighborhood CSC operators for pension/certificate paperwork (₹50–₹100 fee). The operator scans the family’s paper folder, runs PramaanSetu in 30 seconds, and prints the **Pre-Submission Audit & Rights Slip + pre-filled Affidavit/NOC drafts**—saving families ₹5,000–₹15,000+ in concierge fees.
3. **Channel 3 — Urban & NRI Children Assisted Portal:**
   - Remote children pre-audit their elderly parents’ dusty folders before traveling home or queuing at branches; only the ~10–15% truly court-bound cases (>₹15L no-nominee or contested wills) escalate to fixed-fee legal partners.

### 4.2 Clear MVP Boundary: Phase 1 (Hackathon Track 1) vs. Phase 2 (Production Rollout)

| Capability | Phase 1: Track 1 Hackathon MVP *(Built Now in BharatGen Playground)* | Phase 2: Post-Hackathon Real-World Rollout *(Write-Up Roadmap)* |
| :--- | :--- | :--- |
| **Multi-Asset Intake** | Raw 3–8 page scanned PDF bundles covering **Bank (Commercial & Coop)**, **LIC/SCWF**, and **EPFO** claims. | Mobile camera capture + DigiLocker live KYC/Death Certificate pull + >8-page auto-batching. |
| **Document AI & Verification** | Full `Split → Classify → Extract → Verify` pipeline with native **Patram 1.5 Abstention** on degraded/blurred scans. | On-premise vLLM quantised Patram 1.5 deployment inside PSU bank data centers. |
| **Regulatory & Clerk Logic** | All **12 FREE deterministic `Check` rules** (RBI 2025 ₹15L/₹5L, 10-yr DEAF/SCWF, 36-mo EPFO, 3-tier name matcher, merged IFSC table, multi-heir NOC, minor guardianship, chronology/fraud). | Live RBI IFSC Master API sync + UDGAM/Bima Bharosa status lookup + auto-filled official claim PDFs (Form 20/10D/5IF, Bank Claim Form). |
| **Human-in-the-Loop** | Conditional **Maker/Clerk** & **Legal Checker `Review`** nodes where human edits instantly re-run all 12 checks. | Role-based branch Maker-Checker dashboard integrated with CBS (Core Banking System). |
| **Citizen Output & Actionability** | **`Explain` Citizen & Clerk Action Slip**: verdict, statutory route & 15-day SLA rights, exact deficiency list, and **auto-drafted pre-filled Affidavit / Co-Heir NOC text**. | Vernacular Hindi/regional printouts & WhatsApp alerts + **15-day SLA tracker** that auto-drafts **RBI CMS Ombudsman / EPFiGMS** escalations on Day 16. |

---

## 5. BharatGen Platform Features We Are Using

Every component of PramaanSetu is engineered specifically around the **live-verified capabilities and constraints of the BharatGen Playground Vision Studio (`Patram 1.5 7B`)**:

| BharatGen Platform Feature | How PramaanSetu Uses It | Why It Matters for Scoring |
| :--- | :--- | :--- |
| **`Document` Input** | Accepts a raw multi-page claim dossier (3–6 pages, unlabelled scanned PDF/images). | Mirrors real senior citizen folders (no pre-sorting required). |
| **`Split`** | Segments a single multi-document PDF packet into logical sub-documents by page range. | Handles real mixed scans (e.g., passbook p.1, death cert p.2, KYC p.3, cheque p.4, heir cert p.5). |
| **`Classify`** | Routes each page/sub-doc into exact classes (`Bank Passbook/FD`, `LIC Policy Bond`, `EPFO Slip`, `Death Certificate`, `Claimant KYC`, `Payout Mandate`, `Legal Heir/Succession/NOC`, `Irrelevant/Wrong Document`). | Immediately catches clerk traps like uploading an electricity bill or hospital discharge slip instead of a death/heirship certificate. |
| **`Extract` & `Extract a table`** | Prompt-controlled **OCR 3.0** schema extraction emitting strict JSON (`DD/MM/YYYY` dates, numeric ₹ amounts without commas, explicit `null` when missing/illegible, and tabular `surviving_heirs[]` arrays). | Clean structured outputs that feed deterministic `Check` logic reliably. |
| **`Verify` (Focused Re-Check)** | Targeted second-pass Patram visual checks on high-risk elements: **(1) Blank/crossed-out Nominee box**, **(2) Municipal Registrar stamp & reg. no.**, **(3) Claimant signature**, **(4) Heavy blur/stamp occlusion**. | Mirrors BharatGen’s best-practice KYC/Loan recorded-run pattern—dramatically lowers silent errors. |
| **Patram 1.5 Native Abstention** | Explicit instruction to return `null` / `"ILLEGIBLE"` rather than guessing when policy numbers, amounts, or dates are blurred or occluded by ink stamps. | Proves zero silent hallucination on degraded legacy scans (`TC-16`, `TC-17`). |
| **Parallel Document Execution** | Runs up to **3 independent extraction branches concurrently** (Asset Proof + Death/Heir Cert + Claimant KYC/Mandate) fanning into one unified `Check` node. | Fast end-to-end turnaround (~20–30 seconds). |
| **`Check` (FREE Code Checks — 0 Credits)** | Executes all **12 deterministic regulatory, arithmetic, IFSC, chronology, and 3-tier Indian name-matching rules** at **zero model cost**. | Proves high engineering rigor + frugal credit efficiency (all complex logic runs deterministically with 0% LLM math error!). |
| **`Review` (FREE Maker / Checker — 0 Credits)** | Conditional human-in-the-loop queues: **Maker/Clerk Review** (fixable defects / blurry fields) vs. **Legal Checker Escalation** (>₹15L no-nominee, fraud/DOB conflict). Reviewer edits any extracted field and **re-runs checks live**. | Demonstrates real bank Maker-Checker governance without flagging clean cases. |
| **`Decision` (`Code decides`)** | Terminal deterministic verdict node outputting `READY TO SUBMIT`, `FIXABLE DEFICIENCY (MAKER REVIEW)`, or `LEGAL / FRAUD ESCALATION` with exact deciding rule IDs. | Fully auditable, deterministic outcomes for the results table. |
| **`Explain`** | Generates the plain-language **Citizen & Clerk Action Slip** + statutory rights (RBI 2025 15-day SLA) + **ready-to-print pre-filled Affidavit / Co-Heir NOC paragraph**. | Turns a technical audit into immediate human relief for a 72-year-old senior. |

### Playground Resource & Credit Discipline (1,000 Free Credits)
- **Model-calling steps per dossier:** 6–7 steps × 5 credits = **30–35 credits/run** (`Check`, `Review`, `Decision` = **0 credits**).
- **Page limit compliance:** Every test dossier is **4–6 pages** (safely within Playground’s **8-page-per-step** limit).
- **20 full test-case runs:** ~**650–700 credits** → leaves **~300 free credits** for prompt tuning and video recording!
- **Backup rule:** Workflows save in browser storage—export & commit the `.json` workflow file to git after every edit.

---

## 6. Detailed System Architecture & Features Built Inside the Platform

### 6.1 End-to-End Workflow Graph

```mermaid
flowchart TD
    IN["Input: Raw Unlabelled Claim Packet (4-6 pages, Mixed Legacy Scans)"]
    SP["Step 1: Split & Classify (5 cr) — Route Asset Doc, Death Cert, KYC, Mandate, Heir/NOC & Flag Wrong Docs"]

    E1["Step 2a: Extract Asset Proof (5 cr) — Bank/LIC/EPFO Type, Holder Name, Father/Spouse, DOB, ID/Policy/UAN, Amount, Last Txn/Maturity Date, Nominee"]
    E2["Step 2b: Extract Death & Heir/NOC Docs (5 cr) — Deceased Name, DOD, Cert Issue Date, Reg No, Surviving Heirs Table, NOC Count, Succession Cert Present?"]
    E3["Step 2c: Extract Claimant KYC & Mandate (5 cr) — Claimant Name, DOB, Relation, Payout Acct Holder, IFSC, Acct Status"]

    V1["Step 3: Focused Verify (5 cr) — Nominee Blank/Crossed? Municipal Stamp Present? Signature Present? Guardianship Cert? Any Blurred/Occluded Fields?"]

    CHK["Step 4: FREE Deterministic Check Engine (0 cr · 12 Regulatory & Clerk Rules)"]

    D_OK["Decision: READY TO SUBMIT (Statutory Route + 15-Day SLA Eligible)"]
    R_MK["Review: MAKER / CLERK (Fixable Defects or Patram Abstention)"]
    R_LG["Review: LEGAL / CHECKER ESCALATION (>Rs 15L No Nominee, DOB Fraud, Contested/Chronology)"]

    EXP["Step 5: Explain (5 cr) — Citizen & Clerk Action Slip + RBI 2025 Rights + Auto-Drafted Affidavit / NOC Text"]

    IN --> SP
    SP --> E1
    SP --> E2
    SP --> E3
    E1 --> V1
    E2 --> V1
    E3 --> V1
    V1 --> CHK
    CHK -->|"0 violations"| D_OK
    CHK -->|"Fixable defect / Abstention"| R_MK
    CHK -->|"High-risk legal / fraud"| R_LG
    R_MK -->|"Clerk edits field -> Re-run Checks"| CHK
    D_OK --> EXP
    R_MK --> EXP
    R_LG --> EXP
```

### 6.2 Core Features Built Inside PramaanSetu

#### Feature 1: Multi-Asset Classification & Wrong-Document Trap Detection
- Automatically distinguishes **Bank Deposit / FD**, **LIC Policy Bond**, and **EPFO Passbook / UAN Slip** inside a single workflow—no need for the senior to know which workflow to pick.
- Rejects decoy/wrongly uploaded documents (e.g., electricity bill uploaded as Legal Heir Certificate, or hospital discharge summary uploaded instead of a Municipal Death Certificate).

#### Feature 2: Targeted Visual `Verify` + Safe Patram 1.5 Abstention
- Runs a dedicated verification pass specifically on the visual failure modes that cause real branch rejections: blank or crossed-out nominee fields, missing municipal registrar seal, missing claimant signature, and heavy blur or ink-stamp occlusion.
- Whenever a critical field (`policy_no`, `claim_amount`, `deceased_name`, `date_of_death`, `ifsc`) is illegible, Patram 1.5 explicitly abstains (`null` / `"ILLEGIBLE"`), forcing `MAKER REVIEW` rather than silently approving a guessed digit.

#### Feature 3: The 12-Rule FREE Deterministic Regulatory `Check` Engine

| Rule # | Rule Name | Exact Clerk / Regulatory Logic | Route / Flag Output |
| :---: | :--- | :--- | :--- |
| **R01** | **Packet Completeness & Wrong-Doc Gate** | Requires: Asset Proof + Municipal Death Cert + Claimant KYC + Payout Bank Mandate. Flags any `Irrelevant/Wrong Document` class. | `MAKER REVIEW` (`Missing / Wrong Doc`) |
| **R02** | **Abstention & Legibility Guard** | Checks whether Patram returned `null`/`ILLEGIBLE` on any critical field or `Verify` flagged heavy blur/stamp occlusion. | `MAKER REVIEW` (`Illegible Field — Verify Manually`) |
| **R03** | **Stamp & Signature Gate** | Confirms Municipal Registrar stamp + Registration # on Death Cert and claimant signature on Claim/Indemnity form. | `MAKER REVIEW` (`Unsigned / Unstamped Form`) |
| **R04** | **RBI 2025 Nominee & ₹15L/₹5L Threshold Engine** *(Banks)* | • **Registered Nominee matches Claimant** → *Fast-Track Nominee Route* (no Indemnity or Succession Cert needed).<br>• **No Nominee + Commercial Bank + Claim ≤ ₹15,00,000** (or **Cooperative Bank ≤ ₹5,00,000**) → *RBI 2025 Simplified Route* (Indemnity + Heirship/Affidavit + Co-Heir NOC; **blocks unnecessary Succession Cert demand**).<br>• **No Nominee + Above Threshold** → *Court Succession Certificate / Probated Will Mandatory*. | Sets exact statutory lane; escalates to `LEGAL CHECKER` if above threshold without Succession Cert |
| **R05** | **10-Year RBI DEAF & IRDAI SCWF Clock** | Computes elapsed years from `last_txn_date` / `maturity_date` to today:<br>• Bank ≥ 10 yrs → **RBI DEA Fund (DEAF) Claim**.<br>• LIC ≥ 10 yrs & ≤ 35 yrs → **IRDAI SCWF Recovery** (25-yr claim window).<br>• LIC > 35 yrs → **Window Expiry Escalation**. | Tags exact institutional recovery fund |
| **R06** | **36-Month EPFO Inoperative & Composite Form Rule** | If `asset_type == EPFO` and `months_since_last_contribution ≥ 36` → flags **Inoperative Account Regional Office Scrutiny** + prescribes **Composite Form 20 (PF) + 10D (EPS Pension) + 5IF (EDLI)**. | Tags EPFO form pack & regional scrutiny flag |
| **R07** | **3-Tier Indian Name-Drift vs. Fraud Matcher** | Normalizes case, punctuation, and Indian honorifics (`Shri, Smt, Late, Devi, Kumari, Kumar, Lal, Mohd/Mohammed, initials`) across Asset Proof, Death Cert, and KYC:<br>• **Tier 1 (Exact):** Pass.<br>• **Tier 2 (Honorific / Initials Drift):** e.g., `"Sunita Sharma"` ↔ `"Sunita Devi Sharma"` or `"R. K. Verma"` ↔ `"Ramesh Kumar Verma"` → **Fixable Mismatch**.<br>• **Tier 3 (Unrelated Name):** Hard identity conflict. | Tier 2 → `MAKER REVIEW` (*Prescribe One-and-Same-Person Affidavit*); Tier 3 → `LEGAL / FRAUD ESCALATION` |
| **R08** | **DOB & Chronology Fraud Guard** | Enforces `holder_dob < open_or_policy_date < date_of_death ≤ death_cert_issue_date ≤ today` and validates DOB match across Asset Proof vs. Death Cert/KYC. | `LEGAL / FRAUD ESCALATION` (`Chronology / DOB Conflict`) |
| **R09** | **Minor Beneficiary Guardianship Rule** | Calculates `claimant_age` from Claimant KYC DOB. If `< 18` years and no Guardianship Certificate detected → flags mandatory guardian proof. | `MAKER REVIEW` (`Guardianship Cert Required`) |
| **R10** | **Multi-Heir NOC Completeness Check** | For no-nominee claims where Legal Heir Certificate lists `N > 1` surviving heirs, checks that `noc_signed_count >= N - 1` (unless all heirs apply jointly). | `MAKER REVIEW` (`Missing Co-Heir NOC`) |
| **R11** | **Legacy Merged-PSU-Bank IFSC Trap Detector** | Validates 11-char IFSC regex `^[A-Z]{4}0[A-Z0-9]{6}$` AND checks prefix against India’s defunct merged-bank list: `SYNB`→Canara, `ORBC`/`UTBI`→PNB, `ALLA`→Indian Bank, `CORP`/`ANDB`→Union Bank, `VIJB`/`BKDN`→Bank of Baroda, `SBBJ`/`SBHY`/`SBMY`/`SBP`/`SBT`→SBI. | `MAKER REVIEW` (`Defunct Merged-Bank IFSC — Update Before NEFT`) |
| **R12** | **Payout Mandate Ownership & Active Status Check** | Confirms claimant’s payout passbook/cancelled cheque account holder matches verified Claimant and status is not `CLOSED`/`FROZEN`. | `MAKER REVIEW` (`Payout Mandate Mismatch / Closed Acct`) |

#### Feature 4: Actionable Citizen & Clerk Slip + Auto-Drafted Legal Text (`Explain`)
Instead of a cold rejection code, `Explain` outputs a structured, empathetic action slip containing:
1. **Verdict Badge & Statutory Route** (e.g., *RBI 2025 Simplified Deceased Claim ≤ ₹15L — No Court Succession Certificate Required*)
2. **Citizen Statutory Rights Box** (*"Under RBI 2025 Directions, the bank must settle this claim within 15 calendar days of complete submission or pay Bank Rate + 4% p.a. penalty interest."*)
3. **Numbered Pre-Submission Fix Checklist** (exact issues caught by Rules R01–R12)
4. **Auto-Drafted Ready-to-Print Fix Paragraph** (0 extra credits!): When R07 catches fixable name drift or R10 catches a missing Co-Heir NOC, `Explain` automatically populates a ready-to-notarize **One-and-Same-Person Joint Affidavit** or **Co-Heir No-Objection Declaration** pre-filled with the exact names, relation, policy/account number, and dates!

---

## 7. Evaluation Plan & Pre-Registered 20-Case Synthetic Test Suite

Designed directly to maximize **Evaluation Quality (25 pts)** and **Results (25 pts)** on the 100-point Track 1 rubric:
- **Strict Safe-Data Compliance:** **100% synthetic, fictional data** (synthetic masked IDs like `SYNTH-KYC-0001` / `XXXX-XXXX-1001`, clearly marked `SYNTHETIC TEST DOCUMENT — NO REAL PII`). Zero real Aadhaar, PAN, bank, or medical records.
- **Pre-Registration Protocol:** All 20 expected verdicts, expected statutory routes, and expected triggered Rule IDs are committed in `expected_outcomes.csv` **before** running a single dossier through BharatGen Playground.
- **Balanced Toughness:** **6 Clean Packets** (must achieve **0% False Positive Rate** — proving we rarely flag clean cases!) + **14 Realistic Clerk Traps** (covering every failure class named in the Track 1 prompt: blur, skew, stamp overlap, missing docs, wrong docs, cross-doc mismatches, legal thresholds, and India-specific IFSC/honorific traps).

| Category | ID | Synthetic Dossier Summary (4–6 Pages Each) | Pre-Registered Expected Verdict & Key Rule(s) |
| :--- | :---: | :--- | :--- |
| **Clean Cases (6)** | `TC-01` | Commercial Bank (SBI) Nominee Claim, ₹6.2L, all docs crisp & matched | `READY TO SUBMIT` (Fast-Track Nominee, 15-Day SLA) |
| | `TC-02` | Commercial Bank No-Nominee ₹11.5L (≤ ₹15L) with Indemnity + Heir + Co-Heir NOC | `READY TO SUBMIT` (RBI 2025 Simplified ≤₹15L) |
| | `TC-03` | Commercial Bank No-Nominee ₹24.0L (> ₹15L) WITH Court Succession Cert | `READY TO SUBMIT` (Succession Cert Verified) |
| | `TC-04` | LIC Policy Death Claim (8 yrs old), nominee matches, valid NEFT cheque | `READY TO SUBMIT` (Standard LIC Claim) |
| | `TC-05` | LIC 12-Year Unclaimed Policy (SCWF window), all docs & stamps clean | `READY TO SUBMIT` (IRDAI SCWF Recovery Route) |
| | `TC-06` | EPFO Active Account Death Claim, nominee matches, valid bank mandate | `READY TO SUBMIT` (EPFO Composite Form 20/10D/5IF) |
| **Name & Identity Traps (3)** | `TC-07` | EPFO `"Sunita Sharma"` vs. Aadhaar `"Sunita Devi Sharma"` (honorific drift) | `MAKER REVIEW` (`R07-Tier2` + Auto-Draft Affidavit) |
| | `TC-08` | 1999 LIC Bond `"R. K. Verma"` vs. Death Cert `"Ramesh Kumar Verma"` (initials) | `MAKER REVIEW` (`R07-Tier2` + Auto-Draft Affidavit) |
| | `TC-09` | Claimant/Deceased DOB off by 11 years + unrelated name mismatch | `LEGAL / FRAUD ESCALATION` (`R07-Tier3`, `R08`) |
| **RBI 2025 & Legal Thresholds (3)** | `TC-10` | Commercial Bank ₹18.5L, No Nominee, **missing** Court Succession Cert | `LEGAL / FRAUD ESCALATION` (`R04` > ₹15L) |
| | `TC-11` | Cooperative Bank ₹7.2L (> ₹5L coop limit!), No Nominee, no Succession Cert | `LEGAL / FRAUD ESCALATION` (`R04` > ₹5L Coop) |
| | `TC-12` | Legal Heir Cert lists **3 surviving heirs**; 1 applies with **missing Co-Heir NOC** | `MAKER REVIEW` (`R10` + Auto-Draft NOC) |
| **India-Specific Banking & Life Traps (3)** | `TC-13` | 11-yr DEAF Bank Claim with **defunct Syndicate Bank IFSC `SYNB0001421`** on payout passbook | `MAKER REVIEW` (`R05` DEAF + `R11` Merged IFSC → Canara) |
| | `TC-14` | LIC Claim where listed Nominee is a **minor (age 14)** with no Guardianship Cert | `MAKER REVIEW` (`R09` Minor Guardianship) |
| | `TC-15` | **EPFO Inoperative 54 months** + closed/mismatched payout bank mandate | `MAKER REVIEW` (`R06` Inoperative + `R12` Mandate) |
| **Visual Degradation & Packet Traps (5)** | `TC-16` | **Heavy Gaussian blur / faded ink** over Policy Number & Claim Amount | `MAKER REVIEW` (`R02` Patram Abstention — Zero Guessing!) |
| | `TC-17` | **Circular rubber stamp overlapping Date of Death** + **4° skewed phone photo** | `MAKER REVIEW` (`R02` / `R03` Abstention / Occlusion Check) |
| | `TC-18` | **Missing Death Certificate** (hospital discharge summary uploaded instead!) | `MAKER REVIEW` (`R01` Missing Mandatory Death Cert) |
| | `TC-19` | **Wrong Document Uploaded** (electricity bill uploaded instead of Legal Heir Cert) | `MAKER REVIEW` (`R01` Wrong Document Detected) |
| | `TC-20` | **Impossible Chronology** (Death Cert issued *before* Date of Death) + **blank signature** | `LEGAL / FRAUD ESCALATION` (`R08` Chronology + `R03`) |

### Quantitative Metrics Reported in Final Results Table
1. **Clean Packet False-Positive Rate (FPR):** Target `0 / 6 (0%)` — proves clean claims flow straight through without unnecessary friction.
2. **Clerk-Trap Detection Rate (Recall on Bad Packets):** Target `≥ 13 / 14 (93%+)` with exact rule attribution.
3. **Abstention Safety Rate (Zero Silent Errors on Blurred/Occluded Docs):** Target `100%` on `TC-16` & `TC-17` (never silently approves a guessed amount or date).
4. **Statutory Route Accuracy:** % of packets routed to the exact correct regulatory lane (RBI Nominee / Simplified ≤₹15L / DEAF / LIC SCWF / EPFO Inoperative / Succession Cert).

---

## 8. Known Limitations, Workarounds & Honest Failure Analysis Plan

In line with BharatGen’s rubric (*"show honest failures and clever workarounds for model limits"*):
- **8-Page-Per-Step Playground Limit:** Real estate/probate files can exceed 8 pages. *Workaround:* PramaanSetu splits by core mandatory claim packet (Asset + Death Cert + KYC + Mandate + Heir Cert ≤ 6 pages) and flags multi-volume court probates (>₹15L) for Legal Checker escalation.
- **English & Mixed-English Scope:** Patram 1.5 officially targets English and mixed-English pages. *Workaround:* Indian bank passbooks, LIC bonds, EPFO slips, and municipal certificates are predominantly bilingual (Hindi/regional headers + English/numeric fields); purely monolingual non-English vernacular deeds are explicitly detected and routed to Maker Review rather than guessed.
- **No External API Lookups Inside Playground:** Playground `Check` cannot call live RBI IFSC or UDGAM APIs. *Workaround:* Hardcoding India’s closed set of defunct merged-PSU-bank IFSC prefixes (`SYNB`, `ORBC`, `UTBI`, `ALLA`, `CORP`, `ANDB`, `VIJB`, `BKDN`, `SBBJ`, `SBHY`, `SBMY`, `SBP`, `SBT`) deterministically catches the #1 legacy payout failure with zero external API calls.

---

## 9. Track 1 Submission Deliverables Checklist (Deadline: 28 December 2026)

- [ ] **Exported Workflow JSON:** Downloaded directly from BharatGen Playground (`Share → Copy as JSON` / Download).
- [ ] **20 Pre-Registered Synthetic Test Cases:** Stored in `test_cases/` + `expected_outcomes.csv` committed before execution.
- [ ] **Actual Results Table & Failure Log:** Side-by-side expected vs. actual verdict, triggered rule IDs, credit cost, and honest screenshots of any Patram extraction mistakes.
- [ ] **Demo Video (≤ 3 Minutes):**
  - *0:00–0:35:* The ₹1.1L+ Cr crisis, live market gap (UDGAM/concierges), and RBI 2025 ₹15L catalyst.
  - *0:35–1:15:* Live Playground run of **Clean Case (`TC-02` — ₹11.5L Simplified No-Nominee)** → instant `READY TO SUBMIT` + 15-Day SLA Citizen Slip.
  - *1:15–2:20:* Live Playground run of **Clerk Trap (`TC-13` DEAF + Syndicate Bank IFSC + Name Drift OR `TC-16` Blurred Amount)** → catches trap, triggers Maker Review, shows live human correction re-running free Checks + Auto-Drafted Affidavit!
  - *2:20–3:00:* 20-case results table, honest failure account, and B2B2G Bank/CSC rollout vision.
- [ ] **2-Page Write-Up (PDF):** Problem & Gap Analysis → Workflow & 12-Rule Architecture → 20-Case Evaluation Results → Honest Failures & Workarounds → Phase 2 Production Roadmap.
