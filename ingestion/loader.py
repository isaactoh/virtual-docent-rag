from pathlib import Path
from ingestion.mdchunker import chunk_md


def load_documents(directory):

    all_chunks = []

    for file_path in Path(directory).glob("*.md"):
        chunks = chunk_md(file_path)
        all_chunks.extend(chunks)

    return all_chunks