"""
Hello Router Module

This module defines the API routes for hello-related endpoints.
"""

from fastapi import APIRouter, Query, Path, HTTPException
from typing import Dict, Any, Optional
from app.controllers.hello_controller import hello_controller
from app.models.message import SimpleMessageResponse, MessageResponse, HealthCheckResponse


class HelloRouter:
    """
    Router class for hello-related endpoints.
    
    This class encapsulates all routing logic for hello operations,
    following the MVC pattern.
    """
    
    def __init__(self):
        """Initialize the HelloRouter with an APIRouter instance."""
        self.router = APIRouter(
            prefix="",
            tags=["Hello"],
            responses={
                404: {"description": "Not found"},
                500: {"description": "Internal server error"}
            }
        )
        self._setup_routes()
    
    def _setup_routes(self):
        """Set up all routes for the hello endpoints."""
        
        @self.router.get(
            "/hello",
            response_model=Dict[str, str],
            summary="Get Hello Message",
            description="Returns a simple hello world message",
            response_description="Hello world message"
        )
        async def get_hello() -> Dict[str, str]:
            """
            Get hello world message.
            
            Returns:
                Dict containing the hello world message
            """
            return hello_controller.get_hello_message()
        
        @self.router.get(
            "/hello/detailed",
            response_model=MessageResponse,
            summary="Get Detailed Hello Message",
            description="Returns a detailed hello message with timestamp and status"
        )
        async def get_detailed_hello() -> MessageResponse:
            """
            Get detailed hello message with metadata.
            
            Returns:
                MessageResponse with detailed information
            """
            return hello_controller.get_detailed_hello()
        
        @self.router.get(
            "/hello/{name}",
            response_model=Dict[str, str],
            summary="Get Personalized Hello",
            description="Returns a personalized hello message"
        )
        async def get_personalized_hello(
            name: str = Path(..., description="Name for personalized greeting", min_length=1, max_length=50)
        ) -> Dict[str, str]:
            """
            Get personalized hello message.
            
            Args:
                name: Name to include in the greeting
                
            Returns:
                Dict containing personalized message
            """
            if not name.strip():
                raise HTTPException(status_code=400, detail="Name cannot be empty")
            return hello_controller.get_custom_hello(name.strip())
        
        @self.router.post(
            "/hello/process",
            response_model=Dict[str, Any],
            summary="Process Message",
            description="Process a custom message and return metadata"
        )
        async def process_message(
            message: str = Query(..., description="Message to process", min_length=1, max_length=500)
        ) -> Dict[str, Any]:
            """
            Process a custom message.
            
            Args:
                message: Message to process
                
            Returns:
                Dict containing processed message and metadata
            """
            return hello_controller.process_message(message)
        
        @self.router.get(
            "/health",
            response_model=HealthCheckResponse,
            summary="Health Check",
            description="Check the health status of the service"
        )
        async def health_check() -> HealthCheckResponse:
            """
            Perform health check.
            
            Returns:
                HealthCheckResponse with service status
            """
            return hello_controller.get_health_status()
    
    def get_router(self) -> APIRouter:
        """
        Get the configured APIRouter instance.
        
        Returns:
            APIRouter: Configured router with all endpoints
        """
        return self.router


# Create router instance
hello_router = HelloRouter()
router = hello_router.get_router()
