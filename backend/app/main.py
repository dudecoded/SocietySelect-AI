"""SocietySelect AI FastAPI application entry point."""
from fastapi import FastAPI
from app.routers.ml import router as ml_router

app = FastAPI(title="SocietySelect AI API",
              description="Resume processing, skill matching, and candidate decision support.",
              version="0.1.0")
app.include_router(ml_router)

@app.get("/health", tags=["Health"])
def health_check() -> dict[str, str]:
    return {"status": "healthy"}
