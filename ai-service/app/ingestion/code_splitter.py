
from langchain_text_splitters import (
    RecursiveCharacterTextSplitter,
    Language
)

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






