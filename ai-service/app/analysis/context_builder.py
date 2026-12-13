from langchain_core.documents import Document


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
