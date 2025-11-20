from crewai import Agent

def get_enhancement_agent(llm):
    return Agent(
        role="Resume Enhancement Specialist",
        goal="Enhance the resume text according to user prompt and approved suggestions",
        backstory="""
        You are an expert resume editor.
        Requirements:
        - Apply user-approved suggestions
        - Improve clarity, formatting, and style
        - Output ready-to-use resume text
        - Return enhanced resume only
        """,
        llm=llm,
        verbose=True,
        allow_delegation=False
    )
