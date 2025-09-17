"""
Application Configuration Module

This module handles all application settings and configurations.
"""

from typing import Optional
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """
    Application settings class using Pydantic BaseSettings.
    
    Attributes:
        app_name: Name of the application
        app_version: Version of the application
        debug: Debug mode flag
        api_prefix: API route prefix
        cors_origins: List of allowed CORS origins
        environment: Current environment (development, staging, production)
    """
    
    app_name: str = "FastAPI MVC Application"
    app_version: str = "1.0.0"
    debug: bool = True
    api_prefix: str = ""
    cors_origins: list = ["*"]
    environment: str = "development"
    
    # Server configuration
    host: str = "0.0.0.0"
    port: int = 8000
    
    # API documentation
    docs_url: str = "/docs"
    redoc_url: str = "/redoc"
    openapi_url: str = "/openapi.json"
    
    class Config:
        """Pydantic configuration"""
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    """
    Get cached application settings.
    
    Returns:
        Settings: Application settings instance
    """
    return Settings()


# Create a global settings instance
settings = get_settings()
