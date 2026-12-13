
import asyncio

from langchain_core.documents import Document
from .gemini_client import get_llm


# 1. BUILD CONTEXT

def build_repository_context(documents: list[Document]) -> str:

    sections = []

    for doc in documents:
        metadata = doc.metadata

        section = (
            f"File: {metadata['file_path']}\n"
            f"Language: {metadata['language']}\n"
            f"Chunk: {metadata['chunk_index']}\n\n"
            f"```{metadata['language']}\n"
            f"{doc.page_content}\n"
            f"```"
        )

        sections.append(section)

    return "\n\n---\n\n".join(sections)


# 2. CREATE BATCHES

def create_document_batches(documents: list[Document], max_chars=30000):

    if max_chars <= 0:
        raise ValueError("max_chars must be positive")

    batches = []
    batch = []

    for doc in documents:

        if len(build_repository_context(batch + [doc])) > max_chars:

            if not batch:
                raise ValueError("Single document exceeds batch limit")

            batches.append(batch)
            batch = []

        if len(build_repository_context([doc])) > max_chars:
            raise ValueError("Single document exceeds batch limit")

        batch.append(doc)

    if batch:
        batches.append(batch)

    return batches


# 3. ANALYZE ONE BATCH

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


# 4. ANALYZE MULTIPLE BATCHES IN PARALLEL

async def analyze_batches(batches):

    semaphore = asyncio.Semaphore(3)

    async def process(batch):
        async with semaphore:
            return await analyze_batch(batch)

    tasks = []

    for batch in batches:
        tasks.append(process(batch))

    return await asyncio.gather(*tasks)


# QUICK TEST

if __name__ == "__main__":

    documents = []

    for i in range(3):
        doc = Document(
            page_content=f"def add_{i}(a, b): return a + b",
            metadata={
                "file_path": f"file_{i}.py",
                "language": "python",
                "chunk_index": 0
            }
        )

        documents.append(doc)

    batches = create_document_batches(documents, max_chars=200)

    print("Total batches:", len(batches))

    summaries = asyncio.run(analyze_batches(batches))

    for summary in summaries:
        print(summary[:200])
