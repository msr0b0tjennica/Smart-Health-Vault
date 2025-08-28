import uvicorn
from fastapi import FastAPI
from app.routes import doctor_routes

app = FastAPI(title="Doctor Service")

app.include_router(doctor_routes.router)

if __name__ == "__main__":
    uvicorn.run("run:app", host="127.0.0.1", port=8003, reload=True)
