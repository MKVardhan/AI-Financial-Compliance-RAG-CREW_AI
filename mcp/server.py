import sys
from pathlib import Path

# Allow server.py to access project-level files
sys.path.append(str(Path(__file__).parent.parent))

from mcp.server.fastmcp import FastMCP

from database.database import (
    get_case_statistics,
    get_high_risk_cases,
    get_compliance_area_breakdown,
    get_resolution_by_case_type,
    get_critical_cases,
    get_compliance_metrics,
    get_latest_compliance_metrics
)


mcp = FastMCP("Financial Operations Server")

# FINANCIAL CASE TOOLS


@mcp.tool()
def case_statistics():
    """
    Get overall financial case statistics including
    total cases, average resolution time and average risk.
    """

    total, average_resolution, average_risk = get_case_statistics()

    return {
        "total_cases": total,
        "average_resolution_hours": round(
            float(average_resolution), 2
        ),
        "average_risk_score": round(
            float(average_risk), 2
        )
    }


@mcp.tool()
def high_risk_cases():
    """
    Get financial cases with a risk score of 80 or higher.
    """

    cases = get_high_risk_cases()

    results = []

    for case in cases:
        results.append({
            "case_id": case[0],
            "customer_type": case[1],
            "case_type": case[2],
            "compliance_area": case[3],
            "severity": case[4],
            "status": case[5],
            "resolution_hours": float(case[6]),
            "risk_score": float(case[7]),
            "description": case[8]
        })

    return results


@mcp.tool()
def compliance_area_breakdown():
    """
    Get the number of financial cases in each
    compliance area.
    """

    results = get_compliance_area_breakdown()

    return [
        {
            "compliance_area": area,
            "case_count": count
        }
        for area, count in results
    ]


@mcp.tool()
def resolution_by_case_type():
    """
    Get average resolution time for each financial
    case type.
    """

    results = get_resolution_by_case_type()

    return [
        {
            "case_type": case_type,
            "average_resolution_hours": round(
                float(average_time), 2
            )
        }
        for case_type, average_time in results
    ]


@mcp.tool()
def critical_cases():
    """
    Get all critical financial cases.
    """

    cases = get_critical_cases()

    results = []

    for case in cases:
        results.append({
            "case_id": case[0],
            "customer_type": case[1],
            "case_type": case[2],
            "compliance_area": case[3],
            "severity": case[4],
            "status": case[5],
            "resolution_hours": float(case[6]),
            "risk_score": float(case[7]),
            "description": case[8]
        })

    return results



# COMPLIANCE METRIC TOOLS

@mcp.tool()
def compliance_metrics():
    """
    Get historical compliance metrics.
    """

    results = get_compliance_metrics()

    return [
        {
            "compliance_area": area,
            "compliance_rate": float(rate),
            "open_issues": open_issues,
            "audit_findings": audit_findings,
            "reporting_period": period
        }
        for area, rate, open_issues, audit_findings, period
        in results
    ]


@mcp.tool()
def latest_compliance_metrics():
    """
    Get the latest available compliance metrics.
    """

    results = get_latest_compliance_metrics()

    return [
        {
            "compliance_area": area,
            "compliance_rate": float(rate),
            "open_issues": open_issues,
            "audit_findings": audit_findings,
            "reporting_period": period
        }
        for area, rate, open_issues, audit_findings, period
        in results
    ]


# our main mcp server starts from here boss

if __name__ == "__main__":
    mcp.run()