from crew.crew_config import create_research_assistant_crew

def main():
    topic = input("Enter a topic for research: ").strip()
    if not topic:
        topic = "How quantum computers work"

    crew = create_research_assistant_crew(topic)
    result = crew.kickoff()

    # Show each task's output for debugging/quality checks
    try:
        for i, t in enumerate(crew.tasks, start=1):
            print(f"\n--- Task {i}: {t.agent.role} Output ---")
            out = getattr(t, "output", None)
            # Some versions expose .raw, others just str; handle both
            text = getattr(out, "raw", None) if out else None
            print(text or str(out) or "(no output captured)")
    except Exception:
        pass


    print("\n📝 Final Output:")
    print("=" * 60)
    print(result)
    print("=" * 60)

if __name__ == "__main__":
    main()
