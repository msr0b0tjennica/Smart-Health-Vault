import uvicorn
from fastapi import FastAPI
from app.routes import insurance_routes

app = FastAPI(title="Insurance Service")
app.include_router(insurance_routes.router)

if __name__ == "__main__":
    uvicorn.run("run:app", host="127.0.0.1", port=8006, reload=True)
