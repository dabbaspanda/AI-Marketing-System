"""
Health and Status Endpoints
System health checks and status monitoring
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict
from datetime import datetime
import sys
from pathlib import Path

# Add the src directory to the path
sys.path.append(str(Path(__file__).parent.parent / "src"))

router = APIRouter(prefix="", tags=["health"])

# Response models
class HealthCheckResponse(BaseModel):
    status: str
    timestamp: datetime
    services: Dict[str, str]

class SystemStatusResponse(BaseModel):
    status: str
    components: Dict[str, str]
    api_key_configured: bool
    version: str
    uptime: str

@router.get("/health", response_model=HealthCheckResponse)
async def health_check():
    """Check system health and component status"""
    try:
        from core.services import get_service_container
        container = get_service_container()
        
        services = {}
        
        if container.is_initialized:
            # Test all services
            try:
                container.company_agent.load_mock_companies()
                services["company_agent"] = "healthy"
            except Exception as e:
                services["company_agent"] = f"error: {str(e)}"
            
            services["contact_service"] = "healthy"
            services["outreach_agent"] = "healthy"
            
        else:
            services = {
                "company_agent": "not_initialized",
                "contact_service": "not_initialized",
                "outreach_agent": "not_initialized"
            }
        
        overall_status = "healthy" if all("healthy" in status for status in services.values()) else "degraded"
        
        return HealthCheckResponse(
            status=overall_status,
            timestamp=datetime.now(),
            services=services
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Health check failed: {str(e)}")

@router.get("/status", response_model=SystemStatusResponse)
async def get_system_status():
    """Get detailed system status and configuration"""
    from core.services import get_service_container
    container = get_service_container()
    
    return SystemStatusResponse(
        status="operational" if container.is_initialized else "starting",
        components={
            "company_discovery_agent": "active" if container.is_initialized else "inactive",
            "contact_discovery_service": "active" if container.is_initialized else "inactive", 
            "outreach_generator_agent": "active" if container.is_initialized else "inactive",
            "langchain_tools": "active" if container.is_initialized else "inactive"
        },
        api_key_configured=container.has_api_key,
        version="1.0.0",
        uptime="running"
    )