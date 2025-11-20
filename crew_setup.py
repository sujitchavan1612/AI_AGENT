from crewai import Crew, LLM
from agents.suggestion_agent import get_suggestion_agent
from agents.enhancement_agent import get_enhancement_agent
from tasks.suggestion_task import suggestion_task
from tasks.enhancement_task import enhancement_task
from dotenv import load_dotenv
import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from io import BytesIO

load_dotenv()

llm = LLM(
    model="gemini/gemini-2.0-flash",
    api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.7
)

def run_suggestion_agent(resume_text, user_prompt):
    agent = get_suggestion_agent(llm)
    task = suggestion_task(agent, resume_text, user_prompt)
    crew = Crew(agents=[agent], tasks=[task], verbose=True)
    result = crew.kickoff()
    suggestions = getattr(result, "raw", str(result))
    return suggestions.strip()

def run_enhancement_agent(resume_text, approved_suggestions):
    agent = get_enhancement_agent(llm)
    task = enhancement_task(agent, resume_text, approved_suggestions)
    crew = Crew(agents=[agent], tasks=[task], verbose=True)
    result = crew.kickoff()
    enhanced_text = getattr(result, "raw", str(result))
    return enhanced_text.strip()

def create_pdf_from_text(text):
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter
    lines = text.split("\n")
    y = height - 50
    for line in lines:
        c.drawString(50, y, line)
        y -= 15
        if y < 50:
            c.showPage()
            y = height - 50
    c.save()
    buffer.seek(0)
    return buffer
