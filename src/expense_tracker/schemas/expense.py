"""
Pydantic schemas for Expense model.
"""

from datetime import date, datetime
from decimal import Decimal
from typing import List, Optional

from pydantic import Field, validator

from .base import BaseSchema, TimestampedSchema


class ExpenseBase(BaseSchema):
    """Base expense schema with common fields."""
    
    amount: Decimal = Field(..., gt=0, decimal_places=2, description="Expense amount")
    description: str = Field(..., min_length=1, max_length=500, description="Expense description")
    date: date = Field(..., description="Expense date")
    category_id: int = Field(..., gt=0, description="Category ID")
    notes: Optional[str] = Field(None, max_length=1000, description="Additional notes")
    receipt_url: Optional[str] = Field(None, max_length=500, description="Receipt image URL")
    tags: Optional[str] = Field(None, max_length=200, description="Comma-separated tags")


class ExpenseCreate(ExpenseBase):
    """Schema for creating a new expense."""
    
    @validator('description')
    def description_must_not_be_empty(cls, v):
        """Validate that description is not empty after stripping."""
        if not v.strip():
            raise ValueError('Expense description cannot be empty')
        return v.strip()
    
    @validator('amount')
    def amount_must_be_positive(cls, v):
        """Validate that amount is positive."""
        if v <= 0:
            raise ValueError('Amount must be greater than 0')
        return v
    
    @validator('date')
    def date_must_not_be_future(cls, v):
        """Validate that date is not in the future."""
        if v > date.today():
            raise ValueError('Expense date cannot be in the future')
        return v
    
    @validator('tags')
    def normalize_tags(cls, v):
        """Normalize tags by removing duplicates and empty tags."""
        if not v:
            return None
        
        # Split by comma, strip whitespace, remove empty tags, and remove duplicates
        tags = [tag.strip() for tag in v.split(',') if tag.strip()]
        unique_tags = list(dict.fromkeys(tags))  # Remove duplicates while preserving order
        
        return ', '.join(unique_tags) if unique_tags else None


class ExpenseUpdate(BaseSchema):
    """Schema for updating an existing expense."""
    
    amount: Optional[Decimal] = Field(None, gt=0, decimal_places=2)
    description: Optional[str] = Field(None, min_length=1, max_length=500)
    date: Optional[date] = None
    category_id: Optional[int] = Field(None, gt=0)
    notes: Optional[str] = Field(None, max_length=1000)
    receipt_url: Optional[str] = Field(None, max_length=500)
    tags: Optional[str] = Field(None, max_length=200)
    
    @validator('description')
    def description_must_not_be_empty(cls, v):
        """Validate that description is not empty after stripping."""
        if v is not None and not v.strip():
            raise ValueError('Expense description cannot be empty')
        return v.strip() if v else v
    
    @validator('amount')
    def amount_must_be_positive(cls, v):
        """Validate that amount is positive."""
        if v is not None and v <= 0:
            raise ValueError('Amount must be greater than 0')
        return v
    
    @validator('date')
    def date_must_not_be_future(cls, v):
        """Validate that date is not in the future."""
        if v is not None and v > date.today():
            raise ValueError('Expense date cannot be in the future')
        return v
    
    @validator('tags')
    def normalize_tags(cls, v):
        """Normalize tags by removing duplicates and empty tags."""
        if v is None:
            return None
        if v == "":
            return None
        
        # Split by comma, strip whitespace, remove empty tags, and remove duplicates
        tags = [tag.strip() for tag in v.split(',') if tag.strip()]
        unique_tags = list(dict.fromkeys(tags))  # Remove duplicates while preserving order
        
        return ', '.join(unique_tags) if unique_tags else None


class ExpenseResponse(ExpenseBase, TimestampedSchema):
    """Schema for expense responses."""
    
    # Include category information
    category_name: Optional[str] = Field(None, description="Category name")
    category_color: Optional[str] = Field(None, description="Category color")
    category_icon: Optional[str] = Field(None, description="Category icon")
    
    # Computed fields
    formatted_amount: Optional[str] = Field(None, description="Formatted amount with currency")
    tag_list: Optional[List[str]] = Field(None, description="Tags as a list")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "amount": 25.99,
                "description": "Lunch at downtown restaurant",
                "date": "2024-01-15",
                "category_id": 1,
                "category_name": "Food & Dining",
                "category_color": "#FF6384",
                "category_icon": "🍽️",
                "notes": "Great food, will come back",
                "receipt_url": "/uploads/receipt_123.jpg",
                "tags": "restaurant, lunch, business",
                "tag_list": ["restaurant", "lunch", "business"],
                "formatted_amount": "$25.99",
                "created_at": "2024-01-15T12:30:00Z",
                "updated_at": "2024-01-15T12:30:00Z"
            }
        }


class ExpenseFilters(BaseSchema):
    """Schema for expense filtering parameters."""
    
    category_ids: Optional[List[int]] = Field(None, description="Filter by category IDs")
    min_amount: Optional[Decimal] = Field(None, ge=0, description="Minimum amount")
    max_amount: Optional[Decimal] = Field(None, ge=0, description="Maximum amount")
    start_date: Optional[date] = Field(None, description="Start date")
    end_date: Optional[date] = Field(None, description="End date")
    search: Optional[str] = Field(None, max_length=100, description="Search in description")
    tags: Optional[List[str]] = Field(None, description="Filter by tags")
    
    @validator('max_amount')
    def max_amount_must_be_greater_than_min(cls, v, values):
        """Validate that max_amount is greater than min_amount."""
        if v is not None and 'min_amount' in values and values['min_amount'] is not None:
            if v < values['min_amount']:
                raise ValueError('Maximum amount must be greater than minimum amount')
        return v
    
    @validator('end_date')
    def end_date_must_be_after_start_date(cls, v, values):
        """Validate that end_date is after start_date."""
        if v is not None and 'start_date' in values and values['start_date'] is not None:
            if v < values['start_date']:
                raise ValueError('End date must be after start date')
        return v


class ExpenseSummary(BaseSchema):
    """Schema for expense summary statistics."""
    
    total_expenses: int = Field(description="Total number of expenses")
    total_amount: Decimal = Field(description="Total amount spent")
    average_amount: Decimal = Field(description="Average amount per expense")
    min_amount: Decimal = Field(description="Minimum expense amount")
    max_amount: Decimal = Field(description="Maximum expense amount")
    date_range: dict = Field(description="Date range of expenses")
    
    class Config:
        json_schema_extra = {
            "example": {
                "total_expenses": 125,
                "total_amount": 2450.75,
                "average_amount": 19.61,
                "min_amount": 3.50,
                "max_amount": 450.00,
                "date_range": {
                    "start_date": "2024-01-01",
                    "end_date": "2024-01-31"
                }
            }
        }
