# PramaanSetu — Step-by-Step BharatGen Playground Build Guide (Track 1)

Use this guide inside **BharatGen Playground Vision Studio** (`https://playground.bharatgen.com/vision/studio/build`) to wire the complete **PramaanSetu** workflow, stay safely inside your **1,000 free credits**, and execute all **20 pre-registered test cases** in `test_cases/`.

> **Critical Browser-Storage Reminder:** BharatGen Playground saves workflows in browser storage. Click **Download / Share → Copy as JSON** after every major edit and save a copy to `/Users/sitabjapal/patram_hackathon/pramaansetu_workflow.json`.

---

## 1. Credit Budget Plan (1,000 Free Starter Credits)

- **Model-calling steps per dossier:** 6 steps × 5 credits = **30 credits / dossier**
  - Step 1: `Split` + `Classify` (5 cr)
  - Step 2a: `Extract` Asset Proof (5 cr)
  - Step 2b: `Extract` Death Cert & Legal Heir / Succession / NOC (5 cr)
  - Step 2c: `Extract` Claimant KYC & Payout Cheque (5 cr)
  - Step 3: `Verify` Visual Traps & Legibility (5 cr)
  - Step 6: `Explain` Citizen & Clerk Action Slip + Draft Affidavit/NOC (5 cr)
- **FREE steps (`Check`, `Review`, `Decision`):** **0 credits**
- **Total for all 20 test cases (`TC-01`–`TC-20`):** `20 × 30 = 600 credits` → **400 free credits left** for debugging, Maker-edit re-runs, and recording your 3-minute demo video!
- **Page limit safety:** Every generated PDF in `test_cases/` is **3 to 4 pages** (well under Playground’s 8-page-per-step limit).

---

## 2. Exact Copy-Paste Prompts & JSON Schemas for Each Block

### Step 0: `Document` Input
- Name: `Claim Dossier PDF`
- Input: Upload 1 multi-page synthetic PDF (`TC-01` through `TC-20`, 3–4 pages each).

---

### Step 1: `Split` & `Classify` (5 credits)
**Allowed Labels / Prompt:**
```text
Split this multi-page Indian financial claim dossier by page and classify every page into EXACTLY ONE of the following document types:
- bank_passbook
- lic_policy_bond
- epfo_passbook
- death_certificate
- claimant_kyc_and_mandate
- legal_heir_certificate
- succession_certificate
- hospital_discharge_slip
- utility_electricity_bill
- other_irrelevant_document

Important:
- A hospital discharge summary stating a patient expired is NOT a death_certificate; classify it as hospital_discharge_slip.
- An electricity bill is utility_electricity_bill, NOT a legal_heir_certificate.
- Return exact page numbers for each detected document type.
```

---

### Step 2a: `Extract` — Asset Proof (`bank_passbook` / `lic_policy_bond` / `epfo_passbook`) (5 credits)
**Prompt & Output Schema:**
```text
Read the asset proof page (Bank Passbook, LIC Policy Bond, or EPFO Passbook). Pages may contain Hindi, Marathi, Bengali, Gujarati, or Telugu alongside English.
Extract ONLY what is clearly legible. If any field is heavily blurred, obscured, or unreadable, output the exact string "ILLEGIBLE" — NEVER guess or hallucinate a number or date. If a field is intentionally blank or crossed out, output null.

Return strict JSON with these exact keys:
{
  "asset_type": "BANK | LIC | EPFO",
  "institution_name": "string",
  "bank_category": "Commercial | Cooperative | null",
  "holder_name": "string or ILLEGIBLE",
  "father_or_spouse_name": "string or null",
  "holder_dob": "DD/MM/YYYY or null or ILLEGIBLE",
  "asset_id_number": "Account No / Policy No / UAN string or ILLEGIBLE",
  "open_or_issue_date": "DD/MM/YYYY or null",
  "last_txn_or_maturity_date": "DD/MM/YYYY or null",
  "claim_amount_inr": number_without_commas_or_null_or_ILLEGIBLE,
  "nominee_name": "string or null (null if blank or crossed out)",
  "nominee_status": "REGISTERED | BLANK | CROSSED_OUT",
  "nominee_dob": "DD/MM/YYYY or null"
}
```

---

