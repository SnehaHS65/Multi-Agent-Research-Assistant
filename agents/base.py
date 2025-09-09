from crewai import LLM

def get_llm(temp: float = 0.7) -> LLM:
    """
    Returns an Ollama LLM with configurable temperature.
    Default = 0.7, but can be overridden.
    """
    return LLM(
        model="ollama/llama3",             # or llama3:latest
        base_url="http://localhost:11434",
        temperature=temp,
        stop=["Thought:", "Reasoning:", "Internal:"]  # 🚫 block chain-of-thought leaks
    )
