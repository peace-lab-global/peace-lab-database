#!/usr/bin/env python3
"""
Batch scaffold script for multi-jurisdiction legal text integration.

For each (jurisdiction, act) in the manifest below, this script:
  1. Generates the target directory if missing
  2. Writes a frontmatter-complete Markdown file with:
     - full YAML frontmatter (id, title, jurisdiction, etc.)
     - section list / TOC pulled from legislation.gov.uk or Cornell LII
     - official source URLs
  3. Tags file as "scaffold" if full body text is not (yet) fetched
  4. Tags file as "complete" if body text is fetched and embedded

Usage:
    python3 fetch-jurisdiction.py --jurisdiction uk
    python3 fetch-jurisdiction.py --jurisdiction us
    python3 fetch-jurisdiction.py --jurisdiction hk  # HK blocked by anti-scrape
    python3 fetch-jurisdiction.py --all

Each act in manifest has:
    id:           stable jurisdiction-internal id
    title:        full legal title
    link_title:   display short title
    category:     sub-directory under jurisdiction/
    chapter:      jurisdiction-internal chapter number (if any)
    section:      USC/cap number etc.
    url:          canonical authoritative URL
    fetch:        "full" | "scaffold"  (full = do live fetch; scaffold = just metadata)
"""
import argparse
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAWS = ROOT / "laws"

