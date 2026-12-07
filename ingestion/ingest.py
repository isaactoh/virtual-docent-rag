from database.chroma import embed
from ingestion.loader import load_documents

chunks = load_documents(r"docs/exhibits")

embed(chunks)