"""
Base Pydantic schemas with common fields and configuration.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class BaseSchema(BaseModel):
    """Base schema with common configuration."""
    
    model_config = ConfigDict(
        from_attributes=True,  # Enable ORM mode for SQLAlchemy models
        use_enum_values=True,  # Use enum values instead of enum objects
        validate_assignment=True,  # Validate on assignment
        arbitrary_types_allowed=True,  # Allow arbitrary types like Decimal
        str_strip_whitespace=True,  # Strip whitespace from strings
    )


class TimestampedSchema(BaseSchema):
    """Schema with timestamp fields."""
    
    id: int
    created_at: datetime
    updated_at: datetime


class PaginationParams(BaseSchema):
    """Schema for pagination parameters."""
    
    page: int = 1
    size: int = 50
    
    def offset(self) -> int:
        """Calculate offset for database query."""
        return (self.page - 1) * self.size


class PaginatedResponse(BaseSchema):
    """Schema for paginated responses."""
    
    items: list
    total: int
    page: int
    size: int
    pages: int
    
    @classmethod
    def create(cls, items: list, total: int, page: int, size: int):
        """Create paginated response."""
        pages = (total + size - 1) // size  # Ceiling division
        return cls(
            items=items,
            total=total,
            page=page,
            size=size,
            pages=pages
        )


class ErrorResponse(BaseSchema):
    """Schema for error responses."""
    
    detail: str
    error_code: Optional[str] = None
    field_errors: Optional[dict] = None


class SuccessResponse(BaseSchema):
    """Schema for success responses."""
    
    message: str
    data: Optional[dict] = None
