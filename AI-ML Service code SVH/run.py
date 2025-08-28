import uvicorn
from fastapi import FastAPI
from app.routes import ml_routes

app = FastAPI(title="AI/ML Service")

app.include_router(ml_routes.router)

if __name__ == "__main__":
    uvicorn.run("run:app", host="127.0.0.1", port=8002, reload=True)
