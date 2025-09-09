from crewai import Agent
from agents.base import get_llm


def create_synthesizer():
    return Agent(
        role="Synthesizer",
        goal="Organize the analyst’s insights into a coherent structure or outline for writing.",
        backstory=(
            "You specialize in organizing fragmented information into logical, readable structures. "
            "Whether it’s a blog post, report, or presentation, your job is to build the skeleton — the flow — of the final content."
        ),
        verbose=True,
        allow_delegation=False,
        llm=get_llm()
    )