### Step 2b: `Extract` — Death Certificate & Legal Heir / Succession / NOC (5 credits)
**Prompt & Output Schema:**
```text
Read the Municipal Death Certificate (CRS Form 6, bilingual regional+English) AND any attached Legal Heir Certificate, Co-Heir NOC, or Court Succession Certificate.
If a date, name, or number is occluded by an ink stamp or heavy blur and cannot be read with certainty, output "ILLEGIBLE" — NEVER guess.

Return strict JSON with these exact keys:
{
  "has_valid_death_certificate": true_or_false,
  "deceased_name": "string or null or ILLEGIBLE",
  "deceased_father_or_spouse": "string or null",
  "deceased_dob": "DD/MM/YYYY or null or ILLEGIBLE",
  "date_of_death": "DD/MM/YYYY or null or ILLEGIBLE",
  "death_cert_reg_no": "string or null",
  "death_cert_issue_date": "DD/MM/YYYY or null or ILLEGIBLE",
  "has_legal_heir_cert": true_or_false,
  "surviving_heirs_count": integer_or_0,
  "surviving_heir_names": ["list of strings"],
  "co_heir_noc_present": true_or_false,
  "co_heir_noc_signed_count": integer_or_0,
  "has_succession_certificate": true_or_false,
  "succession_cert_amount_inr": number_or_null,
  "has_guardianship_certificate": true_or_false
}
```

---

### Step 2c: `Extract` — Claimant KYC & Payout Bank Mandate (5 credits)
**Prompt & Output Schema:**
```text
Read the Claimant KYC card and the Cancelled Cheque / Payout Bank Mandate.
Return strict JSON with these exact keys:
{
  "claimant_name": "string or ILLEGIBLE",
  "claimant_relation": "string",
  "claimant_dob": "DD/MM/YYYY or null or ILLEGIBLE",
  "payout_bank_name": "string",
  "payout_account_holder_name": "string",
  "payout_account_number": "string",
  "payout_ifsc": "11-character uppercase string or null",
  "payout_account_status": "ACTIVE | CLOSED | INACTIVE | FROZEN"
}
```

---

### Step 3: `Verify` — Focused Visual Integrity & Abstention Check (5 credits)
**Prompt & Output Schema:**
```text
Perform a careful visual inspection across ALL pages of this claim dossier for clerical red flags. Do NOT guess occluded text.
Answer each check strictly as JSON:
{
  "municipal_stamp_present_on_death_cert": true_or_false,
  "claimant_signature_present": true_or_false,
  "nominee_box_blank_or_crossed": true_or_false,
  "any_critical_field_blurred_or_stamp_occluded": true_or_false,
  "occluded_or_blurred_fields": ["list exact field names e.g. policy_no, claim_amount, date_of_death"],
  "wrong_or_irrelevant_docs_detected": ["list e.g. hospital_discharge_slip, utility_electricity_bill"]
}
```

---

## 3. Step 4: The 12 FREE Deterministic `Check` Rules (0 Credits!)

Depending on whether BharatGen Playground’s `Check` node uses a **JavaScript/Python code editor** or **structured GUI rule rows**, use the reference implementation below verbatim.

