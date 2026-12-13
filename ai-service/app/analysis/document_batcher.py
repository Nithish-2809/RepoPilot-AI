
from langchain_core.documents import Document
from context_builder import build_repository_context

def create_document_batches(documents: list[Document], max_chars=30000):

    batches = []
    batch = []

    for doc in documents:

        # Check whether adding this document exceeds the limit
        if len(build_repository_context(batch + [doc])) > max_chars:

            if not batch:
                raise ValueError("Single document exceeds batch limit")

            batches.append(batch)
            batch = []

        batch.append(doc)

    if batch:
        batches.append(batch)

    return batches


