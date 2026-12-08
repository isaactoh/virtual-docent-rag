import uvicorn
import os

from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from search.search import search
from database.chroma import get_exhibits

app = FastAPI()

load_dotenv()
host = os.getenv("HOST")
port = int(os.getenv("PORT"))

class ExhibitResponse(BaseModel):
    exhibits: list[str]

@app.get("/exhibits", response_model=ExhibitResponse)
def exhibits_endpoint():
    exhibits = get_exhibits()

    return {
        "exhibits": exhibits
    }

class SearchRequest(BaseModel):
    exhibit: str
    query: str

class SearchResponse(BaseModel):
    exhibit: str
    query: str
    answer: str

@app.post("/search", response_model=SearchResponse)
def search_endpoint(request: SearchRequest):

    answer = search(request.exhibit, request.query)

    return {
        "exhibit": request.exhibit,
        "query": request.query,
        "answer": answer
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host=host, port=port)