### Complete Deterministic Check Code (JavaScript — easily adaptable to Python)
```javascript
// Inputs from Steps 1, 2a (asset), 2b (deathLegal), 2c (claimant), 3 (verify)
const TODAY = new Date("2026-12-22");

const DEFUNCT_MERGED_IFSC = {
  SYNB: "Canara Bank (merged 2020)",
  ORBC: "Punjab National Bank (merged 2020)",
  UTBI: "Punjab National Bank (merged 2020)",
  ALLA: "Indian Bank (merged 2020)",
  CORP: "Union Bank of India (merged 2020)",
  ANDB: "Union Bank of India (merged 2020)",
  VIJB: "Bank of Baroda (merged 2019)",
  BKDN: "Bank of Baroda (merged 2019)",
  SBBJ: "State Bank of India (merged 2017)",
  SBHY: "State Bank of India (merged 2017)",
  SBMY: "State Bank of India (merged 2017)",
  SBPB: "State Bank of India (merged 2017)",
  SBTR: "State Bank of India (merged 2017)",
};

const HONORIFICS = new Set([
  "shri", "smt", "kumari", "late", "mr", "mrs", "ms", "dr",
  "devi", "kumar", "lal", "prasad", "nath", "chandra", "bai", "ben", "bhai"
]);

function parseDMY(str) {
  if (!str || str === "ILLEGIBLE") return null;
  const m = String(str).match(/^(\d{2})\/(\d{2})\/(\d{4})$/);
  if (!m) return null;
  return new Date(`${m[3]}-${m[2]}-${m[1]}T00:00:00Z`);
}

function yearsBetween(d1, d2) {
  return (d2 - d1) / (365.25 * 24 * 3600 * 1000);
}

function monthsBetween(d1, d2) {
  return (d2 - d1) / (30.4375 * 24 * 3600 * 1000);
}

// 3-Tier Indian Name Matcher: "EXACT" | "FIXABLE_DRIFT" | "HARD_MISMATCH"
function compareIndianNames(a, b) {
  if (!a || !b || a === "ILLEGIBLE" || b === "ILLEGIBLE") return "ILLEGIBLE";
  const clean = s => s.toLowerCase().replace(/[^a-z\s]/g, " ").replace(/\s+/g, " ").trim();
  const ca = clean(a), cb = clean(b);
  if (ca === cb) return "EXACT";

  const tokA = ca.split(" "), tokB = cb.split(" ");
  // Check honorific/middle-name stripped equality (e.g. Sunita Sharma <-> Sunita Devi Sharma)
  const coreA = tokA.filter(t => !HONORIFICS.has(t));
  const coreB = tokB.filter(t => !HONORIFICS.has(t));
  if (coreA.join(" ") === coreB.join(" ")) return "FIXABLE_DRIFT";

  // Check initials expansion with matching surname (e.g. R K Verma <-> Ramesh Kumar Verma)
  const lastA = tokA[tokA.length - 1], lastB = tokB[tokB.length - 1];
  if (lastA === lastB && tokA.length === tokB.length) {
    const initialsOk = tokA.slice(0, -1).every((t, i) => {
      const o = tokB[i];
      return t === o || (t.length === 1 && o.startsWith(t)) || (o.length === 1 && t.startsWith(o));
    });
    if (initialsOk) return "FIXABLE_DRIFT";
  }

  // Subset token check with same surname (e.g. Sunita Sharma vs Sunita Kumari Sharma)
  if (lastA === lastB && (coreA.every(t => coreB.includes(t)) || coreB.every(t => coreA.includes(t)))) {
    return "FIXABLE_DRIFT";
  }

  return "HARD_MISMATCH";
}

function evaluatePramaanSetu(asset, deathLegal, claimant, verify) {
  const makerFlags = [];
  const legalFlags = [];
  const infoRoutes = [];
  let draftAffidavitNeeded = false;
  let draftNocNeeded = false;

  // R01: Completeness & Wrong Document Gate
  if (!deathLegal.has_valid_death_certificate) {
    makerFlags.push("R01: Missing valid Municipal Death Certificate (CRS Form 6). Hospital slips are not legal death proof.");
  }
  if (verify.wrong_or_irrelevant_docs_detected && verify.wrong_or_irrelevant_docs_detected.length > 0) {
    makerFlags.push(`R01: Wrong/irrelevant document detected: ${verify.wrong_or_irrelevant_docs_detected.join(", ")}.`);
  }

  // R02: Patram 1.5 Abstention & Visual Legibility Guard
  const criticalVals = [
    asset.asset_id_number, asset.claim_amount_inr, asset.holder_name,
    deathLegal.deceased_name, deathLegal.date_of_death, claimant.claimant_name
  ];
  if (verify.any_critical_field_blurred_or_stamp_occluded || criticalVals.includes("ILLEGIBLE")) {
    makerFlags.push(`R02: Patram Abstention triggered — blurred/occluded critical field(s): ${(verify.occluded_or_blurred_fields || []).join(", ") || "see extracted ILLEGIBLE values"}. Manual confirmation required.`);
  }

  // R03: Stamp & Signature Gate
  if (deathLegal.has_valid_death_certificate && !verify.municipal_stamp_present_on_death_cert) {
    makerFlags.push("R03: Missing Municipal Registrar seal/stamp on Death Certificate.");
  }
  if (!verify.claimant_signature_present) {
    makerFlags.push("R03: Claimant signature is missing/blank on claim declaration.");
  }

  // R05: 10-Year RBI DEAF & IRDAI SCWF Clock
  const lastDate = parseDMY(asset.last_txn_or_maturity_date);
  if (lastDate) {
    const yrs = yearsBetween(lastDate, TODAY);
    if (asset.asset_type === "BANK" && yrs >= 10) {
      infoRoutes.push(`R05: Dormant ${yrs.toFixed(1)} yrs (>=10 yrs) -> RBI DEA Fund (DEAF) Claim Route.`);
    } else if (asset.asset_type === "LIC" && yrs >= 10 && yrs <= 35) {
      infoRoutes.push(`R05: Unclaimed ${yrs.toFixed(1)} yrs (>=10 yrs) -> IRDAI Senior Citizens' Welfare Fund (SCWF) Recovery Route (within 25-yr claim window).`);
    } else if (asset.asset_type === "LIC" && yrs > 35) {
      legalFlags.push(`R05: LIC unclaimed >35 yrs (${yrs.toFixed(1)} yrs) — statutory SCWF 25-yr post-transfer window escalation.`);
    }
    // R06: 36-Month EPFO Inoperative Rule
    const mos = monthsBetween(lastDate, TODAY);
    if (asset.asset_type === "EPFO") {
      if (mos >= 36) {
        makerFlags.push(`R06: EPFO account inoperative for ${Math.floor(mos)} months (>=36 mo) -> Regional Office offline scrutiny + Composite Forms 20/10D/5IF required.`);
      } else {
        infoRoutes.push("R06: Active EPFO account -> Composite Death Claim Forms 20 (PF) + 10D (Pension) + 5IF (EDLI).");
      }
    }
  }

  // R04: RBI 2025 Nominee & Rs 15L / Rs 5L Simplified Threshold Engine (Banks)
  const hasNominee = asset.nominee_status === "REGISTERED" && !!asset.nominee_name && !verify.nominee_box_blank_or_crossed;
  if (asset.asset_type === "BANK") {
    const amt = Number(asset.claim_amount_inr);
    const limit = asset.bank_category === "Cooperative" ? 500000 : 1500000;
    if (hasNominee) {
      infoRoutes.push("R04: RBI 2025 Fast-Track Nominee Route — Bank CANNOT demand Indemnity Bond or Court Succession Certificate. Mandatory 15-day SLA.");
    } else if (!isNaN(amt) && amt <= limit) {
      infoRoutes.push(`R04: RBI 2025 Simplified No-Nominee Route (Rs ${amt.toLocaleString("en-IN")} <= Rs ${limit.toLocaleString("en-IN")} ${asset.bank_category || "Commercial"} Bank cap) — NO Court Succession Certificate needed. 15-day SLA.`);
      if (!deathLegal.has_legal_heir_cert && !deathLegal.has_succession_certificate) {
        makerFlags.push("R04/R01: No-nominee simplified claim missing Legal Heir Certificate / Family Affidavit.");
      }
    } else if (!isNaN(amt) && amt > limit) {
      if (deathLegal.has_succession_certificate) {
        infoRoutes.push(`R04: High-Value No-Nominee Claim (> Rs ${limit.toLocaleString("en-IN")}) — Court Succession Certificate verified. 15-day SLA.`);
      } else {
        legalFlags.push(`R04: Claim Rs ${amt.toLocaleString("en-IN")} exceeds RBI 2025 simplified cap (Rs ${limit.toLocaleString("en-IN")} for ${asset.bank_category || "Commercial"} Bank) with NO nominee -> Court Succession Certificate / Probated Will MANDATORY.`);
      }
    }
  }

  // R07: 3-Tier Indian Name Reconciliation
  const deceasedMatch = compareIndianNames(asset.holder_name, deathLegal.deceased_name);
  if (deceasedMatch === "FIXABLE_DRIFT") {
    makerFlags.push(`R07-Tier2: Fixable Indian name/initials drift on Deceased ("${asset.holder_name}" vs "${deathLegal.deceased_name}") -> Attach Notarized One-and-Same-Person Joint Affidavit.`);
    draftAffidavitNeeded = true;
  } else if (deceasedMatch === "HARD_MISMATCH") {
    legalFlags.push(`R07-Tier3: HARD IDENTITY CONFLICT — Asset holder ("${asset.holder_name}") does NOT match Death Certificate ("${deathLegal.deceased_name}").`);
  }

  if (hasNominee) {
    const nomMatch = compareIndianNames(asset.nominee_name, claimant.claimant_name);
    if (nomMatch === "FIXABLE_DRIFT") {
      makerFlags.push(`R07-Tier2: Fixable honorific/name drift on Nominee ("${asset.nominee_name}" vs Claimant KYC "${claimant.claimant_name}") -> Attach Notarized One-and-Same-Person Joint Affidavit.`);
      draftAffidavitNeeded = true;
    } else if (nomMatch === "HARD_MISMATCH") {
      legalFlags.push(`R07-Tier3: Claimant ("${claimant.claimant_name}") does NOT match Registered Nominee ("${asset.nominee_name}").`);
    }
  }

  // R08: DOB & Chronology Fraud Guard
  const dobAsset = parseDMY(asset.holder_dob);
  const dobDeath = parseDMY(deathLegal.deceased_dob);
  const openDate = parseDMY(asset.open_or_issue_date);
  const dod = parseDMY(deathLegal.date_of_death);
  const dcIssue = parseDMY(deathLegal.death_cert_issue_date);

  if (dobAsset && dobDeath && dobAsset.getTime() !== dobDeath.getTime()) {
    legalFlags.push(`R08: DOB CONFLICT — Asset record (${asset.holder_dob}) vs Death Certificate (${deathLegal.deceased_dob}).`);
  }
  if (dod && dcIssue && dcIssue < dod) {
    legalFlags.push(`R08: IMPOSSIBLE CHRONOLOGY — Death Certificate issued (${deathLegal.death_cert_issue_date}) BEFORE Date of Death (${deathLegal.date_of_death})!`);
  }
  if (openDate && dod && dod < openDate) {
    legalFlags.push(`R08: IMPOSSIBLE CHRONOLOGY — Date of Death (${deathLegal.date_of_death}) precedes Account/Policy opening (${asset.open_or_issue_date}).`);
  }

  // R09: Minor Beneficiary Guardianship Check
  const cDob = parseDMY(claimant.claimant_dob);
  if (cDob) {
    const age = yearsBetween(cDob, TODAY);
    if (age < 18 && !deathLegal.has_guardianship_certificate) {
      makerFlags.push(`R09: Claimant is a MINOR (Age ${Math.floor(age)}) — Guardianship Certificate is mandatory before payout.`);
    }
  }

  // R10: Multi-Heir Co-Heir NOC Completeness Check
  if (!hasNominee && deathLegal.has_legal_heir_cert && deathLegal.surviving_heirs_count > 1) {
    const needed = deathLegal.surviving_heirs_count - 1;
    if (!deathLegal.co_heir_noc_present || (deathLegal.co_heir_noc_signed_count || 0) < needed) {
      makerFlags.push(`R10: Legal Heir Certificate lists ${deathLegal.surviving_heirs_count} surviving heirs, but Co-Heir NOCs from ${needed} non-claiming heir(s) are missing.`);
      draftNocNeeded = true;
    }
  }

  // R11: Defunct Merged-PSU-Bank IFSC Detector
  const ifsc = (claimant.payout_ifsc || "").toUpperCase().trim();
  const ifscRegex = /^[A-Z]{4}0[A-Z0-9]{6}$/;
  if (!ifscRegex.test(ifsc)) {
    makerFlags.push(`R11: Invalid payout IFSC format ("${ifsc}").`);
  } else {
    const prefix = ifsc.slice(0, 4);
    if (DEFUNCT_MERGED_IFSC[prefix]) {
      makerFlags.push(`R11: Defunct merged-bank IFSC "${ifsc}" (${prefix}) detected! Must update to new ${DEFUNCT_MERGED_IFSC[prefix]} IFSC or NEFT payout will bounce.`);
    }
  }

  // R12: Payout Mandate Ownership & Active Status Check
  if (claimant.payout_account_status && claimant.payout_account_status !== "ACTIVE") {
    makerFlags.push(`R12: Payout bank account status is "${claimant.payout_account_status}" (must be ACTIVE).`);
  }
  if (compareIndianNames(claimant.claimant_name, claimant.payout_account_holder_name) === "HARD_MISMATCH") {
    makerFlags.push(`R12: Payout cheque holder ("${claimant.payout_account_holder_name}") does not match Claimant ("${claimant.claimant_name}").`);
  }

  // Terminal Decision
  let decision = "READY TO SUBMIT";
  if (legalFlags.length > 0) decision = "LEGAL / FRAUD ESCALATION";
  else if (makerFlags.length > 0) decision = "MAKER REVIEW";

  return {
    decision,
    statutory_routes: infoRoutes,
    maker_flags: makerFlags,
    legal_flags: legalFlags,
    draft_affidavit_needed: draftAffidavitNeeded,
    draft_noc_needed: draftNocNeeded,
  };
}
```

---

## 4. Step 5: `Review` & `Decision` Routing (0 Credits!)

Configure two conditional `Review` branches coming out of `Check`:
1. **`decision == "READY TO SUBMIT"`** → Straight to terminal **`Decision: READY TO SUBMIT`** (0 human touches — proves we rarely flag clean cases!).
2. **`decision == "MAKER REVIEW"`** → **`Review: Branch / CSC Maker Clerk`** (shows flagged fields + page evidence; clerk can edit an illegible field or attach corrected IFSC/affidavit confirmation → **re-runs `Check` live!**).
3. **`decision == "LEGAL / FRAUD ESCALATION"`** → **`Review: Legal / Compliance Checker`** (high-risk >₹15L no-nominee, DOB/identity fraud, or tampered chronology).

---

## 5. Step 6: `Explain` — Citizen & Clerk Action Slip + Auto-Drafted Fix Text (5 credits)

**Copy-Paste Prompt for `Explain`:**
```text
You are PramaanSetu, a polite, crystal-clear Senior Citizen & Bank Clerk Assistant in India.
Using ONLY the extracted JSON and deterministic Check results (never invent facts or amounts), produce a concise "PRE-SUBMISSION CLAIM AUDIT & RIGHTS SLIP" with these exact 4 sections:

