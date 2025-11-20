from crewai import Agent

def get_suggestion_agent(llm):
    return Agent(
        role="Resume Suggestion Expert",
        goal="Analyze the uploaded resume and provide detailed improvement suggestions",
        backstory="""
        You are a professional resume consultant.
        You will read the resume and give actionable suggestions:
        - Improve clarity and professionalism
        - Highlight achievements better
        - Formatting improvements
        - Creative design suggestions
        Return only suggestions as bullet points.
        """,
        llm=llm,
        verbose=True,
        allow_delegation=False
    )
