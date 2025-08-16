"""
Main FastAPI application for the Expense Tracker.
"""

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
import os
from pathlib import Path

# Get the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent.parent

app = FastAPI(
    title="Expense Tracker",
    description="A modern Python expense tracking application with analytics and visualization",
    version="0.1.0"
)

# Mount static files
static_path = BASE_DIR / "static"
if static_path.exists():
    app.mount("/static", StaticFiles(directory=str(static_path)), name="static")

# Setup templates
templates_path = BASE_DIR / "templates"
if templates_path.exists():
    templates = Jinja2Templates(directory=str(templates_path))

@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    """Root endpoint - serves the main page."""
    if templates_path.exists():
        return templates.TemplateResponse("index.html", {"request": request})
    return {"message": "Welcome to Expense Tracker API", "docs": "/docs"}

@app.get("/health")
async def health_check():
    """Health check endpoint for deployment monitoring."""
    return {"status": "healthy", "service": "expense-tracker"}

# Include your routers here as you build them
# from .routers import expenses, categories, analytics
# app.include_router(expenses.router, prefix="/api/v1/expenses", tags=["expenses"])
# app.include_router(categories.router, prefix="/api/v1/categories", tags=["categories"])
# app.include_router(analytics.router, prefix="/api/v1/analytics", tags=["analytics"])

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("src.expense_tracker.main:app", host="0.0.0.0", port=port, reload=False)
