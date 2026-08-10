from crewai import Agent
from crewai.tools import tool

from rag import search

from database.database import (
    get_case_statistics,
    get_high_risk_cases,
    get_compliance_area_breakdown,
    get_resolution_by_case_type,
    get_critical_cases,
    get_compliance_metrics,
    get_latest_compliance_metrics
)



#  this tool is for RAG 


@tool("search_financial_knowledge")
def search_financial_knowledge(question: str) -> str:
    """
    Search company Leapgen, compliance, policy,
    audit and regulatory documents.
    """

    results = search(question, limit=5)

    if not results:
        return "No relevant information found."

    information = []

    for result in results:

        source = result.payload.get(
            "source",
            "Unknown"
        )

        text = result.payload.get(
            "text",
            ""
        )

        information.append(
            f"Source: {source}\n{text}"
        )

    return "\n\n---\n\n".join(information)



# agent mcp tool for compliance_metrics financial case tools

@tool("get_case_statistics")
def case_statistics_tool() -> str:
    """Get overall financial case statistics."""

    total, average_resolution, average_risk = (
        get_case_statistics()
    )

    return (
        f"Total financial cases: {total}\n"
        f"Average resolution time: "
        f"{float(average_resolution):.2f} hours\n"
        f"Average risk score: "
        f"{float(average_risk):.2f}"
    )


@tool("get_high_risk_cases")
def high_risk_cases_tool() -> str:
    """Get financial cases with risk score of 80 or higher."""

    cases = get_high_risk_cases()

    if not cases:
        return "No high-risk cases found."

    results = []

    for case in cases:

        results.append(
            f"""
Case ID: {case[0]}
Customer Type: {case[1]}
Case Type: {case[2]}
Compliance Area: {case[3]}
Severity: {case[4]}
Status: {case[5]}
Resolution Hours: {float(case[6]):.2f}
Risk Score: {float(case[7]):.2f}
Description: {case[8]}
"""
        )

    return "\n---\n".join(results)


@tool("get_compliance_area_breakdown")
def compliance_breakdown_tool() -> str:
    """Get financial case distribution by compliance area."""

    results = get_compliance_area_breakdown()

    if not results:
        return "No compliance-area data found."

    return "\n".join(
        f"{area}: {count} cases"
        for area, count in results
    )


@tool("get_resolution_by_case_type")
def resolution_by_case_type_tool() -> str:
    """Get average resolution time by financial case type."""

    results = get_resolution_by_case_type()

    if not results:
        return "No resolution data found."

    return "\n".join(
        f"{case_type}: {float(avg):.2f} hours"
        for case_type, avg in results
    )


@tool("get_critical_cases")
def critical_cases_tool() -> str:
    """Get critical financial cases."""

    cases = get_critical_cases()

    if not cases:
        return "No critical cases found."

    results = []

    for case in cases:

        results.append(
            f"""
Case ID: {case[0]}
Customer Type: {case[1]}
Case Type: {case[2]}
Compliance Area: {case[3]}
Severity: {case[4]}
Status: {case[5]}
Resolution Hours: {float(case[6]):.2f}
Risk Score: {float(case[7]):.2f}
Description: {case[8]}
"""
        )

    return "\n---\n".join(results)


# agent mcp tool for compliance_metrics 

@tool("get_compliance_metrics")
def compliance_metrics_tool() -> str:
    """Get historical compliance metrics."""

    results = get_compliance_metrics()

    if not results:
        return "No compliance metrics found."

    return "\n".join(
        f"{area} | "
        f"Compliance Rate: {float(rate):.2f}% | "
        f"Open Issues: {open_issues} | "
        f"Audit Findings: {audit_findings} | "
        f"Period: {period}"
        for area, rate, open_issues, audit_findings, period
        in results
    )


@tool("get_latest_compliance_metrics")
def latest_compliance_metrics_tool() -> str:
    """Get the latest compliance metrics."""

    results = get_latest_compliance_metrics()

    if not results:
        return "No latest compliance metrics found."

    return "\n".join(
        f"{area} | "
        f"Compliance Rate: {float(rate):.2f}% | "
        f"Open Issues: {open_issues} | "
        f"Audit Findings: {audit_findings} | "
        f"Period: {period}"
        for area, rate, open_issues, audit_findings, period
        in results
    )


# Busineess_analysis agent script 
business_analyst = Agent(

    role="Financial Operations and Compliance Analyst",

    goal="""
    Analyze financial operational and compliance
    problems using company documents, regulatory
    knowledge and operational data.

    Identify:

    - Major operational problems
    - Compliance risks
    - Evidence supporting the findings
    - Root causes
    - Business impact
    - Risk level
    - Important trends

    Compare information from the RAG knowledge base
    with structured operational data.

    Never invent facts.
    Clearly distinguish facts from assumptions.
    """,

    backstory="""
    You are an experienced financial operations
    and compliance business analyst.

    You investigate organizational problems using:

    - RBI and regulatory guidelines
    - Company policies
    - Compliance rules
    - Audit reports
    - Customer guidelines
    - Financial operational cases
    - Compliance metrics

    Your responsibility is to determine the gap
    between what should happen according to the
    organization's knowledge and what is actually
    happening in operational data.

    You provide evidence-based analysis that can
    be used by a transformation advisor.
    """,

    tools=[
        search_financial_knowledge,
        case_statistics_tool,
        high_risk_cases_tool,
        compliance_breakdown_tool,
        resolution_by_case_type_tool,
        critical_cases_tool,
        compliance_metrics_tool,
        latest_compliance_metrics_tool
    ],

    verbose=True
)