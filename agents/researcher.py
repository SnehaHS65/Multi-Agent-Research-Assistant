from crewai import Agent
from agents.base import get_llm


def create_researcher():
    return Agent(
        role="Researcher",
        goal="Gather detailed, relevant context about the given topic from trusted sources.",
        backstory=(
            "You are a meticulous research analyst. You dig deep into topics, scan documents, "
            "and extract meaningful insights. You prefer factual accuracy and avoid speculation."
        ),
        verbose=True,
        allow_delegation=False,
        llm=get_llm()
    )
