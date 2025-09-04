from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
async def health_check():
    return {"status": "healthy"}

@router.post("/process")
async def process_data(data: dict):
    # Implement your processing logic here
    return {"result": "processed data"}