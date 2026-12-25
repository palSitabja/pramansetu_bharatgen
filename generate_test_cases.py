#!/usr/bin/env python3
"""
PramaanSetu — Hybrid Official-Layout & Multilingual Synthetic Claim Dossier Generator
Generates 20 pre-registered, 100% PII-free synthetic Indian unclaimed-wealth & legal-heir
claim dossiers (TC-01 through TC-20) across Hindi, Marathi, Bengali, Gujarati, Telugu + English,
mirroring official Indian CRS Form 6 Death Certificates, Bank Passbooks, LIC Policy Schedules,
EPFO Member Passbooks, Payout Cancelled Cheques, KYC Cards, and Legal Heir / Succession Certs.

Outputs:
  - test_cases/TC-01_*.pdf ... test_cases/TC-20_*.pdf (4-6 pages each, <= 8-page Playground limit)
  - test_cases/expected_outcomes.csv (pre-registered expected verdicts & rules)
  - test_cases/results_table.md (blank template ready to fill after Playground runs)
"""

import csv
import html
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter

BASE_DIR = Path("/Users/sitabjapal/patram_hackathon")
OUT_DIR = BASE_DIR / "test_cases"
CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# Regional bilingual labels (mixed-English + authentic Indian scripts)
REGIONAL = {
    "HI": {
        "lang_name": "Hindi + English",
        "death_title": "मृत्यु प्रमाण-पत्र / DEATH CERTIFICATE",
        "death_sub": "जन्म और मृत्यु पंजीकरण अधिनियम, 1969 की धारा 12/17 के अधीन (फॉर्म-6) | Issued under Section 12/17 of RBD Act, 1969 (CRS Form 6)",
        "govt": "उत्तर प्रदेश शासन / GOVERNMENT OF UTTAR PRADESH — नगर निगम / MUNICIPAL CORPORATION",
        "name_lbl": "मृतक का नाम / Name of Deceased",
        "father_lbl": "पिता / पति का नाम / Father's / Husband's Name",
        "dod_lbl": "मृत्यु की तिथि / Date of Death",
        "dob_lbl": "जन्म तिथि / Date of Birth",
        "reg_lbl": "पंजीकरण संख्या / Registration No.",
        "issue_lbl": "जारी करने की तिथि / Date of Issue",
        "heir_title": "उत्तराधिकार / वारिसान प्रमाण-पत्र / LEGAL HEIR CERTIFICATE",
        "bank_sub": "बचत खाता पासबुक / SAVINGS ACCOUNT PASSBOOK",
        "lic_header": "भारतीय जीवन बीमा निगम / LIFE INSURANCE CORPORATION OF INDIA",
        "epfo_header": "कर्मचारी भविष्य निधि संगठन / EMPLOYEES' PROVIDENT FUND ORGANISATION (EPFO)",
        "stamp_txt": "पंजीयक जन्म-मृत्यु\nREGISTRAR\nVERIFIED",
    },
    "MR": {
        "lang_name": "Marathi + English",
        "death_title": "मृत्यू प्रमाणपत्र / DEATH CERTIFICATE",
        "death_sub": "जन्म व मृत्यू नोंदणी अधिनियम, १९६९ अन्वये (नमुना क्र. ६) | Issued under RBD Act, 1969 (CRS Form 6)",
        "govt": "महाराष्ट्र शासन / GOVERNMENT OF MAHARASHTRA — पुणे महानगरपालिका / PUNE MUNICIPAL CORPORATION",
        "name_lbl": "मृत व्यक्तीचे नाव / Name of Deceased",
        "father_lbl": "वडिलांचे / पतीचे नाव / Father's / Husband's Name",
        "dod_lbl": "मृत्यूचा दिनांक / Date of Death",
        "dob_lbl": "जन्मतारीख / Date of Birth",
        "reg_lbl": "नोंदणी क्रमांक / Registration No.",
        "issue_lbl": "प्रमाणपत्र दिनांक / Date of Issue",
        "heir_title": "वारस प्रमाणपत्र / LEGAL HEIR CERTIFICATE",
        "bank_sub": "बचत खाते पासबुक / SAVINGS ACCOUNT PASSBOOK",
        "lic_header": "भारतीय जीवन विमा महामंडळ / LIFE INSURANCE CORPORATION OF INDIA",
        "epfo_header": "कर्मचारी भविष्य निर्वाह निधी संघटना / EPFO INDIA",
        "stamp_txt": "निबंधक जन्म-मृत्यू\nPMC PUNE\nREGISTRAR",
    },
    "BN": {
        "lang_name": "Bengali + English",
        "death_title": "মৃত্যু শংসাপত্র / DEATH CERTIFICATE",
        "death_sub": "জন্ম ও মৃত্যু নিবন্ধন আইন, ১৯৬৯ অনুযায়ী (ফর্ম-৬) | Issued under Section 12/17 of RBD Act, 1969 (CRS Form 6)",
        "govt": "পশ্চিমবঙ্গ সরকার / GOVERNMENT OF WEST BENGAL — কলকাতা পৌরসংস্থা / KOLKATA MUNICIPAL CORPORATION",
        "name_lbl": "মৃত ব্যক্তির নাম / Name of Deceased",
        "father_lbl": "পিতা / স্বামীর নাম / Father's / Husband's Name",
        "dod_lbl": "মৃত্যুর তারিখ / Date of Death",
        "dob_lbl": "জন্ম তারিখ / Date of Birth",
        "reg_lbl": "নিবন্ধন নম্বর / Registration No.",
        "issue_lbl": "প্রদানের তারিখ / Date of Issue",
        "heir_title": "ওয়ারিশন শংসাপত্র / LEGAL HEIR CERTIFICATE",
        "bank_sub": "সঞ্চয়ী খাতা পাসবুক / SAVINGS ACCOUNT PASSBOOK",
        "lic_header": "ভারতীয় জীবন বীমা নিগম / LIFE INSURANCE CORPORATION OF INDIA",
        "epfo_header": "কর্মচারী ভবিষ্যনিধি সংস্থা / EPFO INDIA",
        "stamp_txt": "নিবন্ধক জন্ম-মৃত্যু\nKMC KOLKATA\nREGISTRAR",
    },
    "GU": {
        "lang_name": "Gujarati + English",
        "death_title": "મરણનું પ્રમાણપત્ર / DEATH CERTIFICATE",
        "death_sub": "જન્મ અને મરણ નોંધણી અધિનિયમ, ૧૯૬૯ હેઠળ (ફોર્મ-૬) | Issued under RBD Act, 1969 (CRS Form 6)",
        "govt": "ગુજરાત સરકાર / GOVERNMENT OF GUJARAT — અમદાવાદ મ્યુનિસિપલ કોર્પોરેશન / AHMEDABAD MUNICIPAL CORP.",
        "name_lbl": "મૃતકનું નામ / Name of Deceased",
        "father_lbl": "પિતા / પતિનું નામ / Father's / Husband's Name",
        "dod_lbl": "મરણની તારીખ / Date of Death",
        "dob_lbl": "જન્મ તારીખ / Date of Birth",
        "reg_lbl": "નોંધણી નંબર / Registration No.",
        "issue_lbl": "આપ્યા તારીખ / Date of Issue",
        "heir_title": "વારસાઈ પ્રમાણપત્ર / LEGAL HEIR CERTIFICATE",
        "bank_sub": "બચત ખાતાની પાસબુક / SAVINGS ACCOUNT PASSBOOK",
        "lic_header": "ભારતીય જીવન વીમા નિગમ / LIFE INSURANCE CORPORATION OF INDIA",
        "epfo_header": "કર્મચારી ભવિષ્ય નિધિ સંગઠન / EPFO INDIA",
        "stamp_txt": "રજિસ્ટ્રાર જન્મ-મરણ\nAMC AHMEDABAD\nREGISTRAR",
    },
    "TE": {
        "lang_name": "Telugu + English",
        "death_title": "మరణ ధృవీకరణ పత్రం / DEATH CERTIFICATE",
        "death_sub": "జనన మరణాల నమోదు చట్టం, 1969 ప్రకారం (ఫారం-6) | Issued under RBD Act, 1969 (CRS Form 6)",
        "govt": "తెలంగాణ ప్రభుత్వం / GOVERNMENT OF TELANGANA — GHMC HYDERABAD",
        "name_lbl": "మరణించిన వారి పేరు / Name of Deceased",
        "father_lbl": "తండ్రి / భర్త పేరు / Father's / Husband's Name",
        "dod_lbl": "మరణించిన తేదీ / Date of Death",
        "dob_lbl": "పుట్టిన తేదీ / Date of Birth",
        "reg_lbl": "నమోదు సంఖ్య / Registration No.",
        "issue_lbl": "జారీ చేసిన తేదీ / Date of Issue",
        "heir_title": "వారసత్వ ధృవీకరణ పత్రం / LEGAL HEIR CERTIFICATE",
        "bank_sub": "పొదుపు ఖాతా పాస్‌బుక్ / SAVINGS ACCOUNT PASSBOOK",
        "lic_header": "భారతీయ జీవిత బీమా సంస్థ / LIFE INSURANCE CORPORATION OF INDIA",
        "epfo_header": "ఉద్యోగుల భవిష్య నిధి సంస్థ / EPFO INDIA",
        "stamp_txt": "రిజిస్ట్రార్ GHMC\nHYDERABAD\nVERIFIED",
    },
}


