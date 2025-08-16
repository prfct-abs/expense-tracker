"""
Pydantic schemas for Category model.
"""

from typing import Optional

from pydantic import Field, validator

from .base import BaseSchema, TimestampedSchema


class CategoryBase(BaseSchema):
    """Base category schema with common fields."""
    
    name: str = Field(..., min_length=1, max_length=100, description="Category name")
    description: Optional[str] = Field(None, max_length=500, description="Category description")
    color: str = Field(default="#6366F1", regex=r"^#[0-9A-Fa-f]{6}$", description="Hex color code")
    icon: Optional[str] = Field(default="💰", max_length=50, description="Category icon (emoji or name)")


class CategoryCreate(CategoryBase):
    """Schema for creating a new category."""
    
    @validator('name')
    def name_must_not_be_empty(cls, v):
        """Validate that name is not empty after stripping."""
        if not v.strip():
            raise ValueError('Category name cannot be empty')
        return v.strip()
    
    @validator('color')
    def color_must_be_valid_hex(cls, v):
        """Validate hex color format."""
        if not v.startswith('#'):
            v = f"#{v}"
        if len(v) != 7:
            raise ValueError('Color must be a 6-digit hex code')
        return v.upper()


class CategoryUpdate(BaseSchema):
    """Schema for updating an existing category."""
    
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    color: Optional[str] = Field(None, regex=r"^#[0-9A-Fa-f]{6}$")
    icon: Optional[str] = Field(None, max_length=50)
    
    @validator('name')
    def name_must_not_be_empty(cls, v):
        """Validate that name is not empty after stripping."""
        if v is not None and not v.strip():
            raise ValueError('Category name cannot be empty')
        return v.strip() if v else v
    
    @validator('color')
    def color_must_be_valid_hex(cls, v):
        """Validate hex color format."""
        if v is not None:
            if not v.startswith('#'):
                v = f"#{v}"
            if len(v) != 7:
                raise ValueError('Color must be a 6-digit hex code')
            return v.upper()
        return v


class CategoryResponse(CategoryBase, TimestampedSchema):
    """Schema for category responses."""
    
    expense_count: Optional[int] = Field(default=0, description="Number of expenses in this category")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "name": "Food & Dining",
                "description": "Restaurants, groceries, and food delivery",
                "color": "#FF6384",
                "icon": "🍽️",
                "expense_count": 15,
                "created_at": "2024-01-01T00:00:00Z",
                "updated_at": "2024-01-01T00:00:00Z"
            }
        }


class CategorySummary(BaseSchema):
    """Schema for category summary with spending information."""
    
    id: int
    name: str
    color: str
    icon: Optional[str]
    total_expenses: int = Field(description="Number of expenses")
    total_amount: float = Field(description="Total amount spent")
    percentage: float = Field(description="Percentage of total spending")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "name": "Food & Dining",
                "color": "#FF6384",
                "icon": "🍽️",
                "total_expenses": 15,
                "total_amount": 450.75,
                "percentage": 25.5
            }
        }


class CategoryWithExpenses(CategoryResponse):
    """Schema for category with related expenses."""
    
    from .expense import ExpenseResponse  # Import here to avoid circular import
    
    expenses: list[ExpenseResponse] = Field(default=[], description="Related expenses")
