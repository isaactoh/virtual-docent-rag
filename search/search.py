from dotenv import load_dotenv
from openai import OpenAI
import os

from database.chroma import search_chunks

load_dotenv()

client = OpenAI(
    base_url=os.getenv("OPENAPI_URL"),
    api_key=os.getenv("OPENAPI_KEY")
)


def search(exhibit, query):
    # 1. Retrieve relevant chunks
    relevant_chunks = search_chunks(exhibit, query)

    # 2. Build context
    context = "\n\n".join(str(chunk) for chunk in relevant_chunks)

    # 3. Send context to llama.cpp
    response = client.chat.completions.create(
        model="local-model",
        messages=[
            {
                "role": "system",
                "content": """
                You are a knowledgeable museum tour guide.
                Answer questions using only the provided context.
                If the answer is not in the context, say you don't know.
                """
            },
            {
                "role": "user",
                "content": f"""
                Context:
                {context}

                Question:
                {query}
                """
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content