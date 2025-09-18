from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from app.api.routes import users, auth, scenarios, virtues, progress

app = FastAPI(
    title="Virtue Ethics AI",
    description="An AI system to help users explore and develop virtue ethics through literary-inspired scenarios",
    version="0.1.0"
)

# CORS configuration
origins = [
    "http://localhost:3000",  # React frontend default
    "http://localhost:8000",  # For local development
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(users.router, prefix="/api/users", tags=["Users"])
app.include_router(virtues.router, prefix="/api/virtues", tags=["Virtues"])
app.include_router(scenarios.router, prefix="/api/scenarios", tags=["Scenarios"])
app.include_router(progress.router, prefix="/api/progress", tags=["Progress"])

@app.get("/", tags=["Root"])
async def root():
    return {"message": "Welcome to the Virtue Ethics AI API"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)