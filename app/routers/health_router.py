"""
Health Check Router

Provides health check endpoints for monitoring application status
and dependencies.
"""

from fastapi import APIRouter, status
from fastapi.responses import JSONResponse
from typing import Dict, Any
import os
from datetime import datetime

router = APIRouter(
    prefix="/health",
    tags=["health"],
    responses={
        200: {"description": "Service is healthy"},
        503: {"description": "Service is unhealthy"}
    }
)


@router.get("")
async def health_check() -> Dict[str, Any]:
    """
    Basic health check endpoint.
    
    Returns:
        Dict containing health status and basic information
    """
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "environment": os.getenv("RAILWAY_ENVIRONMENT", "development"),
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "service": "fastapi-railway-app"
    }


@router.get("/ready")
async def readiness_check() -> Dict[str, Any]:
    """
    Readiness check endpoint for Kubernetes-style health checks.
    
    Checks if the application is ready to receive traffic.
    
    Returns:
        Dict containing readiness status
    """
    # Add checks for database, cache, etc. here
    checks = {
        "database": "ok",  # Add actual database check
        "cache": "ok",     # Add actual cache check if using Redis
        "api": "ok"
    }
    
    all_healthy = all(status == "ok" for status in checks.values())
    
    response = {
        "ready": all_healthy,
        "checks": checks,
        "timestamp": datetime.utcnow().isoformat()
    }
    
    if not all_healthy:
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content=response
        )
    
    return response


@router.get("/live")
async def liveness_check() -> Dict[str, str]:
    """
    Liveness check endpoint for Kubernetes-style health checks.
    
    Simple check to verify the application is running.
    
    Returns:
        Dict containing liveness status
    """
    return {
        "status": "alive",
        "timestamp": datetime.utcnow().isoformat()
    }
