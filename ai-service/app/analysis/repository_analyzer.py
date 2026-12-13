
import asyncio

from .gemini_client import get_llm
from .batch_processing import create_document_batches, analyze_batches

from app.ingestion.repository_ingestion import prepare_repository


# 1. FINAL GEMINI SYNTHESIS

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
    - Preserve source file paths and line references from batch summaries.
    - Never invent line numbers or source references.

    BATCH SUMMARIES:
    {combined}
    """

    async for chunk in llm.astream(prompt):
        if chunk.text:
            yield chunk.text


# 2. COMPLETE REPOSITORY ANALYSIS PIPELINE

async def analyze_repository(owner, repo):

    print("Fetching repository...")

    repository = await asyncio.to_thread(
        prepare_repository, owner, repo
    )

    documents = repository["documents"]

    if not documents:
        raise ValueError("No documents found for analysis")

    print("Documents created:", len(documents))

    batches = create_document_batches(documents)

    print("Total batches:", len(batches))

    summaries = await analyze_batches(batches)

    print("\nGenerating final analysis...\n")

    async for chunk in generate_final_analysis(summaries):
        yield chunk


# QUICK TEST

if __name__ == "__main__":

    async def test():

        async for chunk in analyze_repository("expressjs", "express"):
            print(chunk, end="", flush=True)

    asyncio.run(test())
