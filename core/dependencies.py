"""
FastAPI Dependencies
Dependency injection for FastAPI endpoints
"""

from typing import Annotated
from fastapi import Depends, HTTPException
import sys
from pathlib import Path

# Add the src directory to the path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from agents.company_discovery import CompanyDiscoveryAgent
from services.contact_discovery import ContactDiscoveryService
from agents.outreach_generator import OutreachGeneratorAgent
from core.services import get_service_container, ServiceContainer

def get_company_agent() -> CompanyDiscoveryAgent:
    """Dependency to get the company discovery agent"""
    container = get_service_container()
    if not container.is_initialized:
        raise HTTPException(
            status_code=503, 
            detail="Service not available - API key not configured"
        )
    return container.company_agent

def get_contact_service() -> ContactDiscoveryService:
    """Dependency to get the contact discovery service"""
    container = get_service_container()
    if not container.is_initialized:
        raise HTTPException(
            status_code=503, 
            detail="Service not available - API key not configured"
        )
    return container.contact_service

def get_outreach_agent() -> OutreachGeneratorAgent:
    """Dependency to get the outreach generator agent"""
    container = get_service_container()
    if not container.is_initialized:
        raise HTTPException(
            status_code=503, 
            detail="Service not available - API key not configured"
        )
    return container.outreach_agent

def get_service_status() -> dict:
    """Get service status for health checks"""
    container = get_service_container()
    
    if not container.is_initialized:
        return {
            "initialized": False,
            "api_key_configured": container.has_api_key,
            "services": {
                "company_agent": "not_initialized",
                "contact_service": "not_initialized", 
                "outreach_agent": "not_initialized"
            }
        }
    
    return {
        "initialized": True,
        "api_key_configured": container.has_api_key,
        "services": {
            "company_agent": "healthy",
            "contact_service": "healthy",
            "outreach_agent": "healthy"
        }
    }

# Type annotations for dependency injection
CompanyAgentDep = Annotated[CompanyDiscoveryAgent, Depends(get_company_agent)]
ContactServiceDep = Annotated[ContactDiscoveryService, Depends(get_contact_service)]
OutreachAgentDep = Annotated[OutreachGeneratorAgent, Depends(get_outreach_agent)]