# 🛡️ Patch Gap Auditor

![Last Commit](https://img.shields.io/github/last-commit/reory/patch_gap_auditor?cacheSeconds=60)
![Repo Size](https://img.shields.io/github/repo-size/reory/patch_gap_auditor?cacheSeconds=60)
![License](https://img.shields.io/badge/License-MIT-green)
![Security](https://img.shields.io/badge/OSV-Audited-red)

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

The Patch-Gap Auditor is a Software Composition Analysis (SCA) tool. It performs a "Digital Roll Call" of every library in your Python environment and cross-references them against Google's Open Source Vulnerabilities (OSV) database.

---

## 📑 Table of Contents

- [Why This Project Exists](#-why-this-project-exists)
- [Key Features](#-key-features)
- [Installation & Setup](#️-installation--setup)
- [Usage](#-usage)
- [JSON Report](#-json-report)
- [Project Structure](#-project-structure)
- [Tech Stack](#-tech-stack)
- [Challenges & Solutions](#-challenges--solutions)
- [Roadmap Features](#️-roadmap-features)

---

## 🎯 Why This Project Exists

Modern applications often depend on dozens or even hundreds of third-party packages.

Whilst these dependencies accelerate development, they can also introduce known vulnerabilities into a system without developers being aware.

Patch Gap Auditor was created to provide a lightweight Software Composition Analysis (SCA) solution capable of auditing a live Python environment against Google's Open Source Vulnerabilities (OSV) database and producing actionable security reports.

---

## ✨ Key Features

- Automatic package inventory discovery
- Runtime environment inspection
- Google OSV integration
- Batch vulnerability lookups
- JSON audit report generation
- Structured JSON security artefacts
- Security compliance support
- Software supply chain analysis
- Dependency vulnerability detection

---

## 🛠️ Installation & Setup

### Create Virtual Environment

```bash
uv venv .venv
```

### Activate Environment

#### Windows

```bash
.venv\Scripts\activate
```

#### Linux / macOS

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
uv sync
```

---

## 🚀 Usage

Run the auditor:

- Execution
```bash
uv run python patch_gap_auditor.py
```

The auditor will:

- Discover installed packages.
- Collect package version metadata.
- Query the OSV database.
- Match vulnerabilities against installed components.
- Generate a structured audit report.
- Export findings to security_audit.json.

---

## 📄 JSON Report

Every audit generates a security_audit.json file containing a structured snapshot of the scanned environment.

The report records:

- **Audit timestamp**
- **Total packages discovered**
- **Vulnerable package count**
- **Total vulnerability findings**
- **Advisory details for each affected package**
- **Direct links to OSV vulnerability records**

### Example Output

The example below shows a completed audit where 8 packages were scanned, 3 vulnerable packages were identified, and 14 total advisories were discovered. 

The report records package metadata, vulnerability counts, advisory identifiers, and direct OSV references for further investigation.

```JSON
{
    "audit_date": "2026-12-03T11:09:18+00:00",
    "total_packages": 8,
    "vulnerable_packages": 3,
    "vulnerability_findings": 14,
    "findings": [
        {
            "package": "urllib3",
            "version": "2.6.3",
            "vulnerability_count": 10,
            "vulnerabilities": [
                {
                    "id": "GHSA-8988-9cw3-xx77",
                    "summary": "Advisory description",
                    "url": "https://osv.dev/vulnerability/GHSA-8988-9cw3-xx77"
                }
            ]
        }
    ]
}
```

---

## 📁 Project Structure
```
patch_gap_auditor/
├── .venv/ 
├── patch_gap_auditor.py   # Main logic (Harvester, Negotiator, Reporter)
├── security_audit.json    # Generated audit artefact (Snapshot)
└── README.md              # Project documentation
```

---

## 👨🏽‍💻 Tech Stack

### Python 
- Core application and security tooling. 
### Requests 
- Handles communication with Google's OSV API. 
### Loguru 
- Structured logging and diagnostic output. 
### OSV API 
- Provides vulnerability intelligence for open-source packages. 
### JSON 
- Used for report generation and audit artefacts.

---

## 👨🏽‍💻 Challenges & Solutions

### API Performance: 
- Individual package queries were slow.
- Solution: Implemented the querybatch endpoint to audit all packages in a
single network round-trip.

### Environment Awareness:
- Scanning static files (requirements.txt) often
misses sub-dependencies.
- Solution: Used importlib.metadata to query the live runtime
environment.

### Data Integrity: 
- Matching API responses to local packages.
- Solution: Leveraged the zip() function to ensure 1-to-1 mapping between
queries and results.
- Compliance: Generates a security_audit.json artifact for security logs.

---

## 🛣️ Roadmap Features

- [ ] GitHub Actions integration
- [ ] Historical analysis and snapshot comparison
- [ ] CVSS severity filtering
- [ ] pyproject.toml auditing
- [ ] CSV export support
- [ ] CI/CD friendly exit codes
- [ ] SARIF export support

---

* **Built by Roy Peters**😁

Contact details
[![LinkedIn](https://img.shields.io/badge/LinkedIn-%230077B5.svg?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/roy-p-74980b382/)