"""
Expenses API routes.
"""

from fastapi import APIRouter

router = APIRouter()


@router.get("/")
async def list_expenses():
    """List all expenses."""
    return {"message": "Expenses endpoint - coming soon!"}
