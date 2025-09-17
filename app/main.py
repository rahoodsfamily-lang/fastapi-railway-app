"""
Main Application Module

This is the entry point of the FastAPI application.
It configures and initializes the application with all necessary components.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from typing import Dict

from app.core.config import settings
from app.routers.hello_router import router as hello_router
from app.routers.health_router import router as health_router


class Application:
    """
    Main application class that encapsulates the FastAPI app configuration.
    
    This class follows OOP principles to manage the application lifecycle
    and configuration.
    """
    
    def __init__(self):
        """Initialize the Application with FastAPI instance and configurations."""
        self.app = self._create_app()
        self._configure_middleware()
        self._include_routers()
        self._add_root_endpoint()
    
    def _create_app(self) -> FastAPI:
        """
        Create and configure the FastAPI application instance.
        
        Returns:
            FastAPI: Configured FastAPI application
        """
        return FastAPI(
            title=settings.app_name,
            version=settings.app_version,
            debug=settings.debug,
            docs_url=settings.docs_url,
            redoc_url=settings.redoc_url,
            openapi_url=settings.openapi_url,
            description="A clean, modular FastAPI application following MVC pattern",
            contact={
                "name": "API Support",
                "email": "support@example.com"
            },
            license_info={
                "name": "MIT",
                "url": "https://opensource.org/licenses/MIT"
            }
        )
    
    def _configure_middleware(self):
        """Configure application middleware."""
        # CORS middleware
        self.app.add_middleware(
            CORSMiddleware,
            allow_origins=settings.cors_origins,
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )
    
    def _include_routers(self):
        """Include all application routers."""
        self.app.include_router(
            hello_router,
            prefix=settings.api_prefix
        )
        # Health check router (no prefix needed)
        self.app.include_router(health_router)
    
    def _add_root_endpoint(self):
        """Add root endpoint for API information."""
        
        @self.app.get(
            "/",
            response_model=Dict[str, str],
            summary="Root Endpoint",
            description="Get API information",
            tags=["Root"]
        )
        async def root() -> Dict[str, str]:
            """
            Root endpoint that provides API information.
            
            Returns:
                Dict containing API information
            """
            return {
                "name": settings.app_name,
                "version": settings.app_version,
                "status": "running",
                "environment": settings.environment,
                "docs": f"http://localhost:{settings.port}{settings.docs_url}",
                "health": f"http://localhost:{settings.port}/health"
            }
    
    def get_app(self) -> FastAPI:
        """
        Get the configured FastAPI application instance.
        
        Returns:
            FastAPI: The configured application
        """
        return self.app


# Create application instance
application = Application()
app = application.get_app()


# Event handlers
@app.on_event("startup")
async def startup_event():
    """Handle application startup events."""
    print(f"🚀 {settings.app_name} v{settings.app_version} is starting...")
    print(f"📝 Documentation available at: http://localhost:{settings.port}{settings.docs_url}")
    print(f"🔍 Health check available at: http://localhost:{settings.port}/health")


@app.on_event("shutdown")
async def shutdown_event():
    """Handle application shutdown events."""
    print(f"👋 {settings.app_name} is shutting down...")


# Exception handlers
@app.exception_handler(404)
async def not_found_handler(request, exc):
    """Handle 404 errors."""
    return JSONResponse(
        status_code=404,
        content={"detail": "Resource not found", "path": str(request.url)}
    )


@app.exception_handler(500)
async def internal_error_handler(request, exc):
    """Handle 500 errors."""
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error", "message": "An unexpected error occurred"}
    )


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
        log_level="info" if settings.debug else "warning"
    )
