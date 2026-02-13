from fastapi import FastAPI
from src.agent import RAG_agent
from pydantic import BaseModel

app = FastAPI(
    title="RAG agent API",
    description="API for a RAG-powered chatbot",
    version="1.0.0"
)

rag_agent = RAG_agent()

class Query(BaseModel):
    question: str
    class Config:
        json_schema_extra = {
            "example": {
                "question": "Who is Anders Holm?"
            }
        }

@app.post("/chat",
          summary="Chat with the RAG agent",
          description="Send a question to the RAG agent and receive an answer.",
          response_description="The agent's response to the question."
    )
async def chat(query: Query):
    result = rag_agent.invoke(
    {"messages": [{"role": "user", "content": query.question}]}
    )
    return {"response": result["messages"][-1].content}


