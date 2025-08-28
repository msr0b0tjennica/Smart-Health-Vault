import uvicorn
from fastapi import FastAPI
from app.routes import notification_routes

app = FastAPI(title="Notification Service")
app.include_router(notification_routes.router)

if __name__ == "__main__":
    uvicorn.run("run:app", host="127.0.0.1", port=8005, reload=True)
