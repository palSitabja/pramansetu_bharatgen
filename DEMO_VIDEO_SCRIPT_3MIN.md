# PramaanSetu v3 — 3-Minute Hackathon Demo Video Script & Recording Guide

**Target Length:** 2 min 45 sec – 2 min 55 sec (strictly ≤ 3:00!)  
**Credits Available:** **180 free credits remaining** — enough to run **3 live v3 dossiers on camera (`3 × 30 = 90 credits`)** with 90 credits still left over!

---

### Pre-Recording Setup
1. Open `https://playground.bharatgen.com/vision/studio/build` with [`pramaansetu_playground_export.json`](pramaansetu_playground_export.json) imported (confirm `e2` = `"2"` for 3-page demos `TC-21`, `TC-22`, `TC-23` / `TC-17`, and `"2, 4"` if showing 4-page `TC-25`).
2. Keep these **3 jaw-dropping 3-page showcase PDFs** ready in Finder (so you don't even have to touch `e2` during the recording!):
   - `TC-21_clean_bank_either_or_survivor_22L_no_nominee.pdf` *(₹22L > ₹15L, blank nominee, **Either or Survivor** → **29/29 PASS**!)*
   - `TC-22_trap_bank_fd_lien_and_locker_sla_MR.pdf` *(Marathi+English ₹12L FD with **₹3.5L Active OD Lien** → **Net ₹8.5L** + **₹5,000/day Safe Deposit Locker SLA**!)*
   - `TC-23_trap_lic_sec45_early_claim_accidental_no_fir_GU.pdf` *(Gujarati+English LIC **Section 45 <3 yr Early Claim** + **Accidental Missing Police FIR** → switches automatically to LIC Branch & **REJECTS**!)*
   *(Optional 4th flash from archived JSON or screen: `TC-25` EPFO Para 61 Post-Marriage Nominee Invalidation + `TC-17` Telugu Stamp-Occluded Abstention!)*

---

### Word-for-Word Narration & Shot List

#### **[0:00 – 0:30] Hook: ₹1.1–2.2 Lakh Crore Crisis & Live-Verified Market Gap**
- **On screen:** Show Page 1 of `PramaanSetu_2Page_Writeup.pdf` (RBI DEAF ₹98,073 Cr, EPFO ₹9,330 Cr, LIC ₹7,318 Cr + live gap table across UDGAM, Kustodian, ShareSamadhan, Pass down, Yellow).
- **Narration:**
  > "Over ₹1.1 to ₹2.2 lakh crore of Indian family savings sits trapped in unclaimed bank deposits, LIC policies, and inoperative EPFO accounts. RBI UDGAM is search-only, preventive vaults don't validate existing papers, and private concierges take weeks and charge ₹5,000 to ₹15,000+. Meanwhile, RBI’s 2025 Directions mandate a 15-day settlement SLA — with ₹5,000/day locker penalties and a ₹15 lakh no-nominee simplified cap. Meet **PramaanSetu v3** — a 15-block multi-branch pre-submission auditor built natively in BharatGen Playground on Patram 1.5, 100% outside the 18 built-in templates."

#### **[0:30 – 0:55] Live Canvas Tour: True Multi-Branch `Classify` + 30+ Free Checks + Bilingual `ask`**
- **On screen:** Zoom out on the PramaanSetu v3 canvas (`d1` → `k1 Classify` → 3 conditional branches `Bank`, `LIC`, `EPFO` → `c_core` → `x1 Bilingual Action Slip` → `r1 Maker` → `r2 Legal Checker`).
- **Narration:**
  > "Watch how PramaanSetu v3 uses the entire Playground stack: `Classify` dynamically routes each 3-to-4 page dossier into a specialized **Bank**, **LIC**, or **EPFO** branch — only one branch runs per claim. Universal identity, chronology, merged-PSU-bank IFSC, and **Patram 1.5 Abstention** checks run at **0 credits**, followed by a **Bilingual English + Hindi Citizen Action Slip** and Maker/Legal review."

#### **[0:55 – 1:30] Live Demo 1 — Clean ₹22L Either-or-Survivor Override (`TC-21`, Hindi + English)**
- **On screen:** Upload `TC-21` → Run → Highlight `k1 = bank_passbook`, **29/29 PASS (`approve`)**, `bank_statutory_route: RBI 2025 Either-or-Survivor Fast-Track (No Succession Cert Even >15L)`, and `x1` Hindi+English summary!
- **Narration:**
  > "First, a nuance naive systems get wrong (`TC-21`): a ₹22 lakh SBI deposit with **no nominee** — normally blocked above ₹15 lakh. Because Patram reads `Mode of Operation: Either or Survivor` with surviving joint holder Renu Bansal, PramaanSetu applies RBI 2025's survivorship rule and passes all **29 checks automatically** with zero false alarms!"

#### **[1:30 – 2:05] Live Demo 2 — FD Lien Net Payable + Safe Deposit Locker SLA (`TC-22`, Marathi + English)**
- **On screen:** Upload `TC-22` → Run → Highlight `net_bank_payable = 850,000` (`12L - 3.5L`), flagged `b02_ln` (Lien) & `b03_lkr` (Locker), and `x1` narrating **Net Payable ₹8,50,000** + **₹5,000/day Locker SLA**!
- **Narration:**
  > "Next, a Marathi + English Bank of Maharashtra dossier (`TC-22`): ₹12 lakh FD with a ₹3.5 lakh active OD lien and a linked safe deposit locker. PramaanSetu deterministically computes **Net Payable ₹8.5 lakh**, flags lien recovery, and warns the clerk of RBI 2025’s **₹5,000-per-day locker inventory penalty** — right inside the bilingual Citizen Slip."

#### **[2:05 – 2:35] Live Demo 3 — Branch Switch to LIC: Sec 45 Early Claim & Accidental FIR (`TC-23`, Gujarati + English)**
- **On screen:** Upload `TC-23` → Run → Highlight `k1 = lic_policy_bond` (Bank branch skipped, LIC branch runs!), **REJECT** on `l02_s45` (<3 yr Sec 45 Early Claim) + `l03_fir` (Accidental Missing FIR/PMR).
- **Narration:**
  > "Now drop in a Gujarati + English LIC bond (`TC-23`). `Classify` automatically switches to the LIC branch, skips Bank and EPFO, and **hard-blocks** two real statutory traps: **Section 45 Early Death Claim (<3 years)** and **Accidental Death missing Police FIR & Post-Mortem** — unlocking Double Accident Benefit once attached!"

#### **[2:35 – 2:55] Iterative Gains (90% → 100% Across 25 Cases) & Sovereign Impact**
- **On screen:** Flash `test_cases/RESULTS_TABLE.md` (`v2 18/20 -> v3 25/25 = 100%`, including `TC-25` EPFO Para 61 marriage invalidation, `TC-13` Syndicate Bank IFSC, `TC-16/17` 100% Patram Abstention).
- **Narration:**
  > "Through honest failure analysis — fixing 4-page HTTP 409s, cross-page name leakage, Bank of Baroda `0/O` IFSC drift, and `/classify` chat mode — we lifted live accuracy from **18/20 (90%)** to **25/25 (100%)** across 5 Indian scripts, with **100% Abstention safety**. Deployed on-premise inside PSU banks and 5 lakh CSCs on Apache 2.0 Patram 1.5, PramaanSetu turns India’s unclaimed wealth bottleneck into a 30-second sovereign service. Thank you!"
