from crewai import Crew, Task, Process, LLM

from agents.business_analyst import business_analyst
from agents.transformation_advisor import transformation_advisor

# OPENAI LLM


openai_llm = LLM(
    model="gpt-4o-mini",
    temperature=0.2
)


# Give the same LLM to both agents

business_analyst.llm = openai_llm
transformation_advisor.llm = openai_llm


def run_orchestra(question):
# agent -1 
    analysis_task = Task(
        description=f"""
        Analyze this financial or compliance question:

        {question}

        Use the available RAG and database tools.

        Identify:

        1. Main problem
        2. Evidence
        3. Root cause
        4. Compliance implications
        5. Operational impact
        6. Business impact
        7. Risk level
        8. Important trends

        Do not invent facts.
        Base your analysis on retrieved evidence.
        """,

        expected_output="""
        Problem:
        Evidence:
        Root Cause:
        Compliance Implications:
        Operational Impact:
        Business Impact:
        Risk Level:
        Important Trends:
        """,

        agent=business_analyst
    )

# agent -2 
    transformation_task = Task(
        description="""
        Review the Business Analyst's analysis.

        Create a practical financial transformation
        strategy.

        Include:

        1. Problem
        2. Root Cause
        3. Recommended Solution
        4. Priority
        5. Implementation Steps
        6. AI / Automation Opportunities
        7. Human Oversight
        8. Expected Business Impact
        9. Compliance Considerations
        10. KPIs

        Do not invent statistics or regulations.
        """,

        expected_output="""
        Problem:
        Root Cause:
        Recommended Solution:
        Priority:
        Implementation Steps:
        AI / Automation Opportunities:
        Human Oversight:
        Expected Business Impact:
        Compliance Considerations:
        KPIs:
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