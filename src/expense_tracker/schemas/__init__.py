"""
Pydantic schemas for request/response validation.
"""

from .base import (
    BaseSchema,
    TimestampedSchema,
    PaginationParams,
    PaginatedResponse,
    ErrorResponse,
    SuccessResponse,
)
from .category import (
    CategoryBase,
    CategoryCreate,
    CategoryUpdate,
    CategoryResponse,
    CategorySummary,
    CategoryWithExpenses,
)
from .expense import (
    ExpenseBase,
    ExpenseCreate,
    ExpenseUpdate,
    ExpenseResponse,
    ExpenseFilters,
    ExpenseSummary,
)

__all__ = [
    # Base schemas
    "BaseSchema",
    "TimestampedSchema",
    "PaginationParams",
    "PaginatedResponse",
    "ErrorResponse",
    "SuccessResponse",
    # Category schemas
    "CategoryBase",
    "CategoryCreate",
    "CategoryUpdate",
    "CategoryResponse",
    "CategorySummary",
    "CategoryWithExpenses",
    # Expense schemas
    "ExpenseBase",
    "ExpenseCreate",
    "ExpenseUpdate",
    "ExpenseResponse",
    "ExpenseFilters",
    "ExpenseSummary",
]
