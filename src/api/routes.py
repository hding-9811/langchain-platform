from fastapi import APIRouter, Query
from fastapi.responses import StreamingResponse
from typing import Optional
import asyncio
from agents.custom_agents import CustomAssistant
from config.settings import Config

router = APIRouter()

# Create a CustomAssistant instance with just the config
qa_agent = CustomAssistant(config=Config)

async def generate_stream(question: str):
    try:
        response = qa_agent.perform_task(question)
        # Split the response into words and stream them
        for word in response.split():
            yield f"{word} "
            await asyncio.sleep(0.1)
    except Exception as e:
        yield f"Error: {str(e)}"

@router.get("/ask")
async def ask_question(question: str, stream: Optional[bool] = Query(False, description="Enable streaming output")):
    if stream:
        return StreamingResponse(generate_stream(question), media_type="text/plain")
    else:
        response = qa_agent.perform_task(question)
        return {"answer": response}

@router.get("/health")
async def health_check():
    return {"status": "healthy"}

@router.post("/process")
async def process_data(data: dict):
    # Implement your processing logic here
    return {"result": "processed data"}