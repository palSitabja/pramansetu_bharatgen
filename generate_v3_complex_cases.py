#!/usr/bin/env python3
"""
PramaanSetu v3 — Generates 5 Additional Complex Real-World Indian Claim Dossiers (TC-21 to TC-25):
  TC-21 (Clean - HI+EN): Commercial Bank "Either or Survivor" (E/S) Joint Account Rs 22L (>15L, blank nominee)
                         -> RBI 2025 Survivorship Fast-Track (NO Court Succession Cert needed!)
  TC-22 (Maker - MR+EN): Commercial Bank FD Rs 12L with Active Rs 3.5L OD Lien + Safe Deposit Locker
                         -> Computes Net Payable Rs 8.5L + Lien Deduction Flag + RBI 2025 Rs 5,000/day Locker SLA
  TC-23 (Legal - GU+EN): LIC Early Death Claim (<3 yrs from policy issue, Sec 45) + Accidental Death (Missing FIR/PMR)
                         -> Triggers Section 45 Early-Claim Investigation + Mandatory Police FIR/PMR + DAB Rider Notice
  TC-24 (Legal - BN+EN): LIC Policy Actively Assigned to Housing Loan Bank (HDFC Collateral) without Re-Assignment NOC
                         -> Hard Block: Assignee Bank holds first legal charge over family nominee
  TC-25 (Legal - TE+EN): EPFO Para 61 Post-Marriage Nominee Invalidation (Brother nominated in 2012 before 2016 marriage;
                         Wife on Legal Heir Cert) + Unseeded Aadhaar UAN -> Widow Priority & Offline RO Scrutiny
"""

import csv
import html
import subprocess
import tempfile
from pathlib import Path
from pypdf import PdfReader

import generate_test_cases as g

BASE_DIR = Path("/Users/sitabjapal/patram_hackathon")
OUT_DIR = BASE_DIR / "test_cases"


def render_v3_bank_passbook(tc: dict) -> str:
    reg = g.REGIONAL[tc["lang"]]
    a = tc["asset"]
    aged = "aged" if a.get("aged", True) else ""
    nom_html = '<span style="color:#999;">[ LEFT BLANK / NOT REGISTERED ]</span>' if a["nominee"] == "BLANK" else html.escape(a["nominee"])
    lien_html = f'<span class="red-warn">ACTIVE LIEN / OD AGAINST FD: Rs. {a["lien_amount"]:,}</span>' if a.get("has_lien") else 'NONE (Rs. 0)'
    locker_html = f'<span class="red-warn">YES — Safe Deposit Locker No. {a["locker_no"]} Linked (RBI 2025 15-Day Inventory SLA: Rs. 5,000/day Penalty)</span>' if a.get("has_locker") else 'NO'
    joint_html = f'<b>{html.escape(a["joint_holder"])}</b> (Surviving Joint Holder)' if a.get("joint_holder") else 'N/A (Single Holder)'

    return f"""
    <div class="page {aged}">
      <div class="frame">
        <div>
          <div class="hdr">
            <div class="govt">{html.escape(a["bank_bilingual"])}</div>
            <h1>{html.escape(a["bank_name"])}</h1>
            <div class="sub">{reg["bank_sub"]} · {html.escape(a["branch"])} ({a["bank_type"]} Bank)</div>
            <div class="badge">ACCOUNT TYPE: {a["account_type"]} · IFSC: {a["branch_ifsc"]}</div>
          </div>

          <table class="kv">
            <tr><th>Primary Account Holder Name</th><td><b>{html.escape(a["holder_name"])}</b></td></tr>
            <tr><th>Joint Account Holder (if any)</th><td>{joint_html}</td></tr>
            <tr><th>Mode of Operation / संचालन का तरीका</th><td><b>{html.escape(a["mode"])}</b></td></tr>
            <tr><th>Date of Birth (Primary Holder)</th><td>{a["holder_dob"]}</td></tr>
            <tr><th>Account Number / खाता संख्या</th><td class="mono">{a["account_no"]}</td></tr>
            <tr><th>Account Opening Date</th><td>{a["open_date"]}</td></tr>
            <tr><th>Last Customer Transaction Date</th><td><b>{a["last_txn_date"]}</b></td></tr>
            <tr><th>Registered Nominee / नामांकित व्यक्ति</th><td>{nom_html}</td></tr>
            <tr><th>Gross Deposit / Closing Balance</th><td class="mono"><b>Rs. {a["amount"]:,}</b></td></tr>
            <tr><th>Active Lien / Loan Against FD</th><td>{lien_html}</td></tr>
            <tr><th>Safe Deposit Locker Linked?</th><td>{locker_html}</td></tr>
          </table>
        </div>
        <div>
          <div class="sig-row">
            <div class="sig-box"><div class="sig-line">{g.svg_signature("Branch Manager")}</div>Branch Manager / शाखा प्रबंधक</div>
            <div class="sig-box"><div class="sig-line">Date Checked: 22/12/2026</div>Passbook &amp; Lien Extract</div>
          </div>
          <div class="stamp" style="right:20mm;bottom:25mm;">{g.svg_stamp(a["bank_short"], "BRANCH SEAL", a["branch_code"], "#1c4e80", -12)}</div>
          {g.footer_html(tc["id"], "Bank Passbook (v3 Complex Factor)")}
        </div>
      </div>
    </div>
    """


