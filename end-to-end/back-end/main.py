from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agent import agent_executor
from langchain_core.messages import HumanMessage
import uvicorn

# Initialize FastAPI app
app = FastAPI(
    title="AI Agent API",
    description="REST API for querying an AI agent with access to Wikipedia, Google Search, ArXiv, and RAG",
    version="1.0.0"
)

# Configure CORS to allow all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allow all methods
    allow_headers=["*"],  # Allow all headers
)


# Request model for query endpoint
class QueryRequest(BaseModel):
    input_text: str

    class Config:
        json_schema_extra = {
            "example": {
                "input_text": "Find me the latest research papers on reinforcement learning published on arXiv."
            }
        }


# Response model for query endpoint
class QueryResponse(BaseModel):
    response: dict


def query(input_text: str):
    """
    Helper function to interact with the agent
    """
    response = agent_executor.invoke({
        "messages": [
            HumanMessage(content=input_text)
        ]
    })

    return response


# Health check endpoint
@app.get("/health", tags=["Health"])
async def health_check():
    """
    Health check endpoint to verify the service is running
    """
    return {
        "status": "healthy",
        "service": "AI Agent API",
        "version": "1.0.0"
    }


# Query endpoint
@app.post("/query", response_model=QueryResponse, tags=["Agent"])
async def query_agent(request: QueryRequest):
    """
    Query the AI agent with a text input.
    
    The agent has access to:
    - ArXiv for academic papers
    - Google Search for real-time information
    - Wikipedia for topic information
    - RAG-based retriever for LangSmith documentation
    """
    response = query(request.input_text)
    return {"response": response}


if __name__ == "__main__":
    # Run the FastAPI app with uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True  # Enable auto-reload for development
    )
