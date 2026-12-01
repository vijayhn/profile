from crewai import LLM


llm = LLM(
    model="ollama/llama3.2:1b"
)


manager_llm = LLM(
    model="ollama/qwen2.5-coder:14b"
)