def render_v3_lic_bond(tc: dict) -> str:
    reg = g.REGIONAL[tc["lang"]]
    a = tc["asset"]
    assign_html = f'<span class="red-warn">ASSIGNED TO {html.escape(a["assignee_name"])} (Active Housing Loan Collateral — No Re-Assignment NOC Attached)</span>' if a.get("assigned_to_loan") else 'UNASSIGNED (Clear Title)'
    loan_html = f'<span class="red-warn">Rs. {a["policy_loan"]:,} (Outstanding Policy Loan)</span>' if a.get("policy_loan", 0) > 0 else 'Rs. 0 (Nil)'
    return f"""
    <div class="page aged">
      <div class="frame-double">
        <div>
          <div class="hdr" style="border-bottom-color:#6b4c1e;">
            <div class="govt" style="color:#6b4c1e;">{reg["lic_header"]}</div>
            <h1 style="color:#4a2c0a;">POLICY SCHEDULE / बीमा पॉलिसी बॉन्ड</h1>
            <div class="sub">Divisional Office: {html.escape(a["division"])} · Branch Code: {a["branch_code"]}</div>
            <div class="badge" style="border-color:#6b4c1e;background:#fcf3cf;">PLAN: {html.escape(a["plan"])}</div>
          </div>
          <table class="kv">
            <tr><th>Policy Number / पॉलिसी संख्या</th><td class="mono"><b>{a["policy_no"]}</b></td></tr>
            <tr><th>Name of Life Assured / बीमित व्यक्ति</th><td><b>{html.escape(a["holder_name"])}</b></td></tr>
            <tr><th>Father's / Spouse's Name</th><td>{html.escape(a["father_spouse"])}</td></tr>
            <tr><th>Date of Birth (Life Assured)</th><td>{a["holder_dob"]}</td></tr>
            <tr><th>Date of Commencement (Policy Issue Date)</th><td><b>{a["open_date"]}</b></td></tr>
            <tr><th>Last Premium / Maturity Date</th><td>{a["last_txn_date"]}</td></tr>
            <tr><th>Gross Sum Assured + Accrued Payable</th><td class="mono"><b>Rs. {a["amount"]:,}</b></td></tr>
            <tr><th>Outstanding Policy Loan</th><td>{loan_html}</td></tr>
            <tr><th>Policy Assignment Status (Sec. 38)</th><td>{assign_html}</td></tr>
            <tr><th>Nominee u/s 39 of Insurance Act</th><td><b>{html.escape(a["nominee"])}</b> (Relation: {html.escape(a["nominee_relation"])})</td></tr>
            <tr><th>Claim Cause of Death Reported</th><td><b>{html.escape(a["cause_of_death"])}</b></td></tr>
            <tr><th>Police FIR / Post-Mortem Attached?</th><td><b>{a["fir_attached"]}</b></td></tr>
          </table>
        </div>
        <div>
          <div class="sig-row">
            <div class="sig-box"><div class="sig-line">{g.svg_signature("Sr. Divisional Manager")}</div>For Life Insurance Corporation of India</div>
            <div class="sig-box"><div class="sig-line">Revenue Stamp Affixed</div>Original Policy Bond Schedule (Part-A)</div>
          </div>
          <div class="stamp" style="right:20mm;bottom:25mm;">{g.svg_stamp("LIC OF INDIA", a["branch_code"], "POLICY SEAL", "#7d3c98", -10)}</div>
          {g.footer_html(tc["id"], "LIC Policy Bond (v3 Complex Factor)")}
        </div>
      </div>
    </div>
    """


