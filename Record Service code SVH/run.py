import uvicorn
from fastapi import FastAPI
from app.routes import record_routes

app = FastAPI(title="Record Management Service")

app.include_router(record_routes.router)

if __name__ == "__main__":
    uvicorn.run("run:app", host="127.0.0.1", port=8001, reload=True)
