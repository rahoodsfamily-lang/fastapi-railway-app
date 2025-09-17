"""
Hello Controller Module

This module contains the business logic for hello-related operations.
"""

from typing import Dict, Any
from datetime import datetime
from app.models.message import SimpleMessageResponse, MessageResponse, HealthCheckResponse


class HelloController:
    """
    Controller class for handling hello-related operations.
    
    This class encapsulates the business logic for hello endpoints,
    following the MVC pattern and OOP principles.
    """
    
    def __init__(self):
        """Initialize the HelloController."""
        self._default_message = "Hello World"
        self._service_name = "FastAPI MVC Service"
    
    def get_hello_message(self) -> Dict[str, str]:
        """
        Get the hello world message.
        
        Returns:
            Dict[str, str]: Dictionary containing the hello message
        """
        return {"message": self._default_message}
    
    def get_hello_response(self) -> SimpleMessageResponse:
        """
        Get the hello world message as a Pydantic model.
        
        Returns:
            SimpleMessageResponse: Response model with hello message
        """
        return SimpleMessageResponse(message=self._default_message)
    
    def get_detailed_hello(self) -> MessageResponse:
        """
        Get a detailed hello message with timestamp and status.
        
        Returns:
            MessageResponse: Detailed response model with message, timestamp, and status
        """
        return MessageResponse(
            message=self._default_message,
            timestamp=datetime.now(),
            status="success"
        )
    
    def get_custom_hello(self, name: str) -> Dict[str, str]:
        """
        Get a personalized hello message.
        
        Args:
            name: Name to include in the greeting
            
        Returns:
            Dict[str, str]: Dictionary containing personalized message
        """
        return {"message": f"Hello {name}!"}
    
    def get_health_status(self) -> HealthCheckResponse:
        """
        Get the health status of the service.
        
        Returns:
            HealthCheckResponse: Health check response model
        """
        return HealthCheckResponse(
            status="healthy",
            message=f"{self._service_name} is running",
            timestamp=datetime.now()
        )
    
    def process_message(self, message: str) -> Dict[str, Any]:
        """
        Process a custom message.
        
        Args:
            message: Message to process
            
        Returns:
            Dict[str, Any]: Processed message with metadata
        """
        return {
            "original_message": message,
            "processed_message": message.upper(),
            "character_count": len(message),
            "word_count": len(message.split()),
            "timestamp": datetime.now().isoformat()
        }


# Create a singleton instance of the controller
hello_controller = HelloController()
