"""
Categories API routes.
"""

from fastapi import APIRouter

router = APIRouter()


@router.get("/")
async def list_categories():
    """List all categories."""
    return {"message": "Categories endpoint - coming soon!"}