def render_v3_epfo_passbook(tc: dict) -> str:
    reg = g.REGIONAL[tc["lang"]]
    a = tc["asset"]
    return f"""
    <div class="page">
      <div class="frame">
        <div>
          <div class="hdr">
            <div class="govt">{reg["epfo_header"]}</div>
            <h1>EPF MEMBER PASSBOOK &amp; NOMINATION RECORD</h1>
            <div class="sub">Ministry of Labour &amp; Employment, Govt. of India · Regional Office: {html.escape(a["regional_office"])}</div>
            <div class="badge">UAN: {a["uan"]} · MEMBER ID: {a["member_id"]}</div>
          </div>
          <table class="kv">
            <tr><th>Member Name (EPFO Record)</th><td><b>{html.escape(a["holder_name"])}</b></td></tr>
            <tr><th>Father's / Spouse's Name</th><td>{html.escape(a["father_spouse"])}</td></tr>
            <tr><th>Date of Birth (Member)</th><td>{a["holder_dob"]}</td></tr>
            <tr><th>Date of Joining / EPS-95 Service</th><td>{a["open_date"]} (Total EPS-95 Service: <b>{a["eps_years"]} Years</b>)</td></tr>
            <tr><th>Last Contribution Date</th><td><b>{a["last_txn_date"]}</b></td></tr>
            <tr><th>Aadhaar-UAN KYC Seeding Status</th><td><span class="red-warn">{a["aadhaar_seeded"]}</span></td></tr>
            <tr><th>Form-2 Nominee on Record</th><td><b>{html.escape(a["nominee"])}</b> (Relation: <b>{html.escape(a["nominee_relation"])}</b>)</td></tr>
            <tr><th>Nomination Date &amp; Marital Status Note</th><td><span class="red-warn">{html.escape(a["nomination_note"])}</span></td></tr>
            <tr><th>Total PF Balance Payable</th><td class="mono"><b>Rs. {a["amount"]:,}</b></td></tr>
          </table>
        </div>
        <div>
          <div class="sig-row">
            <div class="sig-box"><div class="sig-line">{g.svg_signature("APFC Accounts")}</div>Assistant PF Commissioner (Synthetic Extract)</div>
            <div class="sig-box"><div class="sig-line">Generated: 22/12/2026</div>EPFO Member Passbook</div>
          </div>
          <div class="stamp" style="right:20mm;bottom:25mm;">{g.svg_stamp("EPFO INDIA", a["ro_code"], "REGIONAL OFFICE", "#196f3d", -11)}</div>
          {g.footer_html(tc["id"], "EPFO Passbook (v3 Complex Factor)")}
        </div>
      </div>
    </div>
    """


def build_v3_cases():
    return [
        {
            "id": "TC-21",
            "slug": "clean_bank_either_or_survivor_22L_no_nominee",
            "group": "v3 Real-World Bank Rule (Clean)",
            "lang": "HI",
            "asset_type": "BANK",
            "description": "Commercial Bank Rs 22L (>Rs 15L!) with BLANK nominee BUT Mode='Either or Survivor' & surviving joint holder claims -> RBI 2025 Survivorship Fast-Track (NO Succession Cert needed!)",
            "expected_verdict": "READY TO SUBMIT",
            "expected_route": "RBI 2025 Either-or-Survivor (E/S) Fast-Track (No Court Succession Cert Needed Even >Rs 15L)",
            "expected_rules": "NONE (All Checks Passed — E/S Survivorship Override)",
            "asset": {
                "bank_name": "State Bank of India",
                "bank_bilingual": "भारतीय स्टेट बैंक / STATE BANK OF INDIA",
                "bank_short": "SBI NOIDA",
                "bank_type": "Commercial",
                "branch": "Sector 18 Main Branch, Noida",
                "branch_code": "NOI-4041",
                "branch_ifsc": "SBIN0004041",
                "account_type": "Joint Savings + Term Deposit",
                "holder_name": "Ashok Kumar Bansal",
                "joint_holder": "Renu Bansal",
                "mode": "Either or Survivor",
                "holder_dob": "14/02/1951",
                "account_no": "SYN-SBI-404100992",
                "open_date": "10/06/2012",
                "last_txn_date": "18/08/2025",
                "nominee": "BLANK",
                "amount": 2200000,
                "has_lien": False,
                "lien_amount": 0,
                "has_locker": False,
                "aged": False,
            },
            "death_cert": {
                "deceased_name": "Ashok Kumar Bansal",
                "father_spouse": "Late Radheshyam Bansal",
                "deceased_dob": "14/02/1951",
                "dod": "11/10/2026",
                "place": "Noida, Uttar Pradesh",
                "reg_no": "UP-NOI-2026-90412",
                "issue_date": "20/10/2026",
                "address": "A-42 Sector 15, Noida, UP",
            },
            "claimant": {
                "name": "Renu Bansal",
                "relation": "Wife (Surviving Joint Account Holder — Either or Survivor)",
                "dob": "22/07/1956",
                "synth_id": "SYNTH-KYC-0021 / XXXX-XXXX-1021",
                "address": "A-42 Sector 15, Noida, UP",
            },
            "mandate": {
                "bank_name": "State Bank of India",
                "branch": "Sector 18, Noida",
                "ifsc": "SBIN0004041",
                "acct_holder": "Renu Bansal",
                "acct_no": "SYN-PAY-90011021",
                "micr": "110002412",
                "status": "ACTIVE",
            },
        },
        {
            "id": "TC-22",
            "slug": "trap_bank_fd_lien_and_locker_sla_MR",
            "group": "v3 Real-World Bank Trap",
            "lang": "MR",
            "asset_type": "BANK",
            "description": "Marathi+English Bank FD Rs 12L with ACTIVE Rs 3.5L OD Lien (Net Payable Rs 8.5L) + Safe Deposit Locker Linked (RBI 2025 Rs 5,000/day 15-Day Locker SLA)",
            "expected_verdict": "MAKER REVIEW",
            "expected_route": "RBI 2025 Nominee Claim — Active OD Lien Deduction (Net Rs 8.5L) + Locker Inventory SLA (Rs 5,000/day Penalty)",
            "expected_rules": "B02 (Active Lien/OD Deduction: Net Payable Rs 8.5L), B03 (Safe Deposit Locker 15-Day SLA)",
            "asset": {
                "bank_name": "Bank of Maharashtra",
                "bank_bilingual": "बँक ऑफ महाराष्ट्र / BANK OF MAHARASHTRA",
                "bank_short": "BOM PUNE",
                "bank_type": "Commercial",
                "branch": "Deccan Gymkhana, Pune",
                "branch_code": "PNQ-0043",
                "branch_ifsc": "MAHB0000043",
                "account_type": "Term Deposit + Safe Deposit Locker",
                "holder_name": "Madhukar Ganesh Joshi",
                "joint_holder": None,
                "mode": "Single",
                "holder_dob": "08/09/1948",
                "account_no": "SYN-MAHB-00430077",
                "open_date": "15/07/2014",
                "last_txn_date": "20/03/2025",
                "nominee": "Anjali Madhukar Joshi",
                "amount": 1200000,
                "has_lien": True,
                "lien_amount": 350000,
                "has_locker": True,
                "locker_no": "LKR-PNQ-418",
                "aged": True,
            },
            "death_cert": {
                "deceased_name": "Madhukar Ganesh Joshi",
                "father_spouse": "Late Ganesh Joshi",
                "deceased_dob": "08/09/1948",
                "dod": "05/11/2026",
                "place": "Pune, Maharashtra",
                "reg_no": "MH-PMC-2026-88121",
                "issue_date": "14/11/2026",
                "address": "18 Prabhat Road, Pune, MH",
            },
            "claimant": {
                "name": "Anjali Madhukar Joshi",
                "relation": "Wife (Registered Nominee)",
                "dob": "12/04/1954",
                "synth_id": "SYNTH-KYC-0022 / XXXX-XXXX-1022",
                "address": "18 Prabhat Road, Pune, MH",
            },
            "mandate": {
                "bank_name": "Bank of Maharashtra",
                "branch": "Deccan Gymkhana, Pune",
                "ifsc": "MAHB0000043",
                "acct_holder": "Anjali Madhukar Joshi",
                "acct_no": "SYN-PAY-90011022",
                "micr": "411014003",
                "status": "ACTIVE",
            },
        },
        {
            "id": "TC-23",
            "slug": "trap_lic_sec45_early_claim_accidental_no_fir_GU",
            "group": "v3 Real-World LIC Trap",
            "lang": "GU",
            "asset_type": "LIC",
            "description": "Gujarati+English LIC Section 45 Early Death Claim (14 months after issue <3 yrs) + Accidental Death with NO Police FIR/Post-Mortem",
            "expected_verdict": "LEGAL / FRAUD ESCALATION",
            "expected_route": "LIC Section 45 Early-Claim Investigation (<3 Yrs) + Accidental Death Police FIR/PMR Mandatory (DAB Eligible)",
            "expected_rules": "L02 (Section 45 Early Claim <3 Yrs), L03 (Accidental Death Missing Police FIR/Post-Mortem)",
            "asset": {
                "division": "Vadodara Divisional Office",
                "branch_code": "LIC-852",
                "plan": "Jeevan Umang with DAB Rider (Table 945)",
                "policy_no": "SYN-LIC-852661042",
                "holder_name": "Jayeshkumar Natvarlal Shah",
                "father_spouse": "Late Natvarlal Shah",
                "holder_dob": "19/04/1975",
                "open_date": "15/06/2025",
                "last_txn_date": "15/06/2026",
                "amount": 1500000,
                "policy_loan": 0,
                "assigned_to_loan": False,
                "assignee_name": "",
                "nominee": "Kiranben Jayeshkumar Shah",
                "nominee_relation": "Wife",
                "cause_of_death": "Accidental (Highway Road Accident)",
                "fir_attached": "NO — Police FIR & Post-Mortem Report Not Attached",
            },
            "death_cert": {
                "deceased_name": "Jayeshkumar Natvarlal Shah",
                "father_spouse": "Late Natvarlal Shah",
                "deceased_dob": "19/04/1975",
                "dod": "20/08/2026",
                "place": "Vadodara, Gujarat",
                "reg_no": "GJ-VMC-2026-41209",
                "issue_date": "01/09/2026",
                "address": "Alkapuri, Vadodara, GJ",
            },
            "claimant": {
                "name": "Kiranben Jayeshkumar Shah",
                "relation": "Wife (Registered Nominee)",
                "dob": "11/08/1979",
                "synth_id": "SYNTH-KYC-0023 / XXXX-XXXX-1023",
                "address": "Alkapuri, Vadodara, GJ",
            },
            "mandate": {
                "bank_name": "HDFC Bank",
                "branch": "Alkapuri, Vadodara",
                "ifsc": "HDFC0000147",
                "acct_holder": "Kiranben Jayeshkumar Shah",
                "acct_no": "SYN-PAY-90011023",
                "micr": "390240002",
                "status": "ACTIVE",
            },
        },
        {
            "id": "TC-24",
            "slug": "trap_lic_assigned_to_housing_loan_BN",
            "group": "v3 Real-World LIC Trap",
            "lang": "BN",
            "asset_type": "LIC",
            "description": "Bengali+English LIC Policy Actively Assigned to HDFC Housing Loan (Sec 38) + Rs 1.2L Policy Loan — Family Nominee Blocked Without Re-Assignment NOC",
            "expected_verdict": "LEGAL / FRAUD ESCALATION",
            "expected_route": "Blocked — LIC Policy Assigned to Loan Bank (Sec 38); Assignee Has First Charge Until Re-Assignment NOC",
            "expected_rules": "L01 (Active Policy Assignment Lock), L04 (Policy Loan Deduction Rs 1.2L)",
            "asset": {
                "division": "Howrah Divisional Office",
                "branch_code": "LIC-429",
                "plan": "Jeevan Anand (Table 149)",
                "policy_no": "SYN-LIC-429804115",
                "holder_name": "Tapas Kumar Banerjee",
                "father_spouse": "Late Amal Kumar Banerjee",
                "holder_dob": "04/11/1962",
                "open_date": "10/02/2011",
                "last_txn_date": "10/02/2025",
                "amount": 920000,
                "policy_loan": 120000,
                "assigned_to_loan": True,
                "assignee_name": "HDFC Housing Finance Ltd.",
                "nominee": "Mitali Banerjee",
                "nominee_relation": "Wife",
                "cause_of_death": "Natural (Cardiac Arrest)",
                "fir_attached": "N/A (Natural Death)",
            },
            "death_cert": {
                "deceased_name": "Tapas Kumar Banerjee",
                "father_spouse": "Late Amal Kumar Banerjee",
                "deceased_dob": "04/11/1962",
                "dod": "14/09/2026",
                "place": "Howrah, West Bengal",
                "reg_no": "WB-HMC-2026-30811",
                "issue_date": "24/09/2026",
                "address": "Shibpur, Howrah, WB",
            },
            "claimant": {
                "name": "Mitali Banerjee",
                "relation": "Wife (Nominee)",
                "dob": "19/03/1967",
                "synth_id": "SYNTH-KYC-0024 / XXXX-XXXX-1024",
                "address": "Shibpur, Howrah, WB",
            },
            "mandate": {
                "bank_name": "State Bank of India",
                "branch": "Shibpur, Howrah",
                "ifsc": "SBIN0001674",
                "acct_holder": "Mitali Banerjee",
                "acct_no": "SYN-PAY-90011024",
                "micr": "700002154",
                "status": "ACTIVE",
            },
        },
        {
            "id": "TC-25",
            "slug": "trap_epfo_para61_marriage_invalid_nominee_TE",
            "group": "v3 Real-World EPFO Trap",
            "lang": "TE",
            "asset_type": "EPFO",
            "description": "Telugu+English EPFO Para 61 Trap: Brother nominated in 2012 BEFORE 2016 marriage (Widow listed on Heir Cert!) + Unseeded Aadhaar UAN",
            "expected_verdict": "LEGAL / FRAUD ESCALATION",
            "expected_route": "Blocked — EPF Para 61 Post-Marriage Invalidation of Pre-Marriage Brother Nomination (Widow Has Priority) + Unseeded UAN",
            "expected_rules": "P01 (EPF Para 61 Marriage Invalidates Non-Family Nominee), P02 (Unseeded Aadhaar UAN Offline RO Scrutiny)",
            "asset": {
                "regional_office": "EPFO Regional Office, Hyderabad Barkatpura",
                "ro_code": "TS-HYD",
                "uan": "SYN-UAN-1008842109",
                "member_id": "TSHYD00519200000088",
                "holder_name": "Karthik Reddy Palle",
                "father_spouse": "Late Ram Reddy Palle",
                "holder_dob": "11/06/1986",
                "open_date": "01/08/2011",
                "eps_years": 14,
                "last_txn_date": "31/08/2026",
                "aadhaar_seeded": "NOT SEEDED (Aadhaar-UAN Offline KYC Required)",
                "nominee": "Ramesh Reddy Palle",
                "nominee_relation": "Brother",
                "nomination_note": "Nominated on 14/03/2012 (BEFORE Marriage in 2016 — Member subsequently married Sravani Reddy Palle)",
                "amount": 1180000,
            },
            "death_cert": {
                "deceased_name": "Karthik Reddy Palle",
                "father_spouse": "Late Ram Reddy Palle",
                "deceased_dob": "11/06/1986",
                "dod": "18/09/2026",
                "place": "Hyderabad, Telangana",
                "reg_no": "TS-GHMC-2026-99142",
                "issue_date": "27/09/2026",
                "address": "Madhapur, Hyderabad, TS",
            },
            "claimant": {
                "name": "Ramesh Reddy Palle",
                "relation": "Brother (Pre-Marriage Form-2 Nominee)",
                "dob": "04/02/1983",
                "synth_id": "SYNTH-KYC-0025 / XXXX-XXXX-1025",
                "address": "Madhapur, Hyderabad, TS",
            },
            "mandate": {
                "bank_name": "ICICI Bank",
                "branch": "Madhapur, Hyderabad",
                "ifsc": "ICIC0000244",
                "acct_holder": "Ramesh Reddy Palle",
                "acct_no": "SYN-PAY-90011025",
                "micr": "500229012",
                "status": "ACTIVE",
            },
            "extra_doc": {
                "type": "LEGAL_HEIR_AND_NOC",
                "cert_no": "TS-REV-LH-2026-918",
                "issue_date": "15/10/2026",
                "deceased_name": "Karthik Reddy Palle",
                "dod": "18/09/2026",
                "heirs": [
                    ("Sravani Reddy Palle", "Wife (Surviving Spouse)", "36", "Priority Class-I Family Member"),
                    ("Aaradhya Palle", "Minor Daughter", "7", "Priority Class-I Family Member"),
                ],
                "noc_present": False,
                "noc_signed_count": 0,
                "noc_names": "None",
            },
        },
    ]


