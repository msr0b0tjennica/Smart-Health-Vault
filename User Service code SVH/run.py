from fastapi import FastAPI
from app.routes.user_routes import router as user_router
from app.routes.config_routes import router as config_router

app = FastAPI(
    title="User Service API",
    description="Handles user management for SmartHealthVault",
    version="1.0.0"
)

app.include_router(user_router, prefix="/users", tags=["users"])
app.include_router(config_router, prefix="/config", tags=["config"])