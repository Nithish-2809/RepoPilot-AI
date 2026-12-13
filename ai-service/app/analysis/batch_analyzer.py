from gemini_client import get_llm
from context_builder import build_repository_context


async def analyze_batch(batch):

    llm = get_llm()

    context = build_repository_context(batch)

    prompt = f"""
    You are a senior software engineer analyzing a GitHub repository.

    Analyze the following source code and provide:

    1. Purpose of the code
    2. Important functions and classes
    3. Dependencies and relationships between files
    4. Important architectural observations

    Rules:
    - Base your analysis only on the provided code.
    - Mention relevant file paths.
    - Do not invent missing information.
    - Keep the summary concise but informative.

    SOURCE CODE:
    {context}
    """

    response = await llm.ainvoke(prompt)

    return response.text


if __name__ == "__main__":
    import asyncio
    from langchain_core.documents import Document

    batch = [
        Document(
            page_content="def add(a, b):\n    return a + b",
            metadata={
                "file_path": "utils.py",
                "language": "python",
                "chunk_index": 0
            }
        )
    ]

    result = asyncio.run(analyze_batch(batch))

    print(result)

