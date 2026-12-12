
from langchain_text_splitters import (
    RecursiveCharacterTextSplitter,
    Language
)
from langchain_core.documents import Document

LANGUAGE_MAP = {
    "python": Language.PYTHON,
    "javascript": Language.JS,
    "typescript": Language.TS,
    "java": Language.JAVA,
    "cpp": Language.CPP,
    "html": Language.HTML
}


def split_source_file(file: dict) -> list:

    language = file["language"]
    content = file["content"]

    if language in LANGUAGE_MAP:
        splitter = RecursiveCharacterTextSplitter.from_language(
            language=LANGUAGE_MAP[language],
            chunk_size=1000,
            chunk_overlap=150
        )
    else:
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=150
        )

    return splitter.split_text(content)


def create_code_documents(file: dict, repo: str, branch: str) -> list[Document]:

    chunks = split_source_file(file)
    documents = []

    for index, chunk in enumerate(chunks):

        document = Document(
            page_content=chunk,
            metadata={
                "repository": repo,
                "branch": branch,
                "file_path": file["file_path"],
                "language": file["language"],
                "chunk_index": index
            }
        )

        documents.append(document)

    return documents





