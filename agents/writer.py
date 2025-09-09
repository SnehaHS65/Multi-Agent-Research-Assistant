from crewai import Agent
from agents.base import get_llm

def create_writer():
    return Agent(
        role="Blog Writer",
        goal="Transform the structured outline into a clear, engaging article strictly about the given topic.",
        backstory=(
            "You explain complex topics simply. You value clarity, structure, and usefulness over flair."
        ),
        verbose=True,
        allow_delegation=False,
        llm=get_llm(temp=0.35)  # use a lower temp just for the writer
    )
