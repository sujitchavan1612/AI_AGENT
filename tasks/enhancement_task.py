from crewai import Task

def enhancement_task(agent, resume_text, approved_suggestions):
    return Task(
        description=f"""
        Enhance this resume:

        {resume_text}

        Apply these approved suggestions:
        {approved_suggestions}

        Requirements:
        - Improve formatting, clarity, style
        - Make it professional and ready to use
        - Return only the enhanced resume text
        """,
        expected_output="Enhanced resume text",
        agent=agent
    )