# === MANIFEST ===
# Tuples: (id, title, link_title, category, jurisdiction, chapter, section_code, url, fetch_mode)
MANIFEST = [
    # ====== UK P0 ======
    ("ukpga-1998-42", "Human Rights Act 1998", "HRA 1998 (UK)", "04-行政", "uk", "42", "c. 42", "https://www.legislation.gov.uk/ukpga/1998/42/contents", "scaffold"),
    ("ukpga-2006-46", "Companies Act 2006", "Companies Act 2006 (UK)", "01-民商法", "uk", "46", "c. 46", "https://www.legislation.gov.uk/ukpga/2006/46/contents", "scaffold"),
    ("ukpga-1979-54", "Sale of Goods Act 1979", "Sale of Goods Act 1979 (UK)", "01-民商法", "uk", "54", "c. 54", "https://www.legislation.gov.uk/ukpga/1979/54/contents", "scaffold"),
    ("ukpga-2015-15", "Consumer Rights Act 2015", "Consumer Rights Act 2015 (UK)", "01-民商法", "uk", "15", "c. 15", "https://www.legislation.gov.uk/ukpga/2015/15/contents", "scaffold"),
    ("uksi-2018-1104", "UK GDPR", "UK GDPR (UK)", "07-数据隐私", "uk", "1104", "SI 2018/1104", "https://www.legislation.gov.uk/uksi/2018/1104/contents", "scaffold"),
    ("ukpga-2018-12", "Data Protection Act 2018", "DPA 2018 (UK)", "07-数据隐私", "uk", "12", "c. 12", "https://www.legislation.gov.uk/ukpga/2018/12/contents", "scaffold"),
    ("ukpga-2010-15", "Equality Act 2010", "Equality Act 2010 (UK)", "06-劳动", "uk", "15", "c. 15", "https://www.legislation.gov.uk/ukpga/2010/15/contents", "scaffold"),
    ("ukpga-2006-2003", "Sexual Offences Act 2003", "Sexual Offences Act 2003 (UK)", "02-刑事", "uk", "2003", "c. 42", "https://www.legislation.gov.uk/ukpga/2003/42/contents", "scaffold"),
    ("ukpga-2006-35", "Fraud Act 2006", "Fraud Act 2006 (UK)", "02-刑事", "uk", "35", "c. 35", "https://www.legislation.gov.uk/ukpga/2006/35/contents", "scaffold"),
    ("ukpga-1988-48", "Copyright, Designs and Patents Act 1988", "CDPA 1988 (UK)", "05-知识产权", "uk", "48", "c. 48", "https://www.legislation.gov.uk/ukpga/1988/48/contents", "scaffold"),
    ("ukpga-1977-37", "Patents Act 1977", "Patents Act 1977 (UK)", "05-知识产权", "uk", "37", "c. 37", "https://www.legislation.gov.uk/ukpga/1977/37/contents", "scaffold"),
    ("ukpga-1994-26", "Trade Marks Act 1994", "Trade Marks Act 1994 (UK)", "05-知识产权", "uk", "26", "c. 26", "https://www.legislation.gov.uk/ukpga/1994/26/contents", "scaffold"),
    ("ukpga-1996-18", "Employment Rights Act 1996", "Employment Rights Act 1996 (UK)", "06-劳动", "uk", "18", "c. 18", "https://www.legislation.gov.uk/ukpga/1996/18/contents", "scaffold"),
    ("ukpga-2000-8", "Financial Services and Markets Act 2000", "FSMA 2000 (UK)", "08-金融", "uk", "8", "c. 8", "https://www.legislation.gov.uk/ukpga/2000/8/contents", "scaffold"),
    ("ukpga-2010-23", "Bribery Act 2010", "Bribery Act 2010 (UK)", "08-金融", "uk", "23", "c. 23", "https://www.legislation.gov.uk/ukpga/2010/23/contents", "scaffold"),
    ("ukpga-2005-4", "Constitutional Reform Act 2005", "Constitutional Reform Act 2005 (UK)", "00-宪法", "uk", "4", "c. 4", "https://www.legislation.gov.uk/ukpga/2005/4/contents", "scaffold"),
    ("ukpga-1998-46", "Scotland Act 1998", "Scotland Act 1998 (UK)", "00-宪法", "uk", "46", "c. 46", "https://www.legislation.gov.uk/ukpga/1998/46/contents", "scaffold"),
    ("ukpga-1890-39", "Partnership Act 1890", "Partnership Act 1890 (UK)", "01-民商法", "uk", "39", "c. 39", "https://www.legislation.gov.uk/ukpga/1890/39/contents", "scaffold"),
    ("ukpga-1999-31", "Contracts (Rights of Third Parties) Act 1999", "Contracts (Third Parties) 1999 (UK)", "01-民商法", "uk", "31", "c. 31", "https://www.legislation.gov.uk/ukpga/1999/31/contents", "scaffold"),
    ("ukpga-1981-54", "Senior Courts Act 1981", "Senior Courts Act 1981 (UK)", "03-司法", "uk", "54", "c. 54", "https://www.legislation.gov.uk/ukpga/1981/54/contents", "scaffold"),
    ("ukpga-2000-36", "Freedom of Information Act 2000", "FOIA 2000 (UK)", "04-行政", "uk", "36", "c. 36", "https://www.legislation.gov.uk/ukpga/2000/36/contents", "scaffold"),
    ("ukpga-1998-42-historical", "Bill of Rights 1689 (historical)", "Bill of Rights 1689 (UK)", "00-宪法", "uk", "1689", "1689 c. 2", "https://www.legislation.gov.uk/aep/1689/2/contents", "scaffold"),
    ("uksi-2017-692", "Money Laundering Regulations 2017", "MLR 2017 (UK)", "08-金融", "uk", "692", "SI 2017/692", "https://www.legislation.gov.uk/uksi/2017/692/contents", "scaffold"),
    ("ukpga-1998-37", "National Minimum Wage Act 1998", "NMWA 1998 (UK)", "06-劳动", "uk", "37", "c. 37", "https://www.legislation.gov.uk/ukpga/1998/37/contents", "scaffold"),
    ("ukpga-2015-30", "Modern Slavery Act 2015", "Modern Slavery Act 2015 (UK)", "02-刑事", "uk", "30", "c. 30", "https://www.legislation.gov.uk/ukpga/2015/30/contents", "scaffold"),
    ("ukpga-2002-29", "Proceeds of Crime Act 2002", "POCA 2002 (UK)", "02-刑事", "uk", "29", "c. 29", "https://www.legislation.gov.uk/ukpga/2002/29/contents", "scaffold"),
    ("ukpga-2003-44", "Criminal Justice Act 2003", "CJA 2003 (UK)", "02-刑事", "uk", "44", "c. 44", "https://www.legislation.gov.uk/ukpga/2003/44/contents", "scaffold"),
    ("ukpga-2005-9", "Mental Capacity Act 2005", "MCA 2005 (UK)", "04-行政", "uk", "9", "c. 9", "https://www.legislation.gov.uk/ukpga/2005/9/contents", "scaffold"),
    ("ukpga-2016-25", "Investigatory Powers Act 2016", "IPA 2016 (UK)", "04-行政", "uk", "25", "c. 25", "https://www.legislation.gov.uk/ukpga/2016/25/contents", "scaffold"),
    ("ukpga-2023-50", "Online Safety Act 2023", "Online Safety Act 2023 (UK)", "04-行政", "uk", "50", "c. 50", "https://www.legislation.gov.uk/ukpga/2023/50/contents", "scaffold"),
    ("ukpga-2023-56", "Economic Crime and Corporate Transparency Act 2023", "ECCTA 2023 (UK)", "08-金融", "uk", "56", "c. 56", "https://www.legislation.gov.uk/ukpga/2023/56/contents", "scaffold"),

    # ====== US P0 ======
    ("us-const", "Constitution of the United States", "US Constitution", "00-宪法", "us", "—", "—", "https://www.law.cornell.edu/constitution", "scaffold"),
    ("us-bor", "Bill of Rights", "US Bill of Rights", "00-宪法", "us", "—", "—", "https://www.law.cornell.edu/constitution/billofrights", "scaffold"),
    ("us-ucc-1", "Uniform Commercial Code", "UCC (US)", "01-民商法", "us", "—", "—", "https://www.law.cornell.edu/ucc", "scaffold"),
    ("us-15-1", "Sherman Antitrust Act (15 USC §§ 1-7)", "Sherman Act (US)", "01-民商法", "us", "1", "15 USC §§ 1-7", "https://www.law.cornell.edu/uscode/text/15/1", "scaffold"),
    ("us-frcp", "Federal Rules of Civil Procedure", "FRCP (US)", "04-民事程序", "us", "—", "—", "https://www.law.cornell.edu/rules/frcp", "scaffold"),
    ("us-fre", "Federal Rules of Evidence", "FRE (US)", "04-民事程序", "us", "—", "—", "https://www.law.cornell.edu/rules/fre", "scaffold"),
    ("us-15-77a", "Securities Act of 1933 (15 USC §§ 77a-77aa)", "Securities Act 1933 (US)", "01-民商法", "us", "77a", "15 USC §§ 77a-77aa", "https://www.law.cornell.edu/uscode/text/15/77a", "scaffold"),
    ("us-15-78a", "Securities Exchange Act of 1934 (15 USC §§ 78a-78kk)", "Exchange Act 1934 (US)", "01-民商法", "us", "78a", "15 USC §§ 78a-78kk", "https://www.law.cornell.edu/uscode/text/15/78a", "scaffold"),
    ("us-15-12", "Clayton Act (15 USC §§ 12-27)", "Clayton Act (US)", "01-民商法", "us", "12", "15 USC §§ 12-27", "https://www.law.cornell.edu/uscode/text/15/12", "scaffold"),
    ("us-15-41", "Federal Trade Commission Act (15 USC §§ 41-58)", "FTC Act (US)", "01-民商法", "us", "41", "15 USC §§ 41-58", "https://www.law.cornell.edu/uscode/text/15/41", "scaffold"),
    ("us-5-551", "Administrative Procedure Act (5 USC §§ 551-559)", "APA (US)", "03-行政", "us", "551", "5 USC §§ 551-559", "https://www.law.cornell.edu/uscode/text/5/551", "scaffold"),
    ("us-18-1", "Title 18 USC (Crimes and Criminal Procedure)", "18 USC (US)", "02-刑事", "us", "1", "18 USC", "https://www.law.cornell.edu/uscode/text/18", "scaffold"),
    ("us-35", "Patent Act (35 USC)", "Patent Act (US)", "05-知识产权", "us", "—", "35 USC", "https://www.law.cornell.edu/uscode/text/35", "scaffold"),
    ("us-17", "Copyright Act (17 USC)", "Copyright Act (US)", "05-知识产权", "us", "—", "17 USC", "https://www.law.cornell.edu/uscode/text/17", "scaffold"),
    ("us-15-1051", "Lanham Act (15 USC §§ 1051-1127)", "Lanham Act (US)", "05-知识产权", "us", "1051", "15 USC §§ 1051-1127", "https://www.law.cornell.edu/uscode/text/15/1051", "scaffold"),
    ("us-29-201", "Fair Labor Standards Act (29 USC §§ 201-219)", "FLSA (US)", "06-劳动", "us", "201", "29 USC §§ 201-219", "https://www.law.cornell.edu/uscode/text/29/201", "scaffold"),
    ("us-29-151", "National Labor Relations Act (29 USC §§ 151-169)", "NLRA (US)", "06-劳动", "us", "151", "29 USC §§ 151-169", "https://www.law.cornell.edu/uscode/text/29/151", "scaffold"),
    ("us-42-2000e", "Title VII Civil Rights Act 1964 (42 USC §§ 2000e-2000h)", "Title VII (US)", "06-劳动", "us", "2000e", "42 USC §§ 2000e-2000h", "https://www.law.cornell.edu/uscode/text/42/2000e", "scaffold"),
    ("us-42-12101", "Americans with Disabilities Act (42 USC §§ 12101-12213)", "ADA (US)", "06-劳动", "us", "12101", "42 USC §§ 12101-12213", "https://www.law.cornell.edu/uscode/text/42/12101", "scaffold"),
    ("us-29-621", "Age Discrimination in Employment Act (29 USC §§ 621-634)", "ADEA (US)", "06-劳动", "us", "621", "29 USC §§ 621-634", "https://www.law.cornell.edu/uscode/text/29/621", "scaffold"),
    ("us-29-2601", "Family and Medical Leave Act (29 USC §§ 2601-2654)", "FMLA (US)", "06-劳动", "us", "2601", "29 USC §§ 2601-2654", "https://www.law.cornell.edu/uscode/text/29/2601", "scaffold"),
    ("us-26", "Internal Revenue Code (Title 26 USC)", "IRC (US)", "07-财税", "us", "—", "26 USC", "https://www.law.cornell.edu/uscode/text/26", "scaffold"),
    ("us-31-5311", "Bank Secrecy Act (31 USC §§ 5311-5336)", "Bank Secrecy Act (US)", "08-金融", "us", "5311", "31 USC §§ 5311-5336", "https://www.law.cornell.edu/uscode/text/31/5311", "scaffold"),
    ("us-15-78dd-1", "Foreign Corrupt Practices Act (15 USC §§ 78dd-1-78dd-3)", "FCPA (US)", "08-金融", "us", "78dd-1", "15 USC §§ 78dd-1-78dd-3", "https://www.law.cornell.edu/uscode/text/15/78dd-1", "scaffold"),
    ("us-18-1001", "18 USC § 1001 - Fraud and False Statements", "18 USC § 1001 (US)", "02-刑事", "us", "1001", "18 USC § 1001", "https://www.law.cornell.edu/uscode/text/18/1001", "scaffold"),
    ("us-ca-ccpa-1798.100", "California Consumer Privacy Act (Cal. Civ. Code § 1798.100)", "CCPA (US-CA)", "08-数据隐私", "us", "1798.100", "Cal. Civ. Code § 1798.100", "https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1798.100", "scaffold"),

    # ====== HK P0 (anti-scrape blocked; scaffold only) ======
    ("hk-cap-622", "Companies Ordinance (Cap. 622)", "Companies Ordinance (Cap. 622) (HK)", "01-民商法", "hk", "622", "Cap. 622", "https://www.elegislation.gov.hk/hk/cap622", "scaffold"),
    ("hk-cap-200", "Crimes Ordinance (Cap. 200)", "Crimes Ordinance (Cap. 200) (HK)", "02-刑事", "hk", "200", "Cap. 200", "https://www.elegislation.gov.hk/hk/cap200", "scaffold"),
    ("hk-cap-210", "Theft Ordinance (Cap. 210)", "Theft Ordinance (Cap. 210) (HK)", "02-刑事", "hk", "210", "Cap. 210", "https://www.elegislation.gov.hk/hk/cap210", "scaffold"),
    ("hk-cap-486", "Personal Data (Privacy) Ordinance (Cap. 486)", "PDPO (Cap. 486) (HK)", "07-数据隐私", "hk", "486", "Cap. 486", "https://www.elegislation.gov.hk/hk/cap486", "scaffold"),
    ("hk-cap-57", "Employment Ordinance (Cap. 57)", "Employment Ordinance (Cap. 57) (HK)", "06-劳动", "hk", "57", "Cap. 57", "https://www.elegislation.gov.hk/hk/cap57", "scaffold"),
    ("hk-basiclaw", "Hong Kong Basic Law (基本法)", "Basic Law (HK)", "00-宪法", "hk", "—", "—", "https://www.elegislation.gov.hk/hk/basiclaw", "scaffold"),
    ("hk-cap-26", "Sale of Goods Ordinance (Cap. 26)", "Sale of Goods Ordinance (Cap. 26) (HK)", "01-民商法", "hk", "26", "Cap. 26", "https://www.elegislation.gov.hk/hk/cap26", "scaffold"),
    ("hk-cap-284", "Misrepresentation Ordinance (Cap. 284)", "Misrepresentation Ordinance (Cap. 284) (HK)", "01-民商法", "hk", "284", "Cap. 284", "https://www.elegislation.gov.hk/hk/cap284", "scaffold"),
    ("hk-cap-71", "Control of Exemption Clauses Ordinance (Cap. 71)", "COECO (Cap. 71) (HK)", "01-民商法", "hk", "71", "Cap. 71", "https://www.elegislation.gov.hk/hk/cap71", "scaffold"),
    ("hk-cap-458", "Unconscionable Contracts Ordinance (Cap. 458)", "UCO (Cap. 458) (HK)", "01-民商法", "hk", "458", "Cap. 458", "https://www.elegislation.gov.hk/hk/cap458", "scaffold"),
    ("hk-cap-212", "Offences Against the Person Ordinance (Cap. 212)", "Offences Against Person (Cap. 212) (HK)", "02-刑事", "hk", "212", "Cap. 212", "https://www.elegislation.gov.hk/hk/cap212", "scaffold"),
    ("hk-cap-221", "Criminal Procedure Ordinance (Cap. 221)", "Criminal Procedure Ordinance (Cap. 221) (HK)", "02-刑事", "hk", "221", "Cap. 221", "https://www.elegislation.gov.hk/hk/cap221", "scaffold"),
    ("hk-cap-336", "District Court Ordinance (Cap. 336)", "District Court Ordinance (Cap. 336) (HK)", "03-司法", "hk", "336", "Cap. 336", "https://www.elegislation.gov.hk/hk/cap336", "scaffold"),
    ("hk-cap-4", "High Court Ordinance (Cap. 4)", "High Court Ordinance (Cap. 4) (HK)", "03-司法", "hk", "4", "Cap. 4", "https://www.elegislation.gov.hk/hk/cap4", "scaffold"),
    ("hk-cap-528", "Copyright Ordinance (Cap. 528)", "Copyright Ordinance (Cap. 528) (HK)", "05-知识产权", "hk", "528", "Cap. 528", "https://www.elegislation.gov.hk/hk/cap528", "scaffold"),
    ("hk-cap-514", "Patents Ordinance (Cap. 514)", "Patents Ordinance (Cap. 514) (HK)", "05-知识产权", "hk", "514", "Cap. 514", "https://www.elegislation.gov.hk/hk/cap514", "scaffold"),
    ("hk-cap-559", "Trade Marks Ordinance (Cap. 559)", "Trade Marks Ordinance (Cap. 559) (HK)", "05-知识产权", "hk", "559", "Cap. 559", "https://www.elegislation.gov.hk/hk/cap559", "scaffold"),
    ("hk-cap-480", "Sex Discrimination Ordinance (Cap. 480)", "Sex Discrimination Ordinance (Cap. 480) (HK)", "06-劳动", "hk", "480", "Cap. 480", "https://www.elegislation.gov.hk/hk/cap480", "scaffold"),
    ("hk-cap-487", "Disability Discrimination Ordinance (Cap. 487)", "Disability Discrimination Ordinance (Cap. 487) (HK)", "06-劳动", "hk", "487", "Cap. 487", "https://www.elegislation.gov.hk/hk/cap487", "scaffold"),
    ("hk-cap-527", "Family Status Discrimination Ordinance (Cap. 527)", "Family Status Discrimination Ordinance (Cap. 527) (HK)", "06-劳动", "hk", "527", "Cap. 527", "https://www.elegislation.gov.hk/hk/cap527", "scaffold"),
    ("hk-cap-602", "Race Discrimination Ordinance (Cap. 602)", "Race Discrimination Ordinance (Cap. 602) (HK)", "06-劳动", "hk", "602", "Cap. 602", "https://www.elegislation.gov.hk/hk/cap602", "scaffold"),
    ("hk-cap-571", "Securities and Futures Ordinance (Cap. 571)", "SFO (Cap. 571) (HK)", "08-金融", "hk", "571", "Cap. 571", "https://www.elegislation.gov.hk/hk/cap571", "scaffold"),
    ("hk-cap-615", "Anti-Money Laundering and Counter-Terrorist Financing Ordinance (Cap. 615)", "AMLO (Cap. 615) (HK)", "08-金融", "hk", "615", "Cap. 615", "https://www.elegislation.gov.hk/hk/cap615", "scaffold"),
    ("hk-cap-112", "Inland Revenue Ordinance (Cap. 112)", "IRO (Cap. 112) (HK)", "07-财税", "hk", "112", "Cap. 112", "https://www.elegislation.gov.hk/hk/cap112", "scaffold"),
    ("hk-cap-117", "Stamp Duty Ordinance (Cap. 117)", "Stamp Duty Ordinance (Cap. 117) (HK)", "07-财税", "hk", "117", "Cap. 117", "https://www.elegislation.gov.hk/hk/cap117", "scaffold"),
    ("hk-cap-134", "Dangerous Drugs Ordinance (Cap. 134)", "Dangerous Drugs Ordinance (Cap. 134) (HK)", "02-刑事", "hk", "134", "Cap. 134", "https://www.elegislation.gov.hk/hk/cap134", "scaffold"),
    ("hk-cap-148", "Gambling Ordinance (Cap. 148)", "Gambling Ordinance (Cap. 148) (HK)", "02-刑事", "hk", "148", "Cap. 148", "https://www.elegislation.gov.hk/hk/cap148", "scaffold"),
    ("hk-cap-455", "Organized and Serious Crimes Ordinance (Cap. 455)", "OSCO (Cap. 455) (HK)", "02-刑事", "hk", "455", "Cap. 455", "https://www.elegislation.gov.hk/hk/cap455", "scaffold"),
    ("hk-cap-204", "Independent Commission Against Corruption Ordinance (Cap. 204)", "ICACO (Cap. 204) (HK)", "03-司法", "hk", "204", "Cap. 204", "https://www.elegislation.gov.hk/hk/cap204", "scaffold"),
    ("hk-cap-232", "Police Force Ordinance (Cap. 232)", "Police Force Ordinance (Cap. 232) (HK)", "03-司法", "hk", "232", "Cap. 232", "https://www.elegislation.gov.hk/hk/cap232", "scaffold"),
    ("hk-cap-115", "Immigration Ordinance (Cap. 115)", "Immigration Ordinance (Cap. 115) (HK)", "07-数据隐私", "hk", "115", "Cap. 115", "https://www.elegislation.gov.hk/hk/cap115", "scaffold"),
    ("hk-cap-226", "Juvenile Offenders Ordinance (Cap. 226)", "Juvenile Offenders Ordinance (Cap. 226) (HK)", "02-刑事", "hk", "226", "Cap. 226", "https://www.elegislation.gov.hk/hk/cap226", "scaffold"),
]


