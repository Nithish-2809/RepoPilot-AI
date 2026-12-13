
from gemini_client import get_llm


async def generate_final_analysis(summaries):

    llm = get_llm()

    combined = "\n\n---\n\n".join(summaries)

    prompt = f"""
    You are a senior software engineer analyzing a GitHub repository.

    Below are summaries of different parts of the same repository.

    Combine them into one clear repository analysis.

    Include:
    1. Repository purpose
    2. Main technologies and dependencies
    3. Architecture and important modules
    4. Important functions and their responsibilities
    5. How different modules interact
    6. Key observations for developers

    Rules:
    - Use only information supported by the summaries.
    - Mention relevant file paths.
    - Do not invent missing details.
    - Avoid repeating the same information.
    - Explain the repository as a whole, not batch by batch.

    BATCH SUMMARIES:
    {combined}
    """

    async for chunk in llm.astream(prompt):
        if chunk.text:
            yield chunk.text




