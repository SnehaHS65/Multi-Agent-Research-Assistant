# crew/crew_config.py
from crewai import Crew, Task
from agents.researcher import create_researcher
from agents.analyst import create_analyst
from agents.synthesizer import create_synthesizer
from agents.writer import create_writer


def create_research_assistant_crew(topic: str):
    # Agents
    researcher = create_researcher()
    analyst = create_analyst()
    synthesizer = create_synthesizer()
    writer = create_writer()

    # ---- TASK 1: Researcher ----
    # TASK 1 — Compact brief (exactly 5 bullets total)
    task1 = Task(
        description=(
            f"Research the topic: '{topic}'. Produce a compact research brief in markdown. "
            "Stay factual; if unsure, write 'unknown' briefly and continue. "
            "ONLY output the brief (no internal reasoning)."
        ),
        expected_output=(
            f"All content MUST be about: {topic}\n"
            "Output EXACTLY 5 bullets TOTAL, covering these five angles (one bullet each):\n"
            "1) Key term + one-line definition\n"
            "2) Core concept\n"
            "3) Common pitfall\n"
            "4) Current trend\n"
            "5) Real-world example or use case\n"
            "Do NOT include lines starting with 'Thought:'. Do NOT use placeholders."
        ),
        agent=researcher,
    )

    # TASK 2 — Top 5 insights (numbered 1–5)
    task2 = Task(
        description=(
            f"From the research brief on '{topic}', extract the most important takeaways. "
            "Keep it compact—only 5 insights."
        ),
        expected_output=(
            f"Top 5 Insights about {topic}:\n"
            "- Numbered list 1–5.\n"
            "- Each item is 1–2 sentences and ends with: 'Why it matters: …'\n"
            "ONLY output the insights. No 'Thought:' lines. No placeholders."
        ),
        agent=analyst,
        depends_on=[task1],
        context=[task1],
    )

    # TASK 3 — 5-part outline (exactly 5 bullets = future sections)
    task3 = Task(
        description=(
            f"Turn the insights about '{topic}' into a beginner-friendly outline with exactly 5 sections. "
            "Each section should be a short, descriptive heading with ONE brief bullet underneath."
        ),
        expected_output=(
            "Markdown outline with EXACTLY 5 top-level bullets (these become sections):\n"
            "- Introduction (what/why) — one sub-bullet\n"
            "- Fundamentals — one sub-bullet\n"
            "- Applications/Examples — one sub-bullet\n"
            "- Challenges/Pitfalls — one sub-bullet\n"
            "- Getting Started or Conclusion — one sub-bullet\n"
            "Ground the bullets in the Top 5 Insights. No placeholders. ONLY output the outline. No 'Thought:'."
        ),
        agent=synthesizer,
        depends_on=[task2],
        context=[task2],
    )

    # TASK 4 — Short article (≈400–500 words, 5 sections max)
    task4 = Task(
        description=(
            f"Write a concise, beginner-friendly blog post on '{topic}' using the entire prior context "
            "(brief + insights + outline). ONLY output the final article. "
            "Do NOT include analysis, internal reasoning, or lines starting with 'Thought:'. "
            "Do NOT say 'I can' or 'I will'. Replace all placeholders with real content."
        ),
        expected_output=(
            f"A ~400–500 word markdown article about {topic} with:\n"
            "- A clear title including the topic\n"
            "- 2–3 sentence introduction\n"
            "- Up to 5 sections (H2/H3) matching the outline (keep each section tight)\n"
            "- Short paragraphs and/or a few bullets\n"
            "- A concise one-line TL;DR at the end\n"
            "ONLY the article text—no extra commentary."
        ),
        agent=writer,
        depends_on=[task3],
        context=[task1, task2, task3],
)



    crew = Crew(
        agents=[researcher, analyst, synthesizer, writer],
        tasks=[task1, task2, task3, task4],
        verbose=True,
    )

    return crew
