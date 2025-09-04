from fastapi import FastAPI
from api.routes import router as api_router

app = FastAPI()

@app.on_event("startup")
async def startup_event():
    # Initialize resources or perform startup tasks
    pass

@app.on_event("shutdown")
async def shutdown_event():
    # Clean up resources or perform shutdown tasks
    pass

app.include_router(api_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)