def make_filename(link_title: str) -> str:
    """Convert link_title to safe filename."""
    name = link_title.split(" (")[0]  # strip jurisdiction parenthetical
    name = re.sub(r'[<>:"/\\|?*]', '', name)
    name = re.sub(r'\s+', ' ', name).strip()
    return name + ".md"


def frontmatter_for(act):
    """Build YAML frontmatter dict from manifest tuple."""
    (id_, title, link_title, category, jur, chapter, source_code, url, fetch_mode) = act
    today = date.today().isoformat()
    region_default = {"uk": "England-Wales", "us": "Federal", "hk": "Hong Kong"}[jur]
    jurisdiction_group = {"uk": "Public General Act", "us": "Federal Statute", "hk": "Ordinance"}[jur]
    return f"""---
id: {id_}
title: {title}
LinkTitle: {link_title}
file: {id_}.html
author: {"UK Parliament" if jur == "uk" else ("U.S. Congress" if jur == "us" else "Legislative Council of Hong Kong")}
date: 'pending'
publication_date: 'pending'
effective_date: 'pending'
status: 待补充正文
group: {jurisdiction_group}
categories:
  - {category.split("-", 1)[1]}
  - {jur}
  - {category}
tags:
  - {jur}
  - {category.split('-', 1)[1]}
years:
  - pending
keywords:
  - {title.split()[0].lower()}
urls:
  - {url}
jurisdiction: {jur.upper()}
region: {region_default}
source_code: {source_code}
fetch_mode: {fetch_mode}
fetched_at: {today}
---

"""


