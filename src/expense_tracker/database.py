"""
Database configuration and session management.
"""

from typing import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from .config.settings import get_settings
from .models.base import Base

settings = get_settings()

# Create SQLAlchemy engine
engine = create_engine(
    settings.database_url,
    echo=settings.debug,  # Log SQL queries in debug mode
    pool_pre_ping=True,   # Verify connections before use
    pool_recycle=300,     # Recycle connections every 5 minutes
)

# Create SessionLocal class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_database_session() -> Generator[Session, None, None]:
    """
    Dependency to get database session.
    
    This function will be used with FastAPI's dependency injection
    to provide database sessions to route handlers.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_database_tables() -> None:
    """Create all database tables."""
    Base.metadata.create_all(bind=engine)


def drop_database_tables() -> None:
    """Drop all database tables. Use with caution!"""
    Base.metadata.drop_all(bind=engine)


def init_database() -> None:
    """Initialize database with tables and default data."""
    create_database_tables()
    
    # Create default categories
    db = SessionLocal()
    try:
        from .models.category import Category
        
        # Check if categories already exist
        existing_categories = db.query(Category).count()
        if existing_categories > 0:
            print("Database already initialized with categories.")
            return
        
        # Default categories with colors and icons
        default_categories = [
            {"name": "Food & Dining", "description": "Restaurants, groceries, and food delivery", 
             "color": "#FF6384", "icon": "🍽️"},
            {"name": "Transportation", "description": "Gas, public transport, parking, rideshare", 
             "color": "#36A2EB", "icon": "🚗"},
            {"name": "Entertainment", "description": "Movies, concerts, games, subscriptions", 
             "color": "#FFCE56", "icon": "🎬"},
            {"name": "Bills & Utilities", "description": "Rent, electricity, internet, phone", 
             "color": "#4BC0C0", "icon": "📄"},
            {"name": "Shopping", "description": "Clothes, electronics, general purchases", 
             "color": "#9966FF", "icon": "🛍️"},
            {"name": "Health & Fitness", "description": "Medical, pharmacy, gym, wellness", 
             "color": "#FF9F40", "icon": "💊"},
            {"name": "Education", "description": "Books, courses, training, subscriptions", 
             "color": "#FF6B6B", "icon": "📚"},
            {"name": "Travel", "description": "Hotels, flights, vacation expenses", 
             "color": "#4ECDC4", "icon": "✈️"},
            {"name": "Personal Care", "description": "Haircuts, cosmetics, personal items", 
             "color": "#45B7D1", "icon": "💄"},
            {"name": "Miscellaneous", "description": "Other expenses that don't fit elsewhere", 
             "color": "#96CEB4", "icon": "📦"},
        ]
        
        # Create category objects
        categories = []
        for cat_data in default_categories:
            category = Category(**cat_data)
            categories.append(category)
        
        # Add to database
        db.add_all(categories)
        db.commit()
        
        print(f"Created {len(categories)} default categories.")
        
    except Exception as e:
        print(f"Error initializing database: {e}")
        db.rollback()
    finally:
        db.close()