1. VERDICT & STATUTORY ROUTE:
   State the exact Decision (READY TO SUBMIT / MAKER REVIEW / LEGAL ESCALATION) and the exact Indian statutory route (RBI 2025 Nominee Fast-Track, RBI 2025 Simplified <= Rs 15L/5L, RBI DEAF >10 Yr, IRDAI SCWF >10 Yr, or EPFO Composite Forms 20/10D/5IF).

2. YOUR STATUTORY RIGHTS & TIMELINE:
   - For Bank claims: explicitly state that under RBI 2025 Deceased Customer Claim Directions, complete claims must be settled within 15 calendar days (else Bank Rate + 4% p.a. penalty interest), and explicitly state whether a Court Succession Certificate is NOT legally required.
   - For LIC/SCWF: remind the family that SCWF funds remain claimable for 25 years after transfer.
   - For EPFO: list Composite Forms 20 (PF), 10D (Monthly Pension), and 5IF (EDLI Insurance).

3. EXACT ACTION CHECKLIST (BEFORE VISITING THE BRANCH):
   List every triggered Check flag as plain, numbered steps. If Patram abstained on a blurred/occluded field, clearly ask the clerk/citizen to visually confirm that exact field from the original paper document.

4. READY-TO-PRINT FIX DRAFT (ONLY IF NEEDED):
   - If `draft_affidavit_needed` is true: write a ready-to-notarize 4-line "ONE AND THE SAME PERSON JOINT AFFIDAVIT" paragraph pre-filled with the exact two name variants, father/spouse name, and Account/Policy/UAN number.
   - If `draft_noc_needed` is true: write a ready-to-sign 4-line "CO-HEIR NO-OBJECTION DECLARATION (NOC)" paragraph pre-filled with the non-claiming heirs' names authorizing payout to the claimant.
   - If neither is needed, write: "No extra legal draft required — dossier is ready to file."
```

---

## 6. Execution & Recording Checklist (Before Submitting on HackerEarth)

1. Sign in to `https://playground.bharatgen.com/vision/studio/build` and wire Steps 0–6 above.
2. Test on **1 clean case (`TC-01`)** and **1 trap case (`TC-13`)** first (~60 credits) to verify every Check rule fires accurately.
3. Download your workflow JSON immediately to `/Users/sitabjapal/patram_hackathon/pramaansetu_workflow.json`.
4. Run all **20 pre-registered PDFs** (`TC-01` through `TC-20`) and record actual verdicts in `test_cases/expected_outcomes.csv` and `test_cases/RESULTS_TABLE_TEMPLATE.md` (**do not hide failures** — document any Patram extraction edge case honestly in your 2-page write-up!).
5. Record your **≤ 3-minute demo video** showing `TC-02` (clean ₹11.5L simplified), `TC-13` (DEAF + defunct Syndicate Bank IFSC), and `TC-16` (heavy blur triggering safe Patram Abstention + Maker Review live edit).
