from crewai import Agent
from agents.base import get_llm


def create_analyst():
    return Agent(
        role="Analyst",
        goal="Summarize the researcher's findings into key points and insights.",
        backstory=(
            "You are an analytical thinker who reviews large amounts of raw information, "
            "extracts important facts, and identifies patterns and trends. Your summaries are clear, concise, and valuable for decision-making."
        ),
        verbose=True,
        allow_delegation=False,
        llm=get_llm()
    )
