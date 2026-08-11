from crewai import Crew, Task, Process, LLM

from config.settings import OPENAI_API_KEY, OPENAI_MODEL

from agents.business_analyst import business_analyst
from agents.transformation_advisor import transformation_advisor


azure_llm = LLM(
    model=OPENAI_MODEL,
    api_key=OPENAI_API_KEY,
    temperature=0.2
)

business_analyst.llm = azure_llm
transformation_advisor.llm = azure_llm


def run_orchestra(question):

    analysis_task = Task(
        description=f"""
Analyze the following financial business question:

{question}

Use the available financial database tools to investigate
the relevant business and compliance data.

Analyze:

- Financial cases
- Risk scores
- Critical cases
- Case severity
- Compliance areas
- Resolution time
- Compliance metrics
- Open issues
- Audit findings

Use the tools whenever database information is required.

Do not invent data.
""",

        expected_output="""
Provide a structured financial business analysis containing:

1. Key Findings
2. High Risk Cases
3. Critical Cases
4. Compliance Issues
5. Resolution Performance
6. Business Impact
7. Supporting Evidence
""",

        agent=business_analyst
    )

    transformation_task = Task(
        description="""
Review the financial business analyst's findings.

Convert the findings into practical business recommendations.

Identify:

- Highest priority issues
- Critical financial cases
- Compliance risks
- Operational bottlenecks
- Areas requiring immediate action
- Process improvement opportunities

Provide clear and actionable recommendations.

Do not invent information.
Use the findings from the previous analysis.
""",

        expected_output="""
Provide a structured transformation recommendation containing:

1. Priority Issues
2. Recommended Actions
3. Compliance Improvements
4. Operational Improvements
5. Risk Reduction Strategy
6. Expected Business Impact
7. Final Recommendation
""",

        agent=transformation_advisor,
        context=[analysis_task]
    )

    crew = Crew(
        agents=[
            business_analyst,
            transformation_advisor
        ],
        tasks=[
            analysis_task,
            transformation_task
        ],
        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff()

    return result