def main():
    cases = build_v3_cases()
    new_rows = []
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        for tc in cases:
            pages = []
            if tc["asset_type"] == "BANK":
                pages.append(render_v3_bank_passbook(tc))
            elif tc["asset_type"] == "LIC":
                pages.append(render_v3_lic_bond(tc))
            elif tc["asset_type"] == "EPFO":
                pages.append(render_v3_epfo_passbook(tc))
            pages.append(g.render_death_cert(tc))
            pages.append(g.render_claimant_kyc_and_mandate(tc))
            extra = g.render_legal_extra_doc(tc)
            if extra:
                pages.append(extra)

            pdf_name = f"{tc['id']}_{tc['slug']}.pdf"
            pdf_path = OUT_DIR / pdf_name
            full_html = (
                "<!DOCTYPE html><html><head><meta charset='utf-8'>"
                f"<style>{g.COMMON_CSS}</style></head><body>{''.join(pages)}</body></html>"
            )
            g.html_to_pdf_chrome(full_html, pdf_path, tmp_dir)
            r = PdfReader(pdf_path)
            assert len(r.pages) <= 8
            print(f"Generated {pdf_name} ({len(r.pages)} pages · {g.REGIONAL[tc['lang']]['lang_name']} · {pdf_path.stat().st_size/1024:.1f} KB)")

            new_rows.append({
                "test_id": tc["id"],
                "pdf_file": pdf_name,
                "pages": len(r.pages),
                "group": tc["group"],
                "language_mix": g.REGIONAL[tc["lang"]]["lang_name"],
                "asset_type": tc["asset_type"],
                "scenario": tc["description"],
                "expected_verdict": tc["expected_verdict"],
                "expected_route": tc["expected_route"],
                "expected_triggered_rules": tc["expected_rules"],
                "actual_verdict": "",
                "actual_triggered_rules": "",
                "pass_fail": "",
                "notes_or_failures": "",
            })

    # Append TC-21..TC-25 cleanly to expected_outcomes.csv (avoiding duplicates)
    csv_path = OUT_DIR / "expected_outcomes.csv"
    existing = list(csv.DictReader(csv_path.open(encoding="utf-8")))
    existing = [r for r in existing if r["test_id"] not in {x["test_id"] for x in new_rows}]
    all_rows = existing + new_rows
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(all_rows[0].keys()))
        w.writeheader()
        w.writerows(all_rows)
    print(f"Updated {csv_path} -> total {len(all_rows)} pre-registered test cases!")


if __name__ == "__main__":
    main()
