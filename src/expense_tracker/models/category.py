"""
Category model for organizing expenses into different categories.
"""

from typing import List, Optional

from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class Category(Base):
    """Model for expense categories."""
    
    __tablename__ = "categories"
    
    # Core fields
    name: Mapped[str] = mapped_column(String(100), nullable=False, unique=True, index=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    color: Mapped[str] = mapped_column(String(7), nullable=False, default="#6366F1")  # Hex color
    icon: Mapped[Optional[str]] = mapped_column(String(50), nullable=True, default="💰")  # Emoji or icon name
    
    # Relationships
    expenses: Mapped[List["Expense"]] = relationship(
        "Expense", back_populates="category", cascade="all, delete-orphan"
    )
    
    def __repr__(self) -> str:
        """String representation of the category."""
        return f"<Category(id={self.id}, name='{self.name}')>"
    
    @property
    def expense_count(self) -> int:
        """Get the number of expenses in this category."""
        return len(self.expenses) if self.expenses else 0
