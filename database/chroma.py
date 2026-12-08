import chromadb
from sentence_transformers import SentenceTransformer

client = chromadb.PersistentClient(path="./chromadb")

collection = client.get_or_create_collection(
    name="exhibits",
)

model = SentenceTransformer("BAAI/bge-base-en-v1.5")

def embed(chunks):

    documents = []
    metadatas = []

    for chunk in chunks:

        documents.append(chunk["content"])

        metadatas.append({
            "exhibit": chunk["exhibit"],
            "section": chunk["section"],
            "subsection": chunk["subsection"]
        })

    ids = [f"doc_{i}" for i in range(len(chunks))]

    embeddings = model.encode(
        documents,
    ).tolist()

    collection.upsert(
        ids=ids,
        documents=documents,
        metadatas=metadatas,
        embeddings=embeddings
    )

    print(f"Successfully stored {len(chunks)} chunks")


def search_chunks(exhibit, query, n_results = 3):
    query_embedding = model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
        where={"exhibit": exhibit}
    )

    return results["documents"][0]

def get_exhibits():
    results = collection.get(
        include=["metadatas"]
    )

    exhibits = set()

    for metadata in results["metadatas"]:
        exhibits.add(metadata["exhibit"])

    return sorted(exhibits)