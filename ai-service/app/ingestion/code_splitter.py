
from bisect import bisect_right
from langchain_text_splitters import RecursiveCharacterTextSplitter, Language
from langchain_core.documents import Document


LANGUAGE_MAP = {
    "python": Language.PYTHON,
    "javascript": Language.JS,
    "typescript": Language.TS,
    "java": Language.JAVA,
    "cpp": Language.CPP,
    "html": Language.HTML,
}


def get_splitter(language):
    if language in LANGUAGE_MAP:
        return RecursiveCharacterTextSplitter.from_language(
            language=LANGUAGE_MAP[language],
            chunk_size=1000,
            chunk_overlap=150,
            add_start_index=True
        )

    return RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150,
        add_start_index=True
    )


def create_code_documents(file, repo, branch):
    content = file["content"]
    language = file["language"]

    splitter = get_splitter(language)

    documents = splitter.create_documents([content])

    # Character positions where each line starts.
    line_starts = [0]

    for index, char in enumerate(content):
        if char == "\n":
            line_starts.append(index + 1)

    for index, doc in enumerate(documents):
        start = doc.metadata["start_index"]
        end = start + len(doc.page_content)

        start_line = bisect_right(line_starts, start)
        end_line = bisect_right(line_starts, end - 1)

        doc.metadata = {
            "repository": repo,
            "branch": branch,
            "file_path": file["file_path"],
            "language": language,
            "chunk_index": index,
            "start_line": start_line,
            "end_line": end_line
        }

    return documents


