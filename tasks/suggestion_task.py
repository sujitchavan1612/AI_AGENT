from crewai import Task

def suggestion_task(agent, resume_text, user_prompt):
    return Task(
        description=f"""
        Analyze this resume:

        {resume_text}

        User wants:
        {user_prompt}

        Provide actionable suggestions as bullet points.
        Do not modify the resume yet.
        """,
        expected_output="List of suggestions for resume improvements",
        agent=agent
    )
