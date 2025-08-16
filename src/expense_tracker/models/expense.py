"""
Expense model for tracking individual expense records.
"""

from datetime import date
from decimal import Decimal
from typing import Optional

from sqlalchemy import Date, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base
from .category import Category


class Expense(Base):
    """Model for individual expense records."""
    
    __tablename__ = "expenses"
    
    # Core expense fields
    amount: Mapped[Decimal] = mapped_column(
        Numeric(10, 2), nullable=False, index=True
    )  # Support up to 99,999,999.99
    description: Mapped[str] = mapped_column(String(500), nullable=False, index=True)
    date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    
    # Category relationship
    category_id: Mapped[int] = mapped_column(
        ForeignKey("categories.id"), nullable=False, index=True
    )
    category: Mapped[Category] = relationship("Category", back_populates="expenses")
    
    # Optional fields
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    receipt_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    tags: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)  # Comma-separated tags
    
    # Future: User relationship (for multi-user support)
    # user_id: Mapped[Optional[int]] = mapped_column(ForeignKey("users.id"), nullable=True)
    # user: Mapped[Optional["User"]] = relationship("User", back_populates="expenses")
    
    def __repr__(self) -> str:
        """String representation of the expense."""
        return f"<Expense(id={self.id}, amount={self.amount}, description='{self.description[:30]}')>"
    
    @property
    def formatted_amount(self) -> str:
        """Get formatted amount with currency symbol."""
        return f"${self.amount:.2f}"
    
    @property
    def tag_list(self) -> list[str]:
        """Get tags as a list."""
        if not self.tags:
            return []
        return [tag.strip() for tag in self.tags.split(",") if tag.strip()]
    
    def add_tag(self, tag: str) -> None:
        """Add a tag to the expense."""
        current_tags = self.tag_list
        if tag not in current_tags:
            current_tags.append(tag)
            self.tags = ", ".join(current_tags)
    
    def remove_tag(self, tag: str) -> None:
        """Remove a tag from the expense."""
        current_tags = self.tag_list
        if tag in current_tags:
            current_tags.remove(tag)
            self.tags = ", ".join(current_tags) if current_tags else None