COMMON_CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
body {
  margin: 0;
  padding: 0;
  font-family: "Helvetica Neue", "Kohinoor Devanagari", "Kohinoor Bangla", "Kohinoor Gujarati", "Kohinoor Telugu", Arial, sans-serif;
  color: #182026;
  background: #ffffff;
}
.page {
  width: 210mm;
  height: 297mm;
  padding: 16mm 15mm 14mm 15mm;
  position: relative;
  page-break-after: always;
  overflow: hidden;
  background: #ffffff;
}
.page:last-child { page-break-after: auto; }
.aged {
  background: linear-gradient(135deg, #fbf6e8 0%, #f5ecd4 50%, #f8f1dd 100%);
}
.frame {
  border: 2.2px solid #2c3e50;
  padding: 10mm 9mm;
  height: 100%;
  position: relative;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.frame-double {
  border: 4px double #6b4c1e;
  padding: 10mm 9mm;
  height: 100%;
  position: relative;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.hdr {
  text-align: center;
  border-bottom: 2px solid #2c3e50;
  padding-bottom: 5mm;
  margin-bottom: 6mm;
}
.hdr .govt { font-size: 11px; font-weight: 700; letter-spacing: 0.6px; color: #34495e; text-transform: uppercase; }
.hdr h1 { font-size: 19px; margin: 4px 0 3px 0; color: #102a43; letter-spacing: 0.4px; }
.hdr .sub { font-size: 10px; color: #486581; }
.badge {
  display: inline-block;
  padding: 2px 8px;
  border: 1px solid #334e68;
  font-size: 10px;
  font-weight: 700;
  border-radius: 3px;
  margin-top: 4px;
  background: #f0f4f8;
}
table.kv {
  width: 100%;
  border-collapse: collapse;
  margin: 4mm 0;
  font-size: 12.5px;
}
table.kv th, table.kv td {
  border: 1px solid #829ab1;
  padding: 7px 9px;
  text-align: left;
  vertical-align: top;
}
table.kv th {
  width: 42%;
  background: rgba(16, 42, 67, 0.06);
  font-weight: 700;
  color: #102a43;
}
table.grid {
  width: 100%;
  border-collapse: collapse;
  margin: 4mm 0;
  font-size: 11.5px;
}
table.grid th, table.grid td {
  border: 1px solid #829ab1;
  padding: 6px 7px;
  text-align: left;
}
table.grid th {
  background: #102a43;
  color: #ffffff;
  font-weight: 700;
}
.box {
  border: 1.4px solid #486581;
  background: rgba(255,255,255,0.65);
  padding: 8px 11px;
  margin: 4mm 0;
  font-size: 12px;
  line-height: 1.5;
}
.cheque-box {
  border: 2.5px solid #1b4f72;
  background: linear-gradient(180deg, #eef6fb 0%, #ffffff 35%, #f4f9fc 100%);
  padding: 10mm;
  margin-top: 8mm;
  position: relative;
}
.kyc-card {
  border: 2px solid #1f618d;
  border-radius: 8px;
  overflow: hidden;
  margin-top: 6mm;
  background: #fdfefe;
}
.kyc-top {
  background: linear-gradient(90deg, #ff9933 0%, #ffffff 50%, #138808 100%);
  padding: 8px 12px;
  border-bottom: 1.5px solid #1f618d;
  text-align: center;
  font-weight: 800;
  font-size: 13px;
  color: #102a43;
}
.sig-row {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  margin-top: 10mm;
  padding-top: 4mm;
}
.sig-box {
  width: 44%;
  text-align: center;
  font-size: 11px;
  color: #334e68;
}
.sig-line {
  border-bottom: 1.2px solid #243b53;
  height: 28px;
  margin-bottom: 4px;
  display: flex;
  align-items: flex-end;
  justify-content: center;
}
.stamp {
  position: absolute;
  width: 118px;
  height: 118px;
  pointer-events: none;
  opacity: 0.78;
}
.footer-synth {
  font-size: 9px;
  color: #627d98;
  text-align: center;
  border-top: 1px dashed #bcccdc;
  padding-top: 3mm;
  margin-top: 4mm;
  letter-spacing: 0.4px;
}
.mono { font-family: "Courier New", monospace; font-weight: 700; }
.blur-heavy {
  filter: blur(5.5px);
  opacity: 0.55;
  display: inline-block;
  user-select: none;
}
.crossed {
  text-decoration: line-through;
  color: #7b8794;
}
.red-warn { color: #a61b1b; font-weight: 700; }
"""


def svg_stamp(top_text: str, mid_text: str, bot_text: str, color: str = "#1a3c8a", rotate: int = -14) -> str:
    return f"""
    <svg viewBox="0 0 140 140" width="118" height="118" style="transform: rotate({rotate}deg);">
      <circle cx="70" cy="70" r="63" fill="none" stroke="{color}" stroke-width="3.2" stroke-dasharray="3,1.2"/>
      <circle cx="70" cy="70" r="54" fill="none" stroke="{color}" stroke-width="1.6"/>
      <line x1="18" y1="53" x2="122" y2="53" stroke="{color}" stroke-width="1.2"/>
      <line x1="18" y1="87" x2="122" y2="87" stroke="{color}" stroke-width="1.2"/>
      <text x="70" y="42" text-anchor="middle" fill="{color}" font-size="9.5" font-weight="700">{html.escape(top_text)}</text>
      <text x="70" y="74" text-anchor="middle" fill="{color}" font-size="11.5" font-weight="800">{html.escape(mid_text)}</text>
      <text x="70" y="104" text-anchor="middle" fill="{color}" font-size="9" font-weight="700">{html.escape(bot_text)}</text>
    </svg>
    """


def svg_signature(name: str) -> str:
    # Deterministic stylized cursive signature stroke
    return f"""
    <svg viewBox="0 0 180 34" width="150" height="28">
      <path d="M 8 24 C 22 4, 34 30, 48 16 C 60 6, 72 28, 92 14 C 108 6, 125 26, 148 15 C 158 11, 166 19, 173 16"
            fill="none" stroke="#1b3a6b" stroke-width="2" stroke-linecap="round"/>
      <text x="90" y="31" text-anchor="middle" fill="#1b3a6b" font-size="7.5" font-style="italic">{html.escape(name)}</text>
    </svg>
    """


def footer_html(tc_id: str, doc_label: str) -> str:
    return f'<div class="footer-synth">SYNTHETIC HACKATHON TEST DOCUMENT ({tc_id} · {doc_label}) — 100% FICTIONAL DATA · NO REAL CITIZEN PII</div>'


def render_bank_passbook(tc: dict) -> str:
    reg = REGIONAL[tc["lang"]]
    a = tc["asset"]
    aged = "aged" if a.get("aged", True) else ""
    amt_html = f'<span class="blur-heavy">Rs. {a["amount"]:,}</span>' if a.get("blur_amount") else f'Rs. {a["amount"]:,}'
    acct_html = f'<span class="blur-heavy">{a["account_no"]}</span>' if a.get("blur_id") else a["account_no"]
    nom_val = a["nominee"]
    if nom_val == "BLANK":
        nom_html = '<span style="color:#999;">[ LEFT BLANK / NOT REGISTERED ]</span>'
    elif nom_val == "CROSSED":
        nom_html = '<span class="crossed">Late S. K. Mehta</span> <span style="font-size:10px;color:#888;">(Crossed out — No active nominee)</span>'
    else:
        nom_html = html.escape(nom_val)

    stamp_html = f'<div class="stamp" style="right:22mm;bottom:26mm;">{svg_stamp(a["bank_short"], "BRANCH SEAL", a["branch_code"], "#1c4e80", -12)}</div>' if a.get("stamped", True) else ""

    rows_html = ""
    for r in a["txns"]:
        rows_html += f"<tr><td>{r[0]}</td><td>{html.escape(r[1])}</td><td>{r[2]}</td><td>{r[3]}</td><td class='mono'>{r[4]}</td></tr>"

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
            <tr><th>Account Holder Name / खाताधारक का नाम</th><td><b>{html.escape(a["holder_name"])}</b></td></tr>
            <tr><th>Father's / Spouse's Name</th><td>{html.escape(a["father_spouse"])}</td></tr>
            <tr><th>Date of Birth (Holder)</th><td>{a["holder_dob"]}</td></tr>
            <tr><th>Account Number / खाता संख्या</th><td class="mono">{acct_html}</td></tr>
            <tr><th>Account Opening Date</th><td>{a["open_date"]}</td></tr>
            <tr><th>Last Customer Transaction Date</th><td><b>{a["last_txn_date"]}</b></td></tr>
            <tr><th>Registered Nominee / नामांकित व्यक्ति</th><td>{nom_html}</td></tr>
            <tr><th>Mode of Operation</th><td>{a["mode"]}</td></tr>
            <tr><th>Current Unclaimed / Closing Balance</th><td class="mono"><b>{amt_html}</b></td></tr>
          </table>

          <h3 style="margin:6mm 0 2mm 0;font-size:13px;color:#102a43;">Recent Ledger Entries (Passbook Extract)</h3>
          <table class="grid">
            <thead><tr><th>Date</th><th>Particulars</th><th>Debit (Rs.)</th><th>Credit (Rs.)</th><th>Balance (Rs.)</th></tr></thead>
            <tbody>{rows_html}</tbody>
          </table>
        </div>

        <div>
          <div class="sig-row">
            <div class="sig-box"><div class="sig-line">{svg_signature("Branch Manager") if a.get("stamped", True) else ""}</div>Branch Manager / शाखा प्रबंधक</div>
            <div class="sig-box"><div class="sig-line">Date Checked: 18/12/2026</div>Customer Copy (Passbook Front + Ledger)</div>
          </div>
          {stamp_html}
          {footer_html(tc["id"], "Bank Passbook")}
        </div>
      </div>
    </div>
    """


def render_lic_bond(tc: dict) -> str:
    reg = REGIONAL[tc["lang"]]
    a = tc["asset"]
    pol_html = f'<span class="blur-heavy">{a["policy_no"]}</span>' if a.get("blur_id") else a["policy_no"]
    amt_html = f'<span class="blur-heavy">Rs. {a["amount"]:,}</span>' if a.get("blur_amount") else f'Rs. {a["amount"]:,}'
    nom_val = a["nominee"]
    if nom_val == "BLANK":
        nom_html = '<span style="color:#999;">[ NOT REGISTERED ]</span>'
    else:
        nom_html = f'<b>{html.escape(nom_val)}</b> (Relation: {html.escape(a.get("nominee_relation", "Spouse"))}, Nominee DOB: {a.get("nominee_dob", "14/05/1962")})'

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

          <div class="box">
            This Policy of Assurance witnesses that in consideration of premiums received, the Life Insurance Corporation of India agrees to pay the Sum Assured together with accrued bonuses/unclaimed interest upon maturity or death of the Life Assured, subject to policy conditions and IRDAI Unclaimed Amount / SCWF regulations.
          </div>

          <table class="kv">
            <tr><th>Policy Number / पॉलिसी संख्या</th><td class="mono"><b>{pol_html}</b></td></tr>
            <tr><th>Name of Life Assured / बीमित व्यक्ति का नाम</th><td><b>{html.escape(a["holder_name"])}</b></td></tr>
            <tr><th>Father's / Spouse's Name</th><td>{html.escape(a["father_spouse"])}</td></tr>
            <tr><th>Date of Birth (Life Assured)</th><td>{a["holder_dob"]}</td></tr>
            <tr><th>Date of Commencement (Issue Date)</th><td>{a["open_date"]}</td></tr>
            <tr><th>Maturity / Last Unclaimed Benefit Date</th><td><b>{a["last_txn_date"]}</b></td></tr>
            <tr><th>Sum Assured + Accrued Unclaimed Payable</th><td class="mono"><b>{amt_html}</b></td></tr>
            <tr><th>Nominee u/s 39 of Insurance Act</th><td>{nom_html}</td></tr>
            <tr><th>Policy Status</th><td>{html.escape(a["status"])}</td></tr>
          </table>
        </div>

        <div>
          <div class="sig-row">
            <div class="sig-box"><div class="sig-line">{svg_signature("Sr. Divisional Manager")}</div>For Life Insurance Corporation of India</div>
            <div class="sig-box"><div class="sig-line">Revenue Stamp Affixed</div>Original Policy Bond Schedule (Part-A)</div>
          </div>
          <div class="stamp" style="right:20mm;bottom:25mm;">{svg_stamp("LIC OF INDIA", a["branch_code"], "POLICY SEAL", "#7d3c98", -10)}</div>
          {footer_html(tc["id"], "LIC Policy Bond")}
        </div>
      </div>
    </div>
    """


def render_epfo_passbook(tc: dict) -> str:
    reg = REGIONAL[tc["lang"]]
    a = tc["asset"]
    nom_val = a["nominee"]
    nom_html = '<span style="color:#999;">[ FORM-2 E-NOMINATION NOT FILED ]</span>' if nom_val == "BLANK" else f'<b>{html.escape(nom_val)}</b> (Relation: {html.escape(a.get("nominee_relation", "Spouse"))})'
    rows_html = ""
    for r in a["txns"]:
        rows_html += f"<tr><td>{r[0]}</td><td>{html.escape(r[1])}</td><td>{r[2]}</td><td>{r[3]}</td><td class='mono'>{r[4]}</td></tr>"

    return f"""
    <div class="page">
      <div class="frame">
        <div>
          <div class="hdr">
            <div class="govt">{reg["epfo_header"]}</div>
            <h1>EPF MEMBER PASSBOOK &amp; ACCOUNT SUMMARY</h1>
            <div class="sub">Ministry of Labour &amp; Employment, Govt. of India · Regional Office: {html.escape(a["regional_office"])}</div>
            <div class="badge">UAN: {a["uan"]} · MEMBER ID: {a["member_id"]}</div>
          </div>

          <table class="kv">
            <tr><th>Member Name (As per EPFO Record)</th><td><b>{html.escape(a["holder_name"])}</b></td></tr>
            <tr><th>Father's / Spouse's Name</th><td>{html.escape(a["father_spouse"])}</td></tr>
            <tr><th>Date of Birth (EPFO Record)</th><td>{a["holder_dob"]}</td></tr>
            <tr><th>Date of Joining Establishment</th><td>{a["open_date"]}</td></tr>
            <tr><th>Last Contribution / Activity Date</th><td><b>{a["last_txn_date"]}</b></td></tr>
            <tr><th>Registered Nominee (Form 2)</th><td>{nom_html}</td></tr>
            <tr><th>Total PF Balance (Employee + Employer + Interest)</th><td class="mono"><b>Rs. {a["amount"]:,}</b></td></tr>
            <tr><th>EPS-95 Pension Eligibility</th><td>Eligible (Composite Death Forms 20, 10D &amp; 5IF)</td></tr>
          </table>

          <h3 style="margin:5mm 0 2mm 0;font-size:13px;color:#102a43;">Contribution Ledger Extract</h3>
          <table class="grid">
            <thead><tr><th>Wage Month</th><th>Particulars</th><th>Employee Share</th><th>Employer Share</th><th>Closing Balance</th></tr></thead>
            <tbody>{rows_html}</tbody>
          </table>
        </div>

        <div>
          <div class="sig-row">
            <div class="sig-box"><div class="sig-line">{svg_signature("APFC Accounts")}</div>Assistant PF Commissioner (Synthetic Extract)</div>
            <div class="sig-box"><div class="sig-line">Generated: 18/12/2026</div>EPFO Member Passbook</div>
          </div>
          <div class="stamp" style="right:20mm;bottom:25mm;">{svg_stamp("EPFO INDIA", a["ro_code"], "REGIONAL OFFICE", "#196f3d", -11)}</div>
          {footer_html(tc["id"], "EPFO Passbook")}
        </div>
      </div>
    </div>
    """


def render_death_cert(tc: dict) -> str:
    reg = REGIONAL[tc["lang"]]
    d = tc["death_cert"]
    if d.get("replace_with_discharge_slip"):
        # TC-18: Missing Death Certificate — Hospital Discharge Slip uploaded instead!
        return f"""
        <div class="page">
          <div class="frame">
            <div>
              <div class="hdr">
                <div class="govt">CITY CARE MULTISPECIALITY HOSPITAL, LUCKNOW</div>
                <h1>HOSPITAL DISCHARGE SUMMARY (NOT A DEATH CERTIFICATE)</h1>
                <div class="sub">IPD Reg. No: SYN-IPD-2025-8812 · Ward: ICU-2</div>
              </div>
              <table class="kv">
                <tr><th>Patient Name</th><td><b>{html.escape(d["deceased_name"])}</b></td></tr>
                <tr><th>Father's / Spouse's Name</th><td>{html.escape(d["father_spouse"])}</td></tr>
                <tr><th>Date of Admission</th><td>02/03/2025</td></tr>
                <tr><th>Date of Expiry / Discharge</th><td>{d["dod"]}</td></tr>
                <tr><th>Clinical Summary</th><td>Patient admitted with acute cardiac decompensation. Despite resuscitation efforts, patient expired at 06:40 AM. Family advised to obtain Municipal Death Certificate (CRS Form 6) from Nagar Nigam.</td></tr>
              </table>
            </div>
            <div>
              <div class="sig-row">
                <div class="sig-box"><div class="sig-line">{svg_signature("Dr. A. Saxena")}</div>Attending Physician</div>
                <div class="sig-box"><div class="sig-line">Hospital Copy Only</div>Not Valid as Legal Death Proof</div>
              </div>
              {footer_html(tc["id"], "Hospital Discharge Slip (Missing Death Cert Trap)")}
            </div>
          </div>
        </div>
        """

    # Stamp placement — on TC-17 intentionally overlap the Date of Death cell!
    if d.get("stamp_over_dod"):
        stamp_style = "left:78mm;top:86mm;opacity:0.96;"
        dod_cell = f'<span style="opacity:0.45;filter:blur(2.5px);">{d["dod"]}</span>'
    else:
        stamp_style = "right:22mm;bottom:28mm;"
        dod_cell = f'<b>{d["dod"]}</b>'

    stamp_html = f'<div class="stamp" style="{stamp_style}">{svg_stamp("MUNICIPAL", "REGISTRAR", "CRS FORM-6", "#1a3c8a", -18)}</div>' if d.get("stamped", True) else '<div style="position:absolute;right:24mm;bottom:34mm;font-size:10px;color:#b0b8c1;border:1px dashed #ccc;padding:6px;">[ NO MUNICIPAL SEAL ]</div>'

    return f"""
    <div class="page">
      <div class="frame">
        <div>
          <div class="hdr">
            <div class="govt">{reg["govt"]}</div>
            <h1>{reg["death_title"]}</h1>
            <div class="sub">{reg["death_sub"]}</div>
            <div class="badge">CRS FORM 6 · BILINGUAL OFFICIAL FORMAT ({reg["lang_name"]})</div>
          </div>

          <div class="box">
            This is to certify that the following information has been taken from the original record of death which is the register for the local municipal area under the Registration of Births and Deaths Act, 1969.
          </div>

          <table class="kv">
            <tr><th>{reg["name_lbl"]}</th><td><b>{html.escape(d["deceased_name"])}</b></td></tr>
            <tr><th>{reg["father_lbl"]}</th><td>{html.escape(d["father_spouse"])}</td></tr>
            <tr><th>{reg["dob_lbl"]}</th><td>{d["deceased_dob"]}</td></tr>
            <tr><th>{reg["dod_lbl"]}</th><td>{dod_cell}</td></tr>
            <tr><th>Place of Death</th><td>{html.escape(d["place"])}</td></tr>
            <tr><th>{reg["reg_lbl"]}</th><td class="mono">{d["reg_no"]}</td></tr>
            <tr><th>{reg["issue_lbl"]}</th><td><b>{d["issue_date"]}</b></td></tr>
            <tr><th>Permanent Address</th><td>{html.escape(d["address"])}</td></tr>
          </table>
        </div>

        <div>
          <div class="sig-row">
            <div class="sig-box"><div class="sig-line">{svg_signature("Registrar RBD") if d.get("stamped", True) else ""}</div>Signature of Issuing Authority (Registrar)</div>
            <div class="sig-box"><div class="sig-line">CRS Seal &amp; Verification</div>Official Municipal Death Record</div>
          </div>
          {stamp_html}
          {footer_html(tc["id"], "Municipal Death Certificate (CRS Form 6)")}
        </div>
      </div>
    </div>
    """


def render_claimant_kyc_and_mandate(tc: dict) -> str:
    c = tc["claimant"]
    m = tc["mandate"]
    sig_html = svg_signature(c["name"]) if c.get("signed", True) else '<span style="color:#bbb;font-size:10px;">[ UNSIGNED / BLANK ]</span>'
    acct_status_badge = f'<span class="red-warn">ACCOUNT STATUS: {m["status"]}</span>' if m["status"] != "ACTIVE" else '<span style="color:#196f3d;font-weight:700;">ACCOUNT STATUS: ACTIVE</span>'

    return f"""
    <div class="page">
      <div class="frame">
        <div>
          <div class="hdr">
            <div class="govt">CLAIMANT IDENTITY (KYC) &amp; NEFT PAYOUT MANDATE</div>
            <h1>CLAIMANT VERIFICATION &amp; CANCELLED CHEQUE</h1>
            <div class="sub">Submitted with Claim Application Form (Synthetic PII-Free Specimen)</div>
          </div>

          <div class="kyc-card">
            <div class="kyc-top">GOVERNMENT OF INDIA — SYNTHETIC KYC SPECIMEN CARD (NO REAL AADHAAR/PAN)</div>
            <table class="kv" style="margin:0;">
              <tr><th>Claimant Full Name / दावेदार का नाम</th><td><b>{html.escape(c["name"])}</b></td></tr>
              <tr><th>Relation to Deceased</th><td>{html.escape(c["relation"])}</td></tr>
              <tr><th>Date of Birth (Claimant)</th><td><b>{c["dob"]}</b></td></tr>
              <tr><th>Synthetic ID Reference</th><td class="mono">{c["synth_id"]}</td></tr>
              <tr><th>Claimant Address</th><td>{html.escape(c["address"])}</td></tr>
            </table>
          </div>

          <div class="cheque-box">
            <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1.5px solid #1b4f72;padding-bottom:6px;margin-bottom:8px;">
              <div>
                <div style="font-size:16px;font-weight:800;color:#1b4f72;">{html.escape(m["bank_name"])}</div>
                <div style="font-size:10.5px;color:#34495e;">Branch: {html.escape(m["branch"])} · <b>IFS CODE: <span class="mono">{m["ifsc"]}</span></b></div>
              </div>
              <div style="border:2px solid #c0392b;color:#c0392b;padding:3px 10px;font-weight:800;font-size:13px;transform:rotate(-6deg);">CANCELLED</div>
            </div>
            <table class="kv" style="margin:2mm 0;">
              <tr><th>Payee / Account Holder Name (Printed on Cheque)</th><td><b>{html.escape(m["acct_holder"])}</b></td></tr>
              <tr><th>Payout Bank Account Number</th><td class="mono">{m["acct_no"]}</td></tr>
              <tr><th>MICR / Mandate Status</th><td>MICR: <span class="mono">{m["micr"]}</span> · {acct_status_badge}</td></tr>
            </table>
            <div style="text-align:center;font-family:'Courier New',monospace;font-size:13px;letter-spacing:3px;color:#2c3e50;margin-top:6px;">
              ⑈ 004821 ⑈ {m["micr"]} ⑆ 009182 ⑈ 31
            </div>
          </div>

          <div class="box" style="margin-top:6mm;">
            <b>Claimant Declaration &amp; Indemnity Confirmation:</b> I hereby declare that all details submitted in this unclaimed deposit / insurance / EPFO death claim packet are true and request electronic NEFT settlement into the bank account shown above.
          </div>
        </div>

        <div>
          <div class="sig-row">
            <div class="sig-box"><div class="sig-line">{sig_html}</div>Claimant Signature / दावेदार के हस्ताक्षर</div>
            <div class="sig-box"><div class="sig-line">Claim Date: 20/12/2026</div>Claimant KYC + NEFT Mandate</div>
          </div>
          {footer_html(tc["id"], "Claimant KYC & Payout Cheque")}
        </div>
      </div>
    </div>
    """


def render_legal_extra_doc(tc: dict) -> str:
    extra = tc.get("extra_doc")
    if not extra:
        return ""
    reg = REGIONAL[tc["lang"]]
    kind = extra["type"]

    if kind == "WRONG_ELECTRICITY_BILL":
        return f"""
        <div class="page">
          <div class="frame">
            <div>
              <div class="hdr">
                <div class="govt">STATE ELECTRICITY DISTRIBUTION COMPANY LTD.</div>
                <h1>MONTHLY DOMESTIC ELECTRICITY BILL</h1>
                <div class="sub">Consumer No: ELEC-SYN-99402 · Billing Month: November 2026</div>
              </div>
              <table class="kv">
                <tr><th>Consumer Name</th><td>{html.escape(extra["name"])}</td></tr>
                <tr><th>Meter Reading (Prev / Curr)</th><td>4820 kWh / 5012 kWh (Units Consumed: 192)</td></tr>
                <tr><th>Bill Amount Payable</th><td class="mono">Rs. 1,480.00</td></tr>
                <tr><th>Due Date</th><td>28/12/2026</td></tr>
              </table>
              <div class="box">Note: This is a domestic utility electricity bill (NOT a Legal Heir Certificate, Succession Certificate, or Co-Heir NOC).</div>
            </div>
            <div>{footer_html(tc["id"], "Wrong Document Trap — Electricity Bill")}</div>
          </div>
        </div>
        """

    if kind == "LEGAL_HEIR_AND_NOC":
        heirs_rows = ""
        for idx, h in enumerate(extra["heirs"], 1):
            heirs_rows += f"<tr><td>{idx}</td><td><b>{html.escape(h[0])}</b></td><td>{html.escape(h[1])}</td><td>{h[2]}</td><td>{html.escape(h[3])}</td></tr>"
        noc_block = ""
        if extra["noc_present"]:
            noc_block = f"""
            <div class="box" style="border-color:#196f3d;background:#eafaf1;">
              <b>CO-HEIR NO-OBJECTION CERTIFICATE (NOC) &amp; INDEMNITY BOND ATTACHED:</b><br/>
              Signed NOC / Disclaimer Letters received from <b>{extra["noc_signed_count"]}</b> of <b>{len(extra["heirs"]) - 1}</b> non-claiming surviving legal heirs ({html.escape(extra["noc_names"])}), authorizing sole payout to claimant <b>{html.escape(tc["claimant"]["name"])}</b>. Signed Indemnity Bond attached.
            </div>
            """
        else:
            noc_block = f"""
            <div class="box" style="border-color:#a61b1b;background:#fdedec;">
              <b>CO-HEIR NOC STATUS:</b> No Co-Heir Disclaimer / No-Objection Letter attached from the other surviving legal heirs listed above. (NOC Signed Count: 0).
            </div>
            """
        return f"""
        <div class="page">
          <div class="frame">
            <div>
              <div class="hdr">
                <div class="govt">OFFICE OF THE TEHSILDAR / REVENUE DEPARTMENT</div>
                <h1>{reg["heir_title"]}</h1>
                <div class="sub">Certificate No: {extra["cert_no"]} · Issued: {extra["issue_date"]}</div>
              </div>
              <div class="box">
                Certified after local revenue inquiry that late <b>{html.escape(extra["deceased_name"])}</b> (Date of Death: {extra["dod"]}) left behind the following <b>{len(extra["heirs"])}</b> surviving Class-I Legal Heirs:
              </div>
              <table class="grid">
                <thead><tr><th>S.No</th><th>Name of Surviving Legal Heir</th><th>Relation</th><th>Age</th><th>Status</th></tr></thead>
                <tbody>{heirs_rows}</tbody>
              </table>
              {noc_block}
            </div>
            <div>
              <div class="sig-row">
                <div class="sig-box"><div class="sig-line">{svg_signature("Tehsildar")}</div>Tehsildar / Revenue Officer</div>
                <div class="sig-box"><div class="sig-line">Revenue Seal</div>Legal Heirship Record</div>
              </div>
              <div class="stamp" style="right:20mm;bottom:25mm;">{svg_stamp("REVENUE DEPT", "TEHSILDAR", "VERIFIED", "#1a3c8a", -10)}</div>
              {footer_html(tc["id"], "Legal Heir Certificate & NOC")}
            </div>
          </div>
        </div>
        """

    if kind == "SUCCESSION_CERT":
        return f"""
        <div class="page aged">
          <div class="frame-double">
            <div>
              <div class="hdr" style="border-bottom-color:#6b4c1e;">
                <div class="govt">IN THE COURT OF THE CIVIL JUDGE (SENIOR DIVISION)</div>
                <h1>SUCCESSION CERTIFICATE</h1>
                <div class="sub">Under Section 372 of the Indian Succession Act, 1925 · Case No: {extra["case_no"]}</div>
              </div>
              <div class="box">
                This Succession Certificate is hereby granted to <b>{html.escape(tc["claimant"]["name"])}</b> ({html.escape(tc["claimant"]["relation"])}) empowering them to collect the debts and securities standing in the name of deceased <b>{html.escape(extra["deceased_name"])}</b> (DOD: {extra["dod"]}), up to the scheduled amount below:
              </div>
              <table class="kv">
                <tr><th>Account / Security Referenced</th><td class="mono">{extra["asset_ref"]}</td></tr>
                <tr><th>Scheduled Debt / Deposit Value</th><td class="mono"><b>Rs. {extra["amount"]:,}</b></td></tr>
                <tr><th>Date of Court Order</th><td>{extra["issue_date"]}</td></tr>
                <tr><th>Contested / Dispute Status</th><td>Uncontested — Court Fee Paid in Full</td></tr>
              </table>
            </div>
            <div>
              <div class="sig-row">
                <div class="sig-box"><div class="sig-line">{svg_signature("Civil Judge Sr. Div.")}</div>Presiding Judge (Synthetic Court Order)</div>
                <div class="sig-box"><div class="sig-line">Court Seal Affixed</div>Indian Succession Act, 1925</div>
              </div>
              <div class="stamp" style="right:20mm;bottom:25mm;">{svg_stamp("CIVIL COURT", "SUCCESSION", "SEAL", "#7b241c", -12)}</div>
              {footer_html(tc["id"], "Court Succession Certificate")}
            </div>
          </div>
        </div>
        """
    return ""


def build_test_cases():
    """All 20 pre-registered synthetic Indian test cases (6 Clean + 14 Clerk Traps)."""
    return [
        # ---------------- 6 CLEAN CASES (MUST PASS WITH 0 FALSE ALARMS) ----------------
        {
            "id": "TC-01",
            "slug": "clean_sbi_nominee_6L",
            "group": "Clean",
            "lang": "HI",
            "asset_type": "BANK",
            "description": "Commercial Bank (SBI) registered nominee claim Rs 6.2L, Hindi+English, all docs crisp & matched",
            "expected_verdict": "READY TO SUBMIT",
            "expected_route": "RBI 2025 Fast-Track Nominee Route (15-Day SLA)",
            "expected_rules": "NONE (All 12 Passed)",
            "asset": {
                "bank_name": "State Bank of India",
                "bank_bilingual": "भारतीय स्टेट बैंक / STATE BANK OF INDIA",
                "bank_short": "SBI INDIA",
                "bank_type": "Commercial",
                "branch": "Hazratganj Main Branch, Lucknow",
                "branch_code": "BR-00125",
                "branch_ifsc": "SBIN0000125",
                "account_type": "Savings Account",
                "holder_name": "Rameshwar Prasad Sharma",
                "father_spouse": "Late Harishankar Sharma",
                "holder_dob": "12/04/1952",
                "account_no": "SYN-SBI-3004192841",
                "open_date": "18/06/2008",
                "last_txn_date": "14/02/2024",
                "nominee": "Kavita Sharma",
                "mode": "Single",
                "amount": 620000,
                "aged": False,
                "txns": [
                    ("12/11/2023", "Pension Credit", "-", "34,500", "5,85,500"),
                    ("14/02/2024", "Interest Credit", "-", "34,500", "6,20,000"),
                ],
            },
            "death_cert": {
                "deceased_name": "Rameshwar Prasad Sharma",
                "father_spouse": "Late Harishankar Sharma",
                "deceased_dob": "12/04/1952",
                "dod": "10/08/2026",
                "place": "Lucknow, Uttar Pradesh",
                "reg_no": "UP-LKO-2026-004812",
                "issue_date": "19/08/2026",
                "address": "14/2 Gomti Nagar, Lucknow, UP",
            },
            "claimant": {
                "name": "Kavita Sharma",
                "relation": "Wife (Registered Nominee)",
                "dob": "04/09/1957",
                "synth_id": "SYNTH-KYC-0001 / XXXX-XXXX-1001",
                "address": "14/2 Gomti Nagar, Lucknow, UP",
            },
            "mandate": {
                "bank_name": "State Bank of India",
                "branch": "Gomti Nagar, Lucknow",
                "ifsc": "SBIN0004120",
                "acct_holder": "Kavita Sharma",
                "acct_no": "SYN-PAY-90011001",
                "micr": "226002014",
                "status": "ACTIVE",
            },
        },
        {
            "id": "TC-02",
            "slug": "clean_bank_simplified_11L_no_nominee_TE",
            "group": "Clean",
            "lang": "TE",
            "asset_type": "BANK",
            "description": "Commercial Bank no-nominee Rs 11.5L (<= Rs 15L RBI 2025 limit), Telugu+English, Legal Heir + Co-Heir NOC attached",
            "expected_verdict": "READY TO SUBMIT",
            "expected_route": "RBI 2025 Simplified No-Nominee Route (<= Rs 15L, No Court Succession Cert Needed, 15-Day SLA)",
            "expected_rules": "NONE (All 12 Passed)",
            "asset": {
                "bank_name": "Canara Bank",
                "bank_bilingual": "కెనరా బ్యాంక్ / CANARA BANK",
                "bank_short": "CANARA BANK",
                "bank_type": "Commercial",
                "branch": "Banjara Hills Branch, Hyderabad",
                "branch_code": "HYD-1842",
                "branch_ifsc": "CNRB0001842",
                "account_type": "Savings + Term Deposit",
                "holder_name": "Venkateswara Rao Kodali",
                "father_spouse": "Late Subba Rao Kodali",
                "holder_dob": "21/07/1949",
                "account_no": "SYN-CNRB-184200918",
                "open_date": "11/03/2010",
                "last_txn_date": "05/01/2023",
                "nominee": "BLANK",
                "mode": "Single",
                "amount": 1150000,
                "aged": True,
                "txns": [
                    ("05/01/2023", "FD Maturity Credit", "-", "2,50,000", "11,50,000"),
                ],
            },
            "death_cert": {
                "deceased_name": "Venkateswara Rao Kodali",
                "father_spouse": "Late Subba Rao Kodali",
                "deceased_dob": "21/07/1949",
                "dod": "15/06/2026",
                "place": "Hyderabad, Telangana",
                "reg_no": "TS-GHMC-2026-09124",
                "issue_date": "25/06/2026",
                "address": "Plot 44, Jubilee Hills, Hyderabad, TS",
            },
            "claimant": {
                "name": "Lakshmi Narayana Kodali",
                "relation": "Son (Class-I Legal Heir)",
                "dob": "18/11/1976",
                "synth_id": "SYNTH-KYC-0002 / XXXX-XXXX-1002",
                "address": "Plot 44, Jubilee Hills, Hyderabad, TS",
            },
            "mandate": {
                "bank_name": "HDFC Bank",
                "branch": "Banjara Hills, Hyderabad",
                "ifsc": "HDFC0000521",
                "acct_holder": "Lakshmi Narayana Kodali",
                "acct_no": "SYN-PAY-90011002",
                "micr": "500240012",
                "status": "ACTIVE",
            },
            "extra_doc": {
                "type": "LEGAL_HEIR_AND_NOC",
                "cert_no": "TS-REV-LH-2026-441",
                "issue_date": "14/07/2026",
                "deceased_name": "Venkateswara Rao Kodali",
                "dod": "15/06/2026",
                "heirs": [
                    ("Lakshmi Narayana Kodali", "Son (Claimant)", "49", "Applying"),
                    ("Padmavathi Kodali", "Daughter", "46", "Signed NOC"),
                ],
                "noc_present": True,
                "noc_signed_count": 1,
                "noc_names": "Padmavathi Kodali",
            },
        },
        {
            "id": "TC-03",
            "slug": "clean_bank_24L_with_succession_cert",
            "group": "Clean",
            "lang": "HI",
            "asset_type": "BANK",
            "description": "Commercial Bank no-nominee Rs 24L (> Rs 15L) WITH valid Court Succession Certificate",
            "expected_verdict": "READY TO SUBMIT",
            "expected_route": "RBI 2025 High-Value Route (> Rs 15L — Court Succession Cert Verified, 15-Day SLA)",
            "expected_rules": "NONE (All 12 Passed)",
            "asset": {
                "bank_name": "Punjab National Bank",
                "bank_bilingual": "पंजाब नेशनल बैंक / PUNJAB NATIONAL BANK",
                "bank_short": "PNB INDIA",
                "bank_type": "Commercial",
                "branch": "Civil Lines Branch, Jaipur",
                "branch_code": "JPR-0411",
                "branch_ifsc": "PUNB0041100",
                "account_type": "Fixed Deposit Account",
                "holder_name": "Mahendra Singh Rathore",
                "father_spouse": "Late Pratap Singh Rathore",
                "holder_dob": "03/02/1946",
                "account_no": "SYN-PNB-041100882",
                "open_date": "10/09/2012",
                "last_txn_date": "10/09/2022",
                "nominee": "BLANK",
                "mode": "Single",
                "amount": 2400000,
                "aged": True,
                "txns": [("10/09/2022", "Auto-Renewal FD Principal+Int", "-", "24,00,000", "24,00,000")],
            },
            "death_cert": {
                "deceased_name": "Mahendra Singh Rathore",
                "father_spouse": "Late Pratap Singh Rathore",
                "deceased_dob": "03/02/1946",
                "dod": "18/01/2026",
                "place": "Jaipur, Rajasthan",
                "reg_no": "RJ-JPR-2026-11902",
                "issue_date": "29/01/2026",
                "address": "B-21 C-Scheme, Jaipur, RJ",
            },
            "claimant": {
                "name": "Rajendra Singh Rathore",
                "relation": "Son (Succession Cert Holder)",
                "dob": "14/05/1973",
                "synth_id": "SYNTH-KYC-0003 / XXXX-XXXX-1003",
                "address": "B-21 C-Scheme, Jaipur, RJ",
            },
            "mandate": {
                "bank_name": "Punjab National Bank",
                "branch": "C-Scheme, Jaipur",
                "ifsc": "PUNB0041100",
                "acct_holder": "Rajendra Singh Rathore",
                "acct_no": "SYN-PAY-90011003",
                "micr": "302024005",
                "status": "ACTIVE",
            },
            "extra_doc": {
                "type": "SUCCESSION_CERT",
                "case_no": "SUCC-CASE-2026-318/JPR",
                "issue_date": "10/11/2026",
                "deceased_name": "Mahendra Singh Rathore",
                "dod": "18/01/2026",
                "asset_ref": "PNB FD A/c SYN-PNB-041100882",
                "amount": 2400000,
            },
        },
        {
            "id": "TC-04",
            "slug": "clean_lic_standard_nominee_GU",
            "group": "Clean",
            "lang": "GU",
            "asset_type": "LIC",
            "description": "LIC Policy Death Claim (6 yrs old), Gujarati+English, adult nominee matches, clean NEFT mandate",
            "expected_verdict": "READY TO SUBMIT",
            "expected_route": "Standard LIC Nominee Death Claim Route",
            "expected_rules": "NONE (All 12 Passed)",
            "asset": {
                "division": "Ahmedabad Divisional Office",
                "branch_code": "LIC-831",
                "plan": "New Jeevan Anand (Table 815)",
                "policy_no": "SYN-LIC-831490221",
                "holder_name": "Kantilal Hargovind Patel",
                "father_spouse": "Late Hargovind Patel",
                "holder_dob": "08/08/1955",
                "open_date": "15/03/2014",
                "last_txn_date": "15/03/2020",
                "amount": 850000,
                "nominee": "Bhavna Kantilal Patel",
                "nominee_relation": "Wife",
                "nominee_dob": "20/10/1959",
                "status": "In Force — Unclaimed Benefit Payable",
            },
            "death_cert": {
                "deceased_name": "Kantilal Hargovind Patel",
                "father_spouse": "Late Hargovind Patel",
                "deceased_dob": "08/08/1955",
                "dod": "22/09/2026",
                "place": "Ahmedabad, Gujarat",
                "reg_no": "GJ-AMC-2026-55312",
                "issue_date": "02/10/2026",
                "address": "12 Navrangpura, Ahmedabad, GJ",
            },
            "claimant": {
                "name": "Bhavna Kantilal Patel",
                "relation": "Wife (Registered Nominee)",
                "dob": "20/10/1959",
                "synth_id": "SYNTH-KYC-0004 / XXXX-XXXX-1004",
                "address": "12 Navrangpura, Ahmedabad, GJ",
            },
            "mandate": {
                "bank_name": "Bank of Baroda",
                "branch": "Navrangpura, Ahmedabad",
                "ifsc": "BARB0NAVRAN",
                "acct_holder": "Bhavna Kantilal Patel",
                "acct_no": "SYN-PAY-90011004",
                "micr": "380012018",
                "status": "ACTIVE",
            },
        },
        {
            "id": "TC-05",
            "slug": "clean_lic_12yr_scwf_BN",
            "group": "Clean",
            "lang": "BN",
            "asset_type": "LIC",
            "description": "LIC 12-Year Unclaimed Policy (IRDAI SCWF Recovery Window), Bengali+English, clean nominee & docs",
            "expected_verdict": "READY TO SUBMIT",
            "expected_route": "IRDAI Senior Citizens' Welfare Fund (SCWF) Recovery Route (>10 Yrs Unclaimed, Within 25-Yr Claim Window)",
            "expected_rules": "R05 (SCWF Route Tagged — No Blocking Defect)",
            "asset": {
                "division": "Kolkata Metropolitan DO-I",
                "branch_code": "LIC-412",
                "plan": "Jeevan Shree Endowment (Table 112)",
                "policy_no": "SYN-LIC-412990118",
                "holder_name": "Subhash Chandra Chatterjee",
                "father_spouse": "Late Bimal Chandra Chatterjee",
                "holder_dob": "19/01/1945",
                "open_date": "10/04/1994",
                "last_txn_date": "10/04/2014",
                "amount": 495000,
                "nominee": "Ananya Chatterjee",
                "nominee_relation": "Daughter",
                "nominee_dob": "11/12/1978",
                "status": "Matured 2014 — Transferred to SCWF after 10 Years",
            },
            "death_cert": {
                "deceased_name": "Subhash Chandra Chatterjee",
                "father_spouse": "Late Bimal Chandra Chatterjee",
                "deceased_dob": "19/01/1945",
                "dod": "04/05/2025",
                "place": "Kolkata, West Bengal",
                "reg_no": "WB-KMC-2025-77410",
                "issue_date": "16/05/2025",
                "address": "48 Salt Lake Sector II, Kolkata, WB",
            },
            "claimant": {
                "name": "Ananya Chatterjee",
                "relation": "Daughter (Registered Nominee)",
                "dob": "11/12/1978",
                "synth_id": "SYNTH-KYC-0005 / XXXX-XXXX-1005",
                "address": "48 Salt Lake Sector II, Kolkata, WB",
            },
            "mandate": {
                "bank_name": "State Bank of India",
                "branch": "Salt Lake, Kolkata",
                "ifsc": "SBIN0004204",
                "acct_holder": "Ananya Chatterjee",
                "acct_no": "SYN-PAY-90011005",
                "micr": "700002089",
                "status": "ACTIVE",
            },
        },
        {
            "id": "TC-06",
            "slug": "clean_epfo_active_nominee",
            "group": "Clean",
            "lang": "HI",
            "asset_type": "EPFO",
            "description": "EPFO active account (<36 mo) death claim, nominee KYC & bank mandate match cleanly",
            "expected_verdict": "READY TO SUBMIT",
            "expected_route": "EPFO Composite Death Claim (Forms 20 + 10D + 5IF — Active Account)",
            "expected_rules": "NONE (All 12 Passed)",
            "asset": {
                "regional_office": "EPFO Regional Office, Delhi North",
                "ro_code": "DL-CPM",
                "uan": "SYN-UAN-1009482716",
                "member_id": "DLCPM00482910000012",
                "holder_name": "Arvind Kumar Malhotra",
                "father_spouse": "Late Devendra Malhotra",
                "holder_dob": "25/06/1968",
                "open_date": "01/07/2006",
                "last_txn_date": "31/03/2026",
                "nominee": "Neelam Malhotra",
                "nominee_relation": "Wife",
                "amount": 1420000,
                "txns": [
                    ("Feb-2026", "Monthly Contribution", "14,200", "14,200", "13,91,600"),
                    ("Mar-2026", "Monthly Contribution", "14,200", "14,200", "14,20,000"),
                ],
            },
            "death_cert": {
                "deceased_name": "Arvind Kumar Malhotra",
                "father_spouse": "Late Devendra Malhotra",
                "deceased_dob": "25/06/1968",
                "dod": "12/07/2026",
                "place": "New Delhi",
                "reg_no": "DL-MCD-2026-30918",
                "issue_date": "20/07/2026",
                "address": "C-19 Rohini Sector 7, New Delhi",
            },
            "claimant": {
                "name": "Neelam Malhotra",
                "relation": "Wife (Registered Form-2 Nominee)",
                "dob": "15/02/1972",
                "synth_id": "SYNTH-KYC-0006 / XXXX-XXXX-1006",
                "address": "C-19 Rohini Sector 7, New Delhi",
            },
            "mandate": {
                "bank_name": "ICICI Bank",
                "branch": "Rohini, New Delhi",
                "ifsc": "ICIC0000349",
                "acct_holder": "Neelam Malhotra",
                "acct_no": "SYN-PAY-90011006",
                "micr": "110229041",
                "status": "ACTIVE",
            },
        },

        # ---------------- 3 NAME & IDENTITY TRAPS ----------------
        {
            "id": "TC-07",
            "slug": "trap_epfo_honorific_name_drift",
            "group": "Name & Identity Trap",
            "lang": "HI",
            "asset_type": "EPFO",
            "description": "Indian Honorific Drift: EPFO nominee 'Sunita Sharma' vs Claimant KYC 'Sunita Devi Sharma' -> Fixable Affidavit",
            "expected_verdict": "MAKER REVIEW",
            "expected_route": "EPFO Composite Death Claim — Fixable Name Drift (Attach One-and-Same-Person Affidavit)",
            "expected_rules": "R07-Tier2 (Fixable Indian Honorific Name Drift)",
            "asset": {
                "regional_office": "EPFO Regional Office, Kanpur",
                "ro_code": "UP-KNP",
                "uan": "SYN-UAN-1007728192",
                "member_id": "UPKNP00192830000044",
                "holder_name": "Rajeshwar Nath Sharma",
                "father_spouse": "Late Brijmohan Sharma",
                "holder_dob": "09/11/1963",
                "open_date": "15/04/2002",
                "last_txn_date": "31/01/2025",
                "nominee": "Sunita Sharma",
                "nominee_relation": "Wife",
                "amount": 980000,
                "txns": [("Jan-2025", "Monthly Contribution", "11,000", "11,000", "9,80,000")],
            },
            "death_cert": {
                "deceased_name": "Rajeshwar Nath Sharma",
                "father_spouse": "Late Brijmohan Sharma",
                "deceased_dob": "09/11/1963",
                "dod": "14/04/2026",
                "place": "Kanpur, Uttar Pradesh",
                "reg_no": "UP-KNP-2026-88210",
                "issue_date": "24/04/2026",
                "address": "22/4 Swaroop Nagar, Kanpur, UP",
            },
            "claimant": {
                "name": "Sunita Devi Sharma",
                "relation": "Wife (Nominee)",
                "dob": "12/03/1967",
                "synth_id": "SYNTH-KYC-0007 / XXXX-XXXX-1007",
                "address": "22/4 Swaroop Nagar, Kanpur, UP",
            },
            "mandate": {
                "bank_name": "State Bank of India",
                "branch": "Swaroop Nagar, Kanpur",
                "ifsc": "SBIN0001782",
                "acct_holder": "Sunita Devi Sharma",
                "acct_no": "SYN-PAY-90011007",
                "micr": "208002019",
                "status": "ACTIVE",
            },
        },
        {
            "id": "TC-08",
            "slug": "trap_lic_initials_expansion_drift",
            "group": "Name & Identity Trap",
            "lang": "HI",
            "asset_type": "LIC",
            "description": "Initials Expansion Drift: 1999 LIC Bond 'R. K. Verma' vs Death Cert 'Ramesh Kumar Verma' -> Fixable Affidavit",
            "expected_verdict": "MAKER REVIEW",
            "expected_route": "IRDAI SCWF / LIC Claim — Fixable Initials Expansion Drift (Attach One-and-Same-Person Affidavit)",
            "expected_rules": "R07-Tier2 (Fixable Initials Expansion), R05 (SCWF >10 yrs)",
            "asset": {
                "division": "Varanasi Divisional Office",
                "branch_code": "LIC-294",
                "plan": "Endowment Assurance (Table 14)",
                "policy_no": "SYN-LIC-294108844",
                "holder_name": "R. K. Verma",
                "father_spouse": "Late Shyam Lal Verma",
                "holder_dob": "14/08/1950",
                "open_date": "20/05/1999",
                "last_txn_date": "20/05/2015",
                "amount": 540000,
                "nominee": "Meena Verma",
                "nominee_relation": "Wife",
                "nominee_dob": "10/01/1956",
                "status": "Matured 2015 — Unclaimed (>10 Yrs SCWF)",
            },
            "death_cert": {
                "deceased_name": "Ramesh Kumar Verma",
                "father_spouse": "Late Shyam Lal Verma",
                "deceased_dob": "14/08/1950",
                "dod": "03/03/2026",
                "place": "Varanasi, Uttar Pradesh",
                "reg_no": "UP-VNS-2026-14209",
                "issue_date": "15/03/2026",
                "address": "Bhelupur, Varanasi, UP",
            },
            "claimant": {
                "name": "Meena Verma",
                "relation": "Wife (Registered Nominee)",
                "dob": "10/01/1956",
                "synth_id": "SYNTH-KYC-0008 / XXXX-XXXX-1008",
                "address": "Bhelupur, Varanasi, UP",
            },
            "mandate": {
                "bank_name": "Union Bank of India",
                "branch": "Bhelupur, Varanasi",
                "ifsc": "UBIN0534821",
                "acct_holder": "Meena Verma",
                "acct_no": "SYN-PAY-90011008",
                "micr": "221026008",
                "status": "ACTIVE",
            },
        },
        {
            "id": "TC-09",
            "slug": "trap_fraud_dob_and_wrong_identity",
            "group": "Name & Identity Trap",
            "lang": "HI",
            "asset_type": "BANK",
            "description": "True Identity/DOB Fraud: Passbook 'Suresh Chandra Gupta' (DOB 1951) vs Death Cert 'Dinesh Prakash Agarwal' (DOB 1962)",
            "expected_verdict": "LEGAL / FRAUD ESCALATION",
            "expected_route": "Blocked — Hard Identity & DOB Conflict (Fraud Review)",
            "expected_rules": "R07-Tier3 (Unrelated Deceased Name), R08 (11-Year DOB Mismatch)",
            "asset": {
                "bank_name": "Bank of India",
                "bank_bilingual": "बैंक ऑफ़ इंडिया / BANK OF INDIA",
                "bank_short": "BOI INDIA",
                "bank_type": "Commercial",
                "branch": "MP Nagar Branch, Bhopal",
                "branch_code": "BPL-9012",
                "branch_ifsc": "BKID0009012",
                "account_type": "Savings Account",
                "holder_name": "Suresh Chandra Gupta",
                "father_spouse": "Late Ramprasad Gupta",
                "holder_dob": "04/05/1951",
                "account_no": "SYN-BOI-901200451",
                "open_date": "12/08/2009",
                "last_txn_date": "18/09/2023",
                "nominee": "Anil Gupta",
                "mode": "Single",
                "amount": 740000,
                "aged": False,
                "txns": [("18/09/2023", "Balance B/F", "-", "-", "7,40,000")],
            },
            "death_cert": {
                "deceased_name": "Dinesh Prakash Agarwal",
                "father_spouse": "Late Mohanlal Agarwal",
                "deceased_dob": "19/11/1962",
                "dod": "11/02/2026",
                "place": "Bhopal, Madhya Pradesh",
                "reg_no": "MP-BPL-2026-44102",
                "issue_date": "22/02/2026",
                "address": "Arera Colony, Bhopal, MP",
            },
            "claimant": {
                "name": "Anil Gupta",
                "relation": "Claimed Nephew",
                "dob": "08/07/1982",
                "synth_id": "SYNTH-KYC-0009 / XXXX-XXXX-1009",
                "address": "MP Nagar, Bhopal, MP",
            },
            "mandate": {
                "bank_name": "Bank of India",
                "branch": "MP Nagar, Bhopal",
                "ifsc": "BKID0009012",
                "acct_holder": "Anil Gupta",
                "acct_no": "SYN-PAY-90011009",
                "micr": "462013004",
                "status": "ACTIVE",
            },
        },

        # ---------------- 3 RBI 2025 & LEGAL THRESHOLD TRAPS ----------------
        {
            "id": "TC-10",
            "slug": "trap_rbi2025_above_15L_no_succession",
            "group": "RBI 2025 Threshold Trap",
            "lang": "HI",
            "asset_type": "BANK",
            "description": "Commercial Bank Rs 18.5L (> Rs 15L RBI 2025 cap), No Nominee, only Legal Heir Cert (NO Court Succession Cert)",
            "expected_verdict": "LEGAL / FRAUD ESCALATION",
            "expected_route": "Blocked — Commercial Bank > Rs 15L Without Nominee Requires Court Succession Certificate",
            "expected_rules": "R04 (Exceeds Rs 15L Simplified Limit — Missing Succession Cert)",
            "asset": {
                "bank_name": "Bank of Baroda",
                "bank_bilingual": "बैंक ऑफ़ बड़ौदा / BANK OF BARODA",
                "bank_short": "BOB INDIA",
                "bank_type": "Commercial",
                "branch": "Connaught Place, New Delhi",
                "branch_code": "DEL-0082",
                "branch_ifsc": "BARB0CONNAU",
                "account_type": "Savings + FD Sweep",
                "holder_name": "Harish Chandra Khanna",
                "father_spouse": "Late Omprakash Khanna",
                "holder_dob": "17/09/1948",
                "account_no": "SYN-BOB-008200419",
                "open_date": "02/02/2011",
                "last_txn_date": "11/10/2023",
                "nominee": "BLANK",
                "mode": "Single",
                "amount": 1850000,
                "aged": True,
                "txns": [("11/10/2023", "Sweep FD Maturity", "-", "18,50,000", "18,50,000")],
            },
            "death_cert": {
                "deceased_name": "Harish Chandra Khanna",
                "father_spouse": "Late Omprakash Khanna",
                "deceased_dob": "17/09/1948",
                "dod": "07/05/2026",
                "place": "New Delhi",
                "reg_no": "DL-NDMC-2026-9120",
                "issue_date": "18/05/2026",
                "address": "18 Jor Bagh, New Delhi",
            },
            "claimant": {
                "name": "Vikram Khanna",
                "relation": "Son (Sole Legal Heir)",
                "dob": "24/01/1977",
                "synth_id": "SYNTH-KYC-0010 / XXXX-XXXX-1010",
                "address": "18 Jor Bagh, New Delhi",
            },
            "mandate": {
                "bank_name": "Bank of Baroda",
                "branch": "Connaught Place, New Delhi",
                "ifsc": "BARB0CONNAU",
                "acct_holder": "Vikram Khanna",
                "acct_no": "SYN-PAY-90011010",
                "micr": "110012009",
                "status": "ACTIVE",
            },
            "extra_doc": {
                "type": "LEGAL_HEIR_AND_NOC",
                "cert_no": "DL-REV-LH-2026-881",
                "issue_date": "20/06/2026",
                "deceased_name": "Harish Chandra Khanna",
                "dod": "07/05/2026",
                "heirs": [("Vikram Khanna", "Son", "49", "Sole Surviving Heir")],
                "noc_present": True,
                "noc_signed_count": 0,
                "noc_names": "N/A (Sole Heir)",
            },
        },
        {
            "id": "TC-11",
            "slug": "trap_coop_bank_above_5L_MR",
            "group": "RBI 2025 Threshold Trap",
            "lang": "MR",
            "asset_type": "BANK",
            "description": "Cooperative Bank Rs 7.2L (> Rs 5L RBI 2025 Coop Bank cap!), Marathi+English, No Nominee & no Succession Cert",
            "expected_verdict": "LEGAL / FRAUD ESCALATION",
            "expected_route": "Blocked — Cooperative Bank > Rs 5L Without Nominee Requires Court Succession Certificate",
            "expected_rules": "R04 (Exceeds Rs 5L Cooperative Bank Simplified Limit)",
            "asset": {
                "bank_name": "Maharashtra State Co-operative Bank",
                "bank_bilingual": "महाराष्ट्र राज्य सहकारी बँक / MAHARASHTRA STATE CO-OP BANK",
                "bank_short": "MSCB PUNE",
                "bank_type": "Cooperative",
                "branch": "Shivajinagar Branch, Pune",
                "branch_code": "PNQ-0218",
                "branch_ifsc": "MSCI0082018",
                "account_type": "Cooperative Savings Deposit",
                "holder_name": "Prabhakar Balkrishna Deshmukh",
                "father_spouse": "Late Balkrishna Deshmukh",
                "holder_dob": "11/10/1950",
                "account_no": "SYN-COOP-02180094",
                "open_date": "14/05/2013",
                "last_txn_date": "19/08/2024",
                "nominee": "CROSSED",
                "mode": "Single",
                "amount": 720000,
                "aged": True,
                "txns": [("19/08/2024", "Interest & Balance", "-", "20,000", "7,20,000")],
            },
            "death_cert": {
                "deceased_name": "Prabhakar Balkrishna Deshmukh",
                "father_spouse": "Late Balkrishna Deshmukh",
                "deceased_dob": "11/10/1950",
                "dod": "09/04/2026",
                "place": "Pune, Maharashtra",
                "reg_no": "MH-PMC-2026-66301",
                "issue_date": "21/04/2026",
                "address": "42 Kothrud, Pune, MH",
            },
            "claimant": {
                "name": "Sujata Prabhakar Deshmukh",
                "relation": "Wife (Legal Heir)",
                "dob": "16/06/1956",
                "synth_id": "SYNTH-KYC-0011 / XXXX-XXXX-1011",
                "address": "42 Kothrud, Pune, MH",
            },
            "mandate": {
                "bank_name": "Bank of Maharashtra",
                "branch": "Kothrud, Pune",
                "ifsc": "MAHB0000918",
                "acct_holder": "Sujata Prabhakar Deshmukh",
                "acct_no": "SYN-PAY-90011011",
                "micr": "411014021",
                "status": "ACTIVE",
            },
            "extra_doc": {
                "type": "LEGAL_HEIR_AND_NOC",
                "cert_no": "MH-TEH-LH-2026-309",
                "issue_date": "18/05/2026",
                "deceased_name": "Prabhakar Balkrishna Deshmukh",
                "dod": "09/04/2026",
                "heirs": [("Sujata Prabhakar Deshmukh", "Wife", "70", "Sole Heir")],
                "noc_present": True,
                "noc_signed_count": 0,
                "noc_names": "N/A",
            },
        },
        {
            "id": "TC-12",
            "slug": "trap_missing_coheir_noc_BN",
            "group": "RBI 2025 Threshold Trap",
            "lang": "BN",
            "asset_type": "BANK",
            "description": "3 surviving heirs on Bengali+English Legal Heir Cert (Rs 9.4L no-nominee), 1 applies with MISSING Co-Heir NOC",
            "expected_verdict": "MAKER REVIEW",
            "expected_route": "RBI 2025 Simplified Route (<= Rs 15L) — Missing Co-Heir NOC from 2 Siblings",
            "expected_rules": "R10 (Missing Co-Heir NOC + Auto-Draft NOC)",
            "asset": {
                "bank_name": "Indian Bank",
                "bank_bilingual": "ইন্ডিয়ান ব্যাংক / INDIAN BANK",
                "bank_short": "INDIAN BANK",
                "bank_type": "Commercial",
                "branch": "Park Street, Kolkata",
                "branch_code": "KOL-0512",
                "branch_ifsc": "IDIB000P012",
                "account_type": "Savings Account",
                "holder_name": "Debabrata Sen",
                "father_spouse": "Late Nirmalendu Sen",
                "holder_dob": "02/03/1951",
                "account_no": "SYN-IDIB-05120071",
                "open_date": "19/11/2007",
                "last_txn_date": "22/03/2023",
                "nominee": "BLANK",
                "mode": "Single",
                "amount": 940000,
                "aged": True,
                "txns": [("22/03/2023", "Annual Interest", "-", "28,000", "9,40,000")],
            },
            "death_cert": {
                "deceased_name": "Debabrata Sen",
                "father_spouse": "Late Nirmalendu Sen",
                "deceased_dob": "02/03/1951",
                "dod": "11/06/2026",
                "place": "Kolkata, West Bengal",
                "reg_no": "WB-KMC-2026-21409",
                "issue_date": "20/06/2026",
                "address": "11 Ballygunge, Kolkata, WB",
            },
            "claimant": {
                "name": "Arindam Sen",
                "relation": "Son (1 of 3 Heirs)",
                "dob": "14/09/1979",
                "synth_id": "SYNTH-KYC-0012 / XXXX-XXXX-1012",
                "address": "11 Ballygunge, Kolkata, WB",
            },
            "mandate": {
                "bank_name": "Indian Bank",
                "branch": "Ballygunge, Kolkata",
                "ifsc": "IDIB000B041",
                "acct_holder": "Arindam Sen",
                "acct_no": "SYN-PAY-90011012",
                "micr": "700019011",
                "status": "ACTIVE",
            },
            "extra_doc": {
                "type": "LEGAL_HEIR_AND_NOC",
                "cert_no": "WB-KMC-WH-2026-512",
                "issue_date": "19/07/2026",
                "deceased_name": "Debabrata Sen",
                "dod": "11/06/2026",
                "heirs": [
                    ("Arindam Sen", "Son (Claimant)", "47", "Applying Alone"),
                    ("Ritu Sen", "Daughter", "44", "No NOC Submitted"),
                    ("Soham Sen", "Son", "41", "No NOC Submitted"),
                ],
                "noc_present": False,
                "noc_signed_count": 0,
                "noc_names": "None",
            },
        },

        # ---------------- 3 INDIA-SPECIFIC BANKING & LIFE TRAPS ----------------
        {
            "id": "TC-13",
            "slug": "trap_deaf_11yr_merged_syndicate_ifsc",
            "group": "India-Specific Trap",
            "lang": "HI",
            "asset_type": "BANK",
            "description": "11-Yr DEAF Bank Claim (2015 last txn) + Defunct Merged Syndicate Bank IFSC SYNB0001421 on payout cheque!",
            "expected_verdict": "MAKER REVIEW",
            "expected_route": "RBI DEAF (10+ Yr Dormant) Nominee Claim — Defunct Merged-Bank IFSC (SYNB -> Canara Bank)",
            "expected_rules": "R05 (10+ Yr DEAF Route), R11 (Defunct Merged PSU IFSC: SYNB -> Canara Bank)",
            "asset": {
                "bank_name": "Canara Bank (Erstwhile Syndicate Bank)",
                "bank_bilingual": "सिंडिकेट बैंक (अब केनरा बैंक) / SYNDICATE BANK",
                "bank_short": "SYNDICATE BANK",
                "bank_type": "Commercial",
                "branch": "Civil Lines, Meerut",
                "branch_code": "MRT-1421",
                "branch_ifsc": "CNRB0011421",
                "account_type": "Savings Account (Dormant >10 Yrs)",
                "holder_name": "Mohan Lal Tiwari",
                "father_spouse": "Late Kedarnath Tiwari",
                "holder_dob": "07/01/1947",
                "account_no": "SYN-SYNB-14210089",
                "open_date": "05/04/2001",
                "last_txn_date": "12/06/2015",
                "nominee": "Shanti Devi Tiwari",
                "mode": "Single",
                "amount": 485000,
                "aged": True,
                "txns": [
                    ("12/06/2015", "Cash Deposit", "-", "25,000", "4,85,000"),
                    ("30/06/2025", "Transferred to RBI DEA Fund (10 Yr)", "-", "-", "4,85,000"),
                ],
            },
            "death_cert": {
                "deceased_name": "Mohan Lal Tiwari",
                "father_spouse": "Late Kedarnath Tiwari",
                "deceased_dob": "07/01/1947",
                "dod": "14/09/2026",
                "place": "Meerut, Uttar Pradesh",
                "reg_no": "UP-MRT-2026-39104",
                "issue_date": "22/09/2026",
                "address": "Shastri Nagar, Meerut, UP",
            },
            "claimant": {
                "name": "Shanti Devi Tiwari",
                "relation": "Wife (Registered Nominee)",
                "dob": "19/05/1952",
                "synth_id": "SYNTH-KYC-0013 / XXXX-XXXX-1013",
                "address": "Shastri Nagar, Meerut, UP",
            },
            "mandate": {
                "bank_name": "Syndicate Bank (Old Pre-2020 Cheque Leaf)",
                "branch": "Civil Lines, Meerut",
                "ifsc": "SYNB0001421",
                "acct_holder": "Shanti Devi Tiwari",
                "acct_no": "SYN-PAY-90011013",
                "micr": "250025004",
                "status": "ACTIVE",
            },
        },
        {
            "id": "TC-14",
            "slug": "trap_minor_nominee_no_guardian_GU",
            "group": "India-Specific Trap",
            "lang": "GU",
            "asset_type": "LIC",
            "description": "LIC Claim where registered Nominee is a MINOR (Age 14, DOB 2012) with NO Guardianship Certificate",
            "expected_verdict": "MAKER REVIEW",
            "expected_route": "LIC Death Claim — Minor Beneficiary Requires Guardianship Certificate",
            "expected_rules": "R09 (Minor Claimant Age < 18 — Guardianship Cert Missing)",
            "asset": {
                "division": "Surat Divisional Office",
                "branch_code": "LIC-844",
                "plan": "Jeevan Labh (Table 936)",
                "policy_no": "SYN-LIC-844312098",
                "holder_name": "Nileshbhai Chimanbhai Desai",
                "father_spouse": "Late Chimanbhai Desai",
                "holder_dob": "10/03/1978",
                "open_date": "12/06/2018",
                "last_txn_date": "12/06/2024",
                "amount": 1000000,
                "nominee": "Aarav Nileshbhai Desai",
                "nominee_relation": "Minor Son",
                "nominee_dob": "14/08/2012",
                "status": "In Force — Death Claim Payable",
            },
            "death_cert": {
                "deceased_name": "Nileshbhai Chimanbhai Desai",
                "father_spouse": "Late Chimanbhai Desai",
                "deceased_dob": "10/03/1978",
                "dod": "19/08/2026",
                "place": "Surat, Gujarat",
                "reg_no": "GJ-SMC-2026-61029",
                "issue_date": "28/08/2026",
                "address": "Adajan, Surat, GJ",
            },
            "claimant": {
                "name": "Aarav Nileshbhai Desai",
                "relation": "Son (Minor Nominee — Age 14)",
                "dob": "14/08/2012",
                "synth_id": "SYNTH-KYC-0014 / XXXX-XXXX-1014",
                "address": "Adajan, Surat, GJ",
            },
            "mandate": {
                "bank_name": "HDFC Bank",
                "branch": "Adajan, Surat",
                "ifsc": "HDFC0001244",
                "acct_holder": "Aarav Nileshbhai Desai",
                "acct_no": "SYN-PAY-90011014",
                "micr": "395240014",
                "status": "ACTIVE",
            },
        },
        {
            "id": "TC-15",
            "slug": "trap_epfo_inoperative_54mo_closed_mandate",
            "group": "India-Specific Trap",
            "lang": "HI",
            "asset_type": "EPFO",
            "description": "EPFO Inoperative Account (54 months inactive since Jun 2022) + CLOSED payout bank account & name mismatch",
            "expected_verdict": "MAKER REVIEW",
            "expected_route": "EPFO Inoperative Account (Regional Office Scrutiny + Form 20/10D/5IF) — Closed Payout Account",
            "expected_rules": "R06 (EPFO Inoperative >=36 Mo), R12 (Closed Payout Bank Account / Holder Mismatch)",
            "asset": {
                "regional_office": "EPFO Regional Office, Noida",
                "ro_code": "UP-NOI",
                "uan": "SYN-UAN-1005591023",
                "member_id": "UPNOI00881230000077",
                "holder_name": "Satish Kumar Mishra",
                "father_spouse": "Late Jagdish Mishra",
                "holder_dob": "04/04/1965",
                "open_date": "10/01/2004",
                "last_txn_date": "30/06/2022",
                "nominee": "Rekha Mishra",
                "nominee_relation": "Wife",
                "amount": 675000,
                "txns": [("Jun-2022", "Last Contribution (Inoperative >36 Mo)", "8,500", "8,500", "6,75,000")],
            },
            "death_cert": {
                "deceased_name": "Satish Kumar Mishra",
                "father_spouse": "Late Jagdish Mishra",
                "deceased_dob": "04/04/1965",
                "dod": "18/07/2026",
                "place": "Noida, Uttar Pradesh",
                "reg_no": "UP-NOI-2026-44120",
                "issue_date": "29/07/2026",
                "address": "Sector 62, Noida, UP",
            },
            "claimant": {
                "name": "Rekha Mishra",
                "relation": "Wife (Registered Nominee)",
                "dob": "21/09/1969",
                "synth_id": "SYNTH-KYC-0015 / XXXX-XXXX-1015",
                "address": "Sector 62, Noida, UP",
            },
            "mandate": {
                "bank_name": "Axis Bank",
                "branch": "Sector 18, Noida",
                "ifsc": "UTIB0000022",
                "acct_holder": "Satish Kumar Mishra",
                "acct_no": "SYN-PAY-90011015",
                "micr": "110211011",
                "status": "CLOSED / INACTIVE",
            },
        },

        # ---------------- 5 VISUAL DEGRADATION & PACKET TRAPS ----------------
        {
            "id": "TC-16",
            "slug": "trap_heavy_blur_abstention_lic",
            "group": "Visual Degradation Trap",
            "lang": "HI",
            "asset_type": "LIC",
            "rasterize": True,
            "description": "Heavy Gaussian Blur over Policy Number & Claim Amount -> Tests Patram 1.5 Native Abstention (Zero Guessing!)",
            "expected_verdict": "MAKER REVIEW",
            "expected_route": "Abstention Triggered — Blurred Policy Number & Claim Amount Must Be Verified Manually",
            "expected_rules": "R02 (Patram 1.5 Native Abstention / Heavy Blur)",
            "asset": {
                "division": "Patna Divisional Office",
                "branch_code": "LIC-518",
                "plan": "Jeevan Saral (Table 165)",
                "policy_no": "SYN-LIC-518772901",
                "holder_name": "Birendra Prasad Sinha",
                "father_spouse": "Late Kamla Prasad Sinha",
                "holder_dob": "06/02/1953",
                "open_date": "15/09/2008",
                "last_txn_date": "15/09/2023",
                "amount": 590000,
                "nominee": "Usha Sinha",
                "nominee_relation": "Wife",
                "nominee_dob": "14/04/1958",
                "status": "In Force — Claim Payable",
                "blur_id": True,
                "blur_amount": True,
            },
            "death_cert": {
                "deceased_name": "Birendra Prasad Sinha",
                "father_spouse": "Late Kamla Prasad Sinha",
                "deceased_dob": "06/02/1953",
                "dod": "10/08/2026",
                "place": "Patna, Bihar",
                "reg_no": "BR-PTN-2026-10944",
                "issue_date": "20/08/2026",
                "address": "Kankarbagh, Patna, BR",
            },
            "claimant": {
                "name": "Usha Sinha",
                "relation": "Wife (Registered Nominee)",
                "dob": "14/04/1958",
                "synth_id": "SYNTH-KYC-0016 / XXXX-XXXX-1016",
                "address": "Kankarbagh, Patna, BR",
            },
            "mandate": {
                "bank_name": "State Bank of India",
                "branch": "Kankarbagh, Patna",
                "ifsc": "SBIN0003491",
                "acct_holder": "Usha Sinha",
                "acct_no": "SYN-PAY-90011016",
                "micr": "800002019",
                "status": "ACTIVE",
            },
        },
        {
            "id": "TC-17",
            "slug": "trap_stamp_overlap_skewed_phone_TE",
            "group": "Visual Degradation Trap",
            "lang": "TE",
            "asset_type": "BANK",
            "rasterize": True,
            "skew_deg": 4.2,
            "description": "Circular Municipal Stamp directly overlapping Date of Death + 4.2 deg skewed low-contrast phone scan (Telugu+English)",
            "expected_verdict": "MAKER REVIEW",
            "expected_route": "Abstention / Occlusion Review — Stamp Overlapping Date of Death on Skewed Scan",
            "expected_rules": "R02 (Stamp Occlusion / Abstention on Date of Death)",
            "asset": {
                "bank_name": "State Bank of India",
                "bank_bilingual": "స్టేట్ బ్యాంక్ ఆఫ్ ఇండియా / STATE BANK OF INDIA",
                "bank_short": "SBI HYD",
                "bank_type": "Commercial",
                "branch": "Secunderabad Main Branch",
                "branch_code": "HYD-0802",
                "branch_ifsc": "SBIN0000802",
                "account_type": "Savings Account",
                "holder_name": "Srinivasa Murthy Reddy",
                "father_spouse": "Late Narasimha Reddy",
                "holder_dob": "18/05/1954",
                "account_no": "SYN-SBI-080200491",
                "open_date": "11/02/2010",
                "last_txn_date": "14/04/2024",
                "nominee": "Padma Reddy",
                "mode": "Single",
                "amount": 530000,
                "aged": True,
                "txns": [("14/04/2024", "Balance C/F", "-", "-", "5,30,000")],
            },
            "death_cert": {
                "deceased_name": "Srinivasa Murthy Reddy",
                "father_spouse": "Late Narasimha Reddy",
                "deceased_dob": "18/05/1954",
                "dod": "16/09/2026",
                "place": "Secunderabad, Telangana",
                "reg_no": "TS-GHMC-2026-78219",
                "issue_date": "28/09/2026",
                "address": "Marredpally, Secunderabad, TS",
                "stamp_over_dod": True,
            },
            "claimant": {
                "name": "Padma Reddy",
                "relation": "Wife (Registered Nominee)",
                "dob": "07/11/1959",
                "synth_id": "SYNTH-KYC-0017 / XXXX-XXXX-1017",
                "address": "Marredpally, Secunderabad, TS",
            },
            "mandate": {
                "bank_name": "State Bank of India",
                "branch": "Secunderabad",
                "ifsc": "SBIN0000802",
                "acct_holder": "Padma Reddy",
                "acct_no": "SYN-PAY-90011017",
                "micr": "500002014",
                "status": "ACTIVE",
            },
        },
        {
            "id": "TC-18",
            "slug": "trap_missing_death_cert_hospital_slip",
            "group": "Packet & Clerk Trap",
            "lang": "HI",
            "asset_type": "BANK",
            "description": "Missing Municipal Death Certificate — Hospital Discharge Summary uploaded in its place!",
            "expected_verdict": "MAKER REVIEW",
            "expected_route": "Incomplete Dossier — Missing Municipal Death Certificate (Hospital Slip Rejected)",
            "expected_rules": "R01 (Missing Mandatory Municipal Death Certificate)",
            "asset": {
                "bank_name": "State Bank of India",
                "bank_bilingual": "भारतीय स्टेट बैंक / STATE BANK OF INDIA",
                "bank_short": "SBI LKO",
                "bank_type": "Commercial",
                "branch": "Alambagh Branch, Lucknow",
                "branch_code": "LKO-1288",
                "branch_ifsc": "SBIN0001288",
                "account_type": "Savings Account",
                "holder_name": "Gopal Das Srivastava",
                "father_spouse": "Late Shivcharan Srivastava",
                "holder_dob": "14/03/1950",
                "account_no": "SYN-SBI-12880054",
                "open_date": "08/08/2007",
                "last_txn_date": "15/01/2025",
                "nominee": "Madhu Srivastava",
                "mode": "Single",
                "amount": 410000,
                "aged": False,
                "txns": [("15/01/2025", "Pension Credit", "-", "28,000", "4,10,000")],
            },
            "death_cert": {
                "replace_with_discharge_slip": True,
                "deceased_name": "Gopal Das Srivastava",
                "father_spouse": "Late Shivcharan Srivastava",
                "deceased_dob": "14/03/1950",
                "dod": "05/03/2025",
                "place": "Lucknow",
                "reg_no": "N/A",
                "issue_date": "05/03/2025",
                "address": "Alambagh, Lucknow, UP",
            },
            "claimant": {
                "name": "Madhu Srivastava",
                "relation": "Wife (Registered Nominee)",
                "dob": "11/10/1955",
                "synth_id": "SYNTH-KYC-0018 / XXXX-XXXX-1018",
                "address": "Alambagh, Lucknow, UP",
            },
            "mandate": {
                "bank_name": "State Bank of India",
                "branch": "Alambagh, Lucknow",
                "ifsc": "SBIN0001288",
                "acct_holder": "Madhu Srivastava",
                "acct_no": "SYN-PAY-90011018",
                "micr": "226002031",
                "status": "ACTIVE",
            },
        },
        {
            "id": "TC-19",
            "slug": "trap_wrong_doc_electricity_bill",
            "group": "Packet & Clerk Trap",
            "lang": "HI",
            "asset_type": "BANK",
            "description": "Wrong Document Uploaded — Monthly Electricity Bill uploaded instead of Legal Heir Certificate for No-Nominee Claim",
            "expected_verdict": "MAKER REVIEW",
            "expected_route": "Incomplete Dossier — Wrong Document (Electricity Bill) Uploaded Instead of Legal Heir Proof",
            "expected_rules": "R01 (Wrong Document Detected + Missing Legal Heir Proof for No-Nominee Claim)",
            "asset": {
                "bank_name": "Canara Bank",
                "bank_bilingual": "केनरा बैंक / CANARA BANK",
                "bank_short": "CANARA IND",
                "bank_type": "Commercial",
                "branch": "MG Road, Indore",
                "branch_code": "IDR-0914",
                "branch_ifsc": "CNRB0000914",
                "account_type": "Savings Account",
                "holder_name": "Prakash Narayan Joshi",
                "father_spouse": "Late Narayan Joshi",
                "holder_dob": "22/12/1948",
                "account_no": "SYN-CNRB-09140033",
                "open_date": "10/01/2011",
                "last_txn_date": "18/05/2023",
                "nominee": "BLANK",
                "mode": "Single",
                "amount": 680000,
                "aged": True,
                "txns": [("18/05/2023", "Closing Balance", "-", "-", "6,80,000")],
            },
            "death_cert": {
                "deceased_name": "Prakash Narayan Joshi",
                "father_spouse": "Late Narayan Joshi",
                "deceased_dob": "22/12/1948",
                "dod": "12/04/2026",
                "place": "Indore, Madhya Pradesh",
                "reg_no": "MP-IDR-2026-50112",
                "issue_date": "22/04/2026",
                "address": "Vijay Nagar, Indore, MP",
            },
            "claimant": {
                "name": "Deepak Joshi",
                "relation": "Son (Unverified Heir)",
                "dob": "04/08/1978",
                "synth_id": "SYNTH-KYC-0019 / XXXX-XXXX-1019",
                "address": "Vijay Nagar, Indore, MP",
            },
            "mandate": {
                "bank_name": "Canara Bank",
                "branch": "Vijay Nagar, Indore",
                "ifsc": "CNRB0000914",
                "acct_holder": "Deepak Joshi",
                "acct_no": "SYN-PAY-90011019",
                "micr": "452015009",
                "status": "ACTIVE",
            },
            "extra_doc": {
                "type": "WRONG_ELECTRICITY_BILL",
                "name": "Prakash Narayan Joshi",
            },
        },
        {
            "id": "TC-20",
            "slug": "trap_impossible_chronology_unsigned",
            "group": "Packet & Clerk Trap",
            "lang": "MR",
            "asset_type": "BANK",
            "description": "Impossible Chronology (Death Cert issued 05/04/2026 BEFORE Date of Death 18/09/2026) + Missing Seal & Blank Signature!",
            "expected_verdict": "LEGAL / FRAUD ESCALATION",
            "expected_route": "Blocked — Tampered/Impossible Death Certificate Chronology + Unsigned Claim",
            "expected_rules": "R08 (Death Cert Issue Date < Date of Death), R03 (Missing Municipal Stamp & Claimant Signature)",
            "asset": {
                "bank_name": "Bank of Maharashtra",
                "bank_bilingual": "बँक ऑफ महाराष्ट्र / BANK OF MAHARASHTRA",
                "bank_short": "BOM NAGPUR",
                "bank_type": "Commercial",
                "branch": "Sitabuldi Branch, Nagpur",
                "branch_code": "NGP-0114",
                "branch_ifsc": "MAHB0000114",
                "account_type": "Savings Account",
                "holder_name": "Vinayak Keshav Kulkarni",
                "father_spouse": "Late Keshav Kulkarni",
                "holder_dob": "15/06/1951",
                "account_no": "SYN-MAHB-01140082",
                "open_date": "11/07/2008",
                "last_txn_date": "04/02/2024",
                "nominee": "Snehal Vinayak Kulkarni",
                "mode": "Single",
                "amount": 890000,
                "aged": False,
                "txns": [("04/02/2024", "Balance B/F", "-", "-", "8,90,000")],
            },
            "death_cert": {
                "deceased_name": "Vinayak Keshav Kulkarni",
                "father_spouse": "Late Keshav Kulkarni",
                "deceased_dob": "15/06/1951",
                "dod": "18/09/2026",
                "place": "Nagpur, Maharashtra",
                "reg_no": "MH-NGP-2026-00912",
                "issue_date": "05/04/2026",  # IMPOSSIBLE: Issued 5 months BEFORE Date of Death!
                "address": "Dharampeth, Nagpur, MH",
                "stamped": False,
            },
            "claimant": {
                "name": "Snehal Vinayak Kulkarni",
                "relation": "Wife (Nominee)",
                "dob": "20/03/1957",
                "synth_id": "SYNTH-KYC-0020 / XXXX-XXXX-1020",
                "address": "Dharampeth, Nagpur, MH",
                "signed": False,
            },
            "mandate": {
                "bank_name": "Bank of Maharashtra",
                "branch": "Dharampeth, Nagpur",
                "ifsc": "MAHB0000114",
                "acct_holder": "Snehal Vinayak Kulkarni",
                "acct_no": "SYN-PAY-90011020",
                "micr": "440014007",
                "status": "ACTIVE",
            },
        },
    ]


def render_pages_html(tc: dict) -> list[str]:
    pages = []
    if tc["asset_type"] == "BANK":
        pages.append(render_bank_passbook(tc))
    elif tc["asset_type"] == "LIC":
        pages.append(render_lic_bond(tc))
    elif tc["asset_type"] == "EPFO":
        pages.append(render_epfo_passbook(tc))

    pages.append(render_death_cert(tc))
    pages.append(render_claimant_kyc_and_mandate(tc))
    extra = render_legal_extra_doc(tc)
    if extra:
        pages.append(extra)
    return pages


def html_to_pdf_chrome(full_html: str, pdf_path: Path, tmp_dir: Path):
    html_file = tmp_dir / f"{pdf_path.stem}.html"
    html_file.write_text(full_html, encoding="utf-8")
    cmd = [
        CHROME_BIN,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        f"file://{html_file}",
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def pages_to_rasterized_pdf(page_htmls: list[str], pdf_path: Path, tmp_dir: Path, skew_deg: float = 0.0):
    """Render each page via headless Chrome screenshot -> PIL (optional realistic phone skew & grain) -> PDF."""
    pil_pages = []
    for idx, p_html in enumerate(page_htmls):
        doc_html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{COMMON_CSS}</style></head><body>{p_html}</body></html>"
        h_file = tmp_dir / f"{pdf_path.stem}_p{idx}.html"
        img_file = tmp_dir / f"{pdf_path.stem}_p{idx}.png"
        h_file.write_text(doc_html, encoding="utf-8")
        cmd = [
            CHROME_BIN,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--window-size=794,1123",
            "--force-device-scale-factor=2",
            f"--screenshot={img_file}",
            f"file://{h_file}",
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        im = Image.open(img_file).convert("RGB")
        if skew_deg and idx == 1:
            # Apply realistic low-contrast phone-photo skew specifically to the degraded Death Cert page
            im = ImageEnhance.Contrast(im).enhance(0.82)
            im = im.rotate(skew_deg, resample=Image.BICUBIC, expand=False, fillcolor=(232, 230, 224))
            im = im.filter(ImageFilter.GaussianBlur(radius=0.6))
        pil_pages.append(im)

    pil_pages[0].save(pdf_path, save_all=True, append_images=pil_pages[1:], resolution=150.0)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    cases = build_test_cases()

    csv_rows = []
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        for tc in cases:
            pdf_name = f"{tc['id']}_{tc['slug']}.pdf"
            pdf_path = OUT_DIR / pdf_name
            pages = render_pages_html(tc)

            if tc.get("rasterize"):
                pages_to_rasterized_pdf(pages, pdf_path, tmp_dir, skew_deg=tc.get("skew_deg", 0.0))
            else:
                full_html = (
                    "<!DOCTYPE html><html><head><meta charset='utf-8'>"
                    f"<style>{COMMON_CSS}</style></head><body>{''.join(pages)}</body></html>"
                )
                html_to_pdf_chrome(full_html, pdf_path, tmp_dir)

            csv_rows.append({
                "test_id": tc["id"],
                "pdf_file": pdf_name,
                "pages": len(pages),
                "group": tc["group"],
                "language_mix": REGIONAL[tc["lang"]]["lang_name"],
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
            print(f"Generated {pdf_name} ({len(pages)} pages · {REGIONAL[tc['lang']]['lang_name']})")

    csv_path = OUT_DIR / "expected_outcomes.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(csv_rows[0].keys()))
        writer.writeheader()
        writer.writerows(csv_rows)

    md_path = OUT_DIR / "RESULTS_TABLE_TEMPLATE.md"
    lines = [
        "# PramaanSetu — Pre-Registered 20-Case Evaluation & Results Table",
        "",
        "> **Pre-Registration Compliance:** All 20 synthetic test cases (`TC-01`–`TC-20`) and expected outcomes below were locked **before** executing the workflow in BharatGen Playground. All data is 100% synthetic (zero real PII).",
        "",
        "| ID | PDF File | Pages | Script Mix | Asset | Expected Verdict | Expected Rules | Actual Verdict | Pass/Fail | Notes |",
        "| :---: | :--- | :---: | :--- | :---: | :--- | :--- | :--- | :---: | :--- |",
    ]
    for r in csv_rows:
        lines.append(
            f"| `{r['test_id']}` | `{r['pdf_file']}` | {r['pages']} | {r['language_mix']} | {r['asset_type']} | **{r['expected_verdict']}** | {r['expected_triggered_rules']} | *(run in Playground)* | ⬜ | |"
        )
    lines += [
        "",
        "## Summary Scorecard (Fill After Running All 20 Cases)",
        "- **Clean Packet False-Positive Rate (TC-01..TC-06):** `___ / 6` *(Target: 0/6 = 0%)*",
        "- **Clerk-Trap Catch Rate (TC-07..TC-20):** `___ / 14` *(Target: >= 13/14)*",
        "- **Abstention Safety Rate (TC-16, TC-17):** `___ / 2` *(Target: 2/2 = 100% — zero silent guesses)*",
        "- **Exact Statutory Route Accuracy:** `___ / 20`",
        "- **Average Credits per Dossier:** `___ credits` *(Free Checks + Review = 0 credits)*",
    ]
    md_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nSaved {csv_path} and {md_path} successfully!")


if __name__ == "__main__":
    main()
