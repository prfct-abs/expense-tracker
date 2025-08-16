"""
Application settings and configuration using Pydantic Settings.
"""

from functools import lru_cache
from typing import List

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")
    
    # Database
    database_url: str = Field(default="sqlite:///./expense_tracker.db", description="Database URL")
    
    # Security
    secret_key: str = Field(description="Secret key for JWT tokens")
    debug: bool = Field(default=False, description="Enable debug mode")
    
    # CORS
    cors_origins: List[str] = Field(
        default=["http://localhost:3000", "http://localhost:8000", "http://127.0.0.1:8000"],
        description="Allowed CORS origins"
    )
    
    # Application
    app_name: str = Field(default="Mini Expense Tracker", description="Application name")
    app_version: str = Field(default="0.1.0", description="Application version")
    timezone: str = Field(default="UTC", description="Default timezone")
    
    # File Upload
    max_file_size_mb: int = Field(default=10, description="Maximum file size in MB")
    allowed_file_types: List[str] = Field(
        default=["csv", "xlsx"], description="Allowed file types for upload"
    )
    
    # Analytics
    default_currency: str = Field(default="USD", description="Default currency")
    chart_colors: List[str] = Field(
        default=[
            "#FF6384", "#36A2EB", "#FFCE56", "#4BC0C0", 
            "#9966FF", "#FF9F40", "#FF6B6B", "#4ECDC4"
        ],
        description="Default colors for charts"
    )
    
    # Logging
    log_level: str = Field(default="INFO", description="Logging level")
    
    # Development
    reload: bool = Field(default=True, description="Enable auto-reload in development")


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
