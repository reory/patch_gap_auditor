from __future__ import annotations

import json
from datetime import UTC, datetime
from importlib.metadata import distributions

import requests
from loguru import logger

# Google OSV batch endpoint
OSV_BATCH_URL = "https://api.osv.dev/v1/querybatch"

EXCLUDED_PACKAGES = {
    "pip",
    "setuptools",
    "wheel",
}


def get_installed_inventory() -> dict[str, str]:
    """
    Scans the local environment and returns a dictionary of {name: version}.
    This is the inventory phase of the project.
    """

    # Build package inventory, excluding audit tooling
    inventory = {
        dist.metadata['Name']: dist.version 
        for dist in distributions()
        if dist.metadata.get("Name") not in EXCLUDED_PACKAGES
    }

    # Filter out the auditor and common small tools to keep the report clean
    logger.info(
        "📦 Inventory complete. Found {} packages to audit",
        len(inventory),
    )

    return inventory


def build_queries(inventory: dict[str, str]) -> list[dict]:
    """Build batch query payload for OSV."""

    # Build OSV query payload from installed packages
    return [
        {
            "version": version,
            "package": {
                "name": name,
                "ecosystem": "PyPI",
            }
        }
        for name, version in inventory.items()
    ]


def run_audit(inventory: dict[str, str]) -> None:
    """Negotiate with the API and then Report the findings."""
    
    logger.info("📡 Querying Google OSV database....")

    findings: list[dict] = []

    vulnerable_packages = 0
    vulnerability_findings = 0

    try:
        with requests.Session() as session:
            # Submit batch query to OSV (15 second timeout)
            response = session.post(
                OSV_BATCH_URL,
                json={"queries": build_queries(inventory)},
                timeout=15,
            )

        response.raise_for_status()

        results = response.json().get("results", [])

        # Iterate through API results and local names simultaneously
        for (name, version), result in zip(
            inventory.items(), 
            results,
            strict=False,
        ):
            vulns = result.get("vulns", [])

            if not vulns:
                logger.success(
                    "✅ {} v{} is secure",
                    name,
                    version,
                )
                continue
            
            vulnerable_packages += 1
            vulnerability_findings += len(vulns)

            logger.error(
                "🛑 {} v{} is Vulnerable ({} findings)",
                name,
                version,
                len(vulns),
            )

            package_findings = []

            for vuln in vulns:
                vuln_id = vuln.get("id", "UNKNOWN")

                summary = (
                    vuln.get("summary")
                    or vuln.get("details")
                    or "No advisory description available."
                )

                advisory_url = (f"https://osv.dev/vulnerability/{vuln_id}")
                
                logger.warning(
                        "⚠️ {}: {}",
                        vuln_id,
                        summary,
                )
                
                logger.info("     Advisory: {}",
                    advisory_url,
                )

                package_findings.append(
                    {
                        "id": vuln_id,
                        "summary": summary,
                        "url": advisory_url,
                    }
                )

            # Record vulnerability data for JSON export
            findings.append(
                {
                    "package": name,
                    "version": version,
                    "vulnerability_count": len(vulns),
                    "vulnerabilities": package_findings,
                }
            )

        # Report data and save to a JSON file
        report_data = {
            "audit_date": datetime.now(UTC).isoformat(),
            "total_packages": len(inventory),
            "vulnerable_packages": vulnerable_packages,
            "vulnerability_findings": vulnerability_findings,
            "findings": findings,
        }

        # Write the data to a local file (JSON)
        with open("security_audit.json", "w", encoding="utf-8") as file:
            json.dump(report_data, file, indent=4)

        if vulnerability_findings == 0:
            logger.success(
                "🛡️ Audit complete. No vulnerabilites detected."
            )

        else:
            logger.critical(
                "⚠️ Audit complete. {} vulnerable packages, {} advisories found.",
                vulnerable_packages,
                vulnerability_findings,
            )

        logger.info(" 🗒️ Security report exported to security_audit.json")

    except requests.exceptions.Timeout:
        logger.critical(
            "🛑 Request timed out while contacting OSV."
        )

    except requests.exceptions.RequestException as error:
        logger.critical(
            " 🛑 Connection failed: Please investigate {}",
            error,
        )

    except json.JSONDecodeError:
        logger.critical(
            "🛑 Invalid JSON response received from OSV."
        )

if __name__ == "__main__":

    # Gather data
    inventory = get_installed_inventory()
    
    # Execute audit
    run_audit(inventory)
