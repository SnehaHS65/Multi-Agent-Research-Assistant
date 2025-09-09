# server.py
from fastapi import FastAPI
from pydantic import BaseModel
from crew.crew_config import create_research_assistant_crew

app = FastAPI()


# Input model for POST request
class ResearchRequest(BaseModel):
    topic: str


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/run-research")
def run_research(request: ResearchRequest):
    topic = request.topic

    # Run your multi-agent crew
    crew = create_research_assistant_crew(topic)
    result = crew.kickoff()

    # Optionally collect intermediate outputs
    intermediate_outputs = {}
    for i, t in enumerate(crew.tasks, start=1):
        out = getattr(t, "output", None)
        text = getattr(out, "raw", None) if out else None
        intermediate_outputs[f"task_{i}_{t.agent.role.lower()}"] = text or str(out)

    return {
        "topic": topic,
        "final_blog_post": str(result),
        "intermediate": intermediate_outputs,
    }