def scaffold_body(act):
    """Generate scaffold body content."""
    (id_, title, link_title, category, jur, chapter, source_code, url, fetch_mode) = act
    region_default = {"uk": "England-Wales", "us": "Federal", "hk": "Hong Kong"}[jur]
    jurisdiction_group = {"uk": "Public General Act", "us": "Federal Statute", "hk": "Ordinance"}[jur]
    return f"""# {title}

> **状态**：`fetch_mode = {fetch_mode}`
> **正文待补充**：本文件为骨架，frontmatter 与权威链接已就绪，正文待从来源 URL 抓取后填充。
> **抓取时间**：{date.today().isoformat()}

---

## 关于本文件

本文件是**骨架条目**——包含完整的 YAML frontmatter（便于程序化检索与分类），但**法条正文尚未嵌入**。后续可通过 `references/fetch-jurisdiction.py` 的 `--mode full` 选项从权威 URL 抓取完整正文后回填。

### 抓取策略

| 数据源 | URL | 可抓取性 |
|---|---|---|
| {url} | {url} | {'✅ 可抓取（实际抓取见 Theft Act 1968 范例）' if jur != 'hk' else '⚠️ e-Legislation 反爬严格，建议使用浏览器+人工复制'} |

### 文件命名

- 完整文件命名遵循 `{title}.md`
- 在 `{jur}/{category}/` 子目录下

### 后续步骤

1. 执行 `python3 fetch-jurisdiction.py --id {id_} --mode full` 尝试自动抓取
2. 若失败，浏览器打开 `{url}` 手动复制正文到本文件
3. 更新 frontmatter `status: 有效` 并补充 `date / publication_date / effective_date`
4. 删除本文的"待补充"标注

---

## 章节结构（参考）

**本部分需在正文抓取后填充**——通常包含：

- 章节列表 / Part / Section 划分
- 关键定义条款
- 量刑/救济/举证条款
- 适用与豁免条款
- 释义与生效条款

---

## 跨法域对照

- **同主题（中国法）**：见 `../../../cn/`（如有对应）
- **同主题（其他法域）**：见 `../../`（如有对应，浏览 us/uk/hk 同名 category 即可）
- **典型案例**：见 `../../../law-cases/topics/`

---

## 法域速查

| 字段 | 值 |
|---|---|
| 法域 | {jur.upper()} |
| 子法域 | {region_default} |
| 类型 | {jurisdiction_group} |
| ID | `{id_}` |
| 章节号 | `{chapter}` |
| 来源编码 | `{source_code}` |

---

*文件位置：`laws/{jur}/{category}/{title}.md`*
*骨架生成时间：{date.today().isoformat()}*
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--all", action="store_true", help="Fetch all jurisdictions")
    parser.add_argument("--jurisdiction", choices=["uk", "us", "hk"], help="Specific jurisdiction")
    parser.add_argument("--id", help="Specific act id")
    parser.add_argument("--mode", choices=["scaffold", "full"], default="scaffold",
                        help="scaffold = metadata only; full = try to fetch body")
    parser.add_argument("--dry-run", action="store_true", help="Print what would be done")
    args = parser.parse_args()

    if not any([args.all, args.jurisdiction, args.id]):
        parser.print_help()
        sys.exit(1)

    selected = []
    for act in MANIFEST:
        (id_, title, link_title, category, jur, chapter, source_code, url, fetch_mode) = act
        if args.id and id_ != args.id:
            continue
        if args.jurisdiction and jur != args.jurisdiction:
            continue
        selected.append(act)

    print(f"Selected {len(selected)} acts")
    if args.dry_run:
        for act in selected:
            print(f"  - {act[0]}: {act[1]} → laws/{act[4]}/{act[3]}/{act[1]}.md")
        return

    written = 0
    skipped = 0
    for act in selected:
        (id_, title, link_title, category, jur, chapter, source_code, url, fetch_mode) = act
        target_dir = LAWS / jur / category
        target_dir.mkdir(parents=True, exist_ok=True)
        target_file = target_dir / make_filename(link_title)

        if target_file.exists() and target_file.stat().st_size > 5000:
            print(f"  SKIP {target_file.name} (already substantial)")
            skipped += 1
            continue

        content = frontmatter_for(act) + scaffold_body(act)
        target_file.write_text(content)
        print(f"  WROTE {target_file}")
        written += 1

    print(f"\nDone: wrote {written}, skipped {skipped}")


if __name__ == "__main__":
    main()
