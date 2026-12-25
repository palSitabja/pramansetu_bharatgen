# PramaanSetu — 3-Minute Hackathon Demo Video Script & Recording Guide

**Target Length:** 2 min 45 sec – 2 min 55 sec (strictly ≤ 3:00!)  
**Credits Needed for Live Recording:** `0 credits` if you record pre-loaded results / downloaded runs, OR `60 credits` if you run 3 live dossiers on camera (`TC-02`, `TC-13`, `TC-16` — leaving **450 free credits**!).

---

### Pre-Recording Setup (1 Minute Before Hitting Record)
1. Open `https://playground.bharatgen.com/vision/studio/build` with `pramaansetu_playground_export.json` loaded.
2. Have these 3 files ready in a clean Finder folder:
   - `TC-02_clean_bank_simplified_11L_no_nominee_TE.pdf` *(Clean Telugu+English RBI 2025 ₹11.5L Simplified No-Nominee)*
   - `TC-13_trap_deaf_11yr_merged_syndicate_ifsc.pdf` *(11-yr DEAF + Defunct Syndicate Bank IFSC `SYNB0001421`)*
   - `TC-16_trap_heavy_blur_abstention_lic.pdf` *(Heavy Blur on LIC Policy # & Amount — Patram 1.5 Abstention)*
3. Also keep `test_cases/RESULTS_TABLE.md` open in another tab to flash the 20-case scorecard at the end.

---

### Word-for-Word Narration & Screen Flow

#### **[0:00 – 0:30] The Hook: ₹1.1–2.2 Lakh Crore Crisis & Real Market Gap**
- **On screen:** Title slide or top of `PRAMAANSETU_HACKATHON_SOLUTION.md` showing the RBI DEAF (₹98,073 Cr), EPFO (₹9,330 Cr), LIC (₹7,318 Cr) stats & competitor gap table.
- **Narration:**
  > "Over ₹1.1 to ₹2.2 lakh crore of Indian family savings sits trapped in unclaimed bank accounts, LIC policies, and inoperative EPFO accounts. Today, seniors face a broken gap: RBI UDGAM is search-only, preventive vaults don't validate existing papers, and private concierges take weeks and charge ₹5,000 to ₹15,000+. Meanwhile, under RBI’s 2025 Directions, banks must settle deceased claims in 15 days — and claims up to ₹15 lakh with no nominee no longer need a court Succession Certificate. Meet **PramaanSetu** — India’s sovereign pre-submission document clerk built completely inside BharatGen Playground with Patram 1.5, 100% outside the 18 built-in templates."

#### **[0:30 – 0:55] Workflow Architecture Tour (Canvas Zoom)**
- **On screen:** Pan across the PramaanSetu canvas in BharatGen Playground (`d1` → `e1`, `e2`, `e3` → `c1` [26 free rules] → `r1` Maker → conditional `r2` Legal Checker).
- **Narration:**
  > "One unified workflow handles Banks, LIC, and EPFO across 5 Indian scripts mixed with English. Notice our page-isolated extraction design — Page 1 for Asset Proof, Pages 2 and 4 for Death & Legal Heir certificates, Page 3 for KYC & Cheque — costing just **20 credits per dossier**, while **26 deterministic regulatory checks and two-tier Maker/Legal review run completely free at 0 credits**."

#### **[0:55 – 1:30] Live Demo 1 — Clean Multilingual RBI 2025 Claim (`TC-02`, Telugu + English)**
- **On screen:** Show `TC-02` PDF briefly (bilingual Telugu+English Canara Bank Passbook ₹11.5L, blank nominee, GHMC Death Cert, Legal Heir Cert + Co-Heir NOC) → Run → Decision card turns green: **`Passes every check — 26/26`**.
- **Narration:**
  > "First, a realistic clean dossier (`TC-02`): a ₹11.5 lakh Canara Bank deposit in Telugu and English with *no nominee*. Patram 1.5 reads the bilingual passbook, GHMC death certificate, surviving heirs table, and Co-Heir NOC. All 26 checks pass automatically with zero false alarms — routing it to **RBI 2025 Simplified (≤ ₹15L, No Court Succession Cert Required)** and printing the citizen’s **15-day mandatory SLA right**."

#### **[1:30 – 2:05] Live Demo 2 — India-Specific Legacy Bank Trap (`TC-13`, DEAF + Defunct Syndicate Bank IFSC)**
- **On screen:** Show `TC-13` (2015 last txn + old Syndicate Bank cheque `SYNB0001421`) → Run → Highlight `c1` figures (`dormancy_status: RBI DEAF (>10 Yrs Dormant)`, `r11a_if: PASS`, **`r11b_mg: FLAG — Defunct Merged PSU Bank IFSC`**) and `citizen_action_guidance`.
- **Narration:**
  > "Now watch what happens on a classic Indian trap (`TC-13`). The account is 11 years dormant, so PramaanSetu tags **RBI DEAF**. Even more subtly, the claimant attached an old Syndicate Bank cheque (`SYNB0001421`). Standard IFSC regex **passes** it — which causes silent NEFT bounce weeks later. Our deterministic merged-PSU rule catches `SYNB` immediately and tells the clerk to update to Canara Bank before submission."

#### **[2:05 – 2:35] Live Demo 3 — Safe Patram 1.5 Abstention (`TC-16`, Heavy Blur) + Maker Edit Loop**
- **On screen:** Show `TC-16` Page 1 (blurred Policy # & Amount) → Show `c1` output (`asset_id_number: not found`, `claim_amount: not found`, `asset_blurred: true`) → Click into `r1` Maker Review to show an editable field where a clerk can verify against the original and re-run checks!
- **Narration:**
  > "Finally, what if an elderly citizen's 1998 LIC bond is heavily blurred (`TC-16`)? Instead of silently hallucinating a policy number or payout amount, Patram 1.5 **cleanly abstains**, flagging both fields for our editable Maker Review clerk to verify against the physical original and re-run all 26 checks live."

#### **[2:35 – 2:55] 20-Case Pre-Registered Results, Honest Findings & Impact**
- **On screen:** Switch to `RESULTS_TABLE.md` scorecard (`18/20 exact verdict`, `10/10 Batch 2`, `100% Abstention safety`, `4/4 Legal Escalation`, `510/1,000 credits left`).
- **Narration:**
  > "Across 20 pre-registered, 100% synthetic dossiers in Hindi, Marathi, Bengali, Gujarati, and Telugu, PramaanSetu achieved **18/20 exact verdicts** — **10/10 in Batch 2** after our page-isolation fix — **100% abstention safety**, and **100% legal escalation accuracy**, while honestly documenting Patram’s `BARB0->BARBO` IFSC quirk and cross-page leakage. Built on Apache 2.0 Patram 1.5, PSU banks and 5 lakh CSCs can deploy PramaanSetu on-premise tomorrow to unlock India’s ₹2 lakh crore in unclaimed wealth. Thank you!"
