# RAG Backend for Virtual Docent

This project aims to create a retrieval-augmented generation backend for a virtual museum docent to reply to questions grounded in museum documentation.

## How it works

**Ingestion**
1. All museum documentation are converted to `.md` files from their respective formats and stored in [docs/exhibits](docs/exhibits). (TODO)
2. All `.md` files in [docs/exhibits](docs/exhibits) are turned into chunks with exhibit and section metadata in [ingestion/mdchunker.py](ingestion/mdchunker.py).
3. The chunks are embedded in a vector database in [database/chroma.py](database/chroma.py) using the `BAAI/bge-base-en-v1.5` model.

**Answering Questions**
1. Questions and the exhibit (identified through localisation) are posted to the [FastAPI backend](main.py).
2. `search_chunks` in [database/chroma.py](database/chroma.py)embeds the question and returns relevant chunks belonging only to the exhibit.
3. The LLM constructs a response using the relevant chunks in [search/search.py](search/search.py) and returns the answer through the API.

## Running the backend

### Install Dependencies

`pip install -r requirements.txt`

### Run model locally

`llama-server -hf ggml-org/gemma-4-E2B-it-GGUF`

### Set `.env` variables

Create a `.env` file from `.env.example`

### Run Ingestion

`python -m ingestion.ingest`

### Start Server

`python -m main`

### Streamlit Interface

`streamlit run app.py`

## Components

### Docs
`.md` documents in [docs/exhibits](docs/exhibits) have the following format:

```
# Exhibit Name

Text

## Section 1

### Section 1.1

Text

### Section 1.2

Text

## Section 2

Text
```

### Ingestion

Chunks exhibit data and embeds them in vector database.

Does not have to be run every time.

Does not have to be packaged and imported to mobile device.

### Search

Filters by exhibit, retrieves similar chunks, constructs an answer by prompting the LLM.

### FastAPI

Has the following endpoints:
* `GET /exhibits`: get all exhibits
* `POST /search` with body `{"exhibit": exhibit, "query": query}`: ask about the exhibit

## Future

### Document Ingestion

* Convert museum documentation from other formats to `.md` files.

### Performance Improvements

* Use more lightweight models or tune the models to reduce latency from the current ~4.2s.

### Mobile Integration

* Migrate to a more lightweight vector database (e.g.`sqlite-vec`).

* Implement a simple Unity app that transcribes verbal questions and posts them along with the identified exhibit to the backend.