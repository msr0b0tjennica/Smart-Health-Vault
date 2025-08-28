# record_service/record_app.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.record_routes import record_router

# Create FastAPI application
record_app = FastAPI(
    title="Record Management Service",
    description="A microservice for managing records (PDF, text, and image files)",
    version="1.0.0"
)

# Add CORS middleware
record_app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this properly for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include record routes
record_app.include_router(record_router)

@record_app.get("/")
async def root():
    """Root endpoint for the Record Service."""
    return {"message": "Record Management Service is running!"}

@record_app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "record-management"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(record_app, host="0.0.0.0", port=8001)
