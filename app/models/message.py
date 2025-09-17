"""
Message Model Module

This module defines the data models for message-related operations.
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class MessageResponse(BaseModel):
    """
    Response model for message endpoints.
    
    Attributes:
        message: The message content
        timestamp: Optional timestamp of the message
        status: Optional status code
    """
    
    message: str = Field(..., description="The message content")
    timestamp: Optional[datetime] = Field(default=None, description="Message timestamp")
    status: Optional[str] = Field(default="success", description="Response status")
    
    class Config:
        """Pydantic model configuration"""
        json_schema_extra = {
            "example": {
                "message": "Hello World",
                "timestamp": "2024-01-01T12:00:00",
                "status": "success"
            }
        }


class SimpleMessageResponse(BaseModel):
    """
    Simple response model for basic message endpoints.
    
    Attributes:
        message: The message content
    """
    
    message: str = Field(..., description="The message content")
    
    class Config:
        """Pydantic model configuration"""
        json_schema_extra = {
            "example": {
                "message": "Hello World"
            }
        }


class HealthCheckResponse(BaseModel):
    """
    Response model for health check endpoint.
    
    Attributes:
        status: Health status
        message: Status message
        timestamp: Current timestamp
    """
    
    status: str = Field(default="healthy", description="Health status")
    message: str = Field(default="Service is running", description="Status message")
    timestamp: datetime = Field(default_factory=datetime.now, description="Current timestamp")
    
    class Config:
        """Pydantic model configuration"""
        json_schema_extra = {
            "example": {
                "status": "healthy",
                "message": "Service is running",
                "timestamp": "2024-01-01T12:00:00"
            }
        }
