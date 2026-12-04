from fastapi import FastAPI
from pydantic import BaseModel
from search.search import search
import uvicorn

app = FastAPI()

class SearchRequest(BaseModel):
    query: str

class SearchResponse(BaseModel):
    query: str
    answer: str

@app.post("/search", response_model=SearchResponse)
def search_endpoint(request: SearchRequest):

    answer = search(request.query)

    return {
        "query": request.query,
        "answer": answer
    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)