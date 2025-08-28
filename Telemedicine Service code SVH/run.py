import uvicorn
from fastapi import FastAPI
from app.routes import telemed_routes

app = FastAPI(title="Telemedicine Service")

app.include_router(telemed_routes.router)

if __name__ == "__main__":
    uvicorn.run("run:app", host="127.0.0.1", port=8004, reload=True)
