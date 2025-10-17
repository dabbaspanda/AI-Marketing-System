"""
Service Container and Dependency Management
Centralized service initialization and dependency injection
"""

import os
from typing import Optional
from functools import lru_cache
import sys
from pathlib import Path

# Add the src directory to the path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from agents.company_discovery import CompanyDiscoveryAgent
from services.contact_discovery import ContactDiscoveryService
from agents.outreach_generator import OutreachGeneratorAgent

class ServiceContainer:
    """Centralized service container for dependency injection"""
    
    def __init__(self):
        self._company_agent: Optional[CompanyDiscoveryAgent] = None
        self._contact_service: Optional[ContactDiscoveryService] = None
        self._outreach_agent: Optional[OutreachGeneratorAgent] = None
        self._google_api_key: Optional[str] = None
        self._initialized = False
    
    def initialize(self, google_api_key: Optional[str] = None):
        """Initialize all services with the provided API key"""
        self._google_api_key = google_api_key or os.getenv("GOOGLE_API_KEY")
        
        if not self._google_api_key:
            raise ValueError("GOOGLE_API_KEY is required but not found in environment variables")
        
        # Initialize services
        self._company_agent = CompanyDiscoveryAgent(self._google_api_key)
        self._contact_service = ContactDiscoveryService()
        self._outreach_agent = OutreachGeneratorAgent(self._google_api_key)
        
        self._initialized = True
    
    def _ensure_initialized(self):
        """Ensure services are initialized"""
        if not self._initialized:
            raise RuntimeError("ServiceContainer not initialized. Call initialize() first.")
    
    @property
    def company_agent(self) -> CompanyDiscoveryAgent:
        """Get the company discovery agent"""
        self._ensure_initialized()
        return self._company_agent
    
    @property
    def contact_service(self) -> ContactDiscoveryService:
        """Get the contact discovery service"""
        self._ensure_initialized()
        return self._contact_service
    
    @property
    def outreach_agent(self) -> OutreachGeneratorAgent:
        """Get the outreach generator agent"""
        self._ensure_initialized()
        return self._outreach_agent
    
    @property
    def is_initialized(self) -> bool:
        """Check if the container is initialized"""
        return self._initialized
    
    @property
    def has_api_key(self) -> bool:
        """Check if API key is configured"""
        return bool(self._google_api_key)

# Global service container instance
_service_container = ServiceContainer()

@lru_cache()
def get_service_container() -> ServiceContainer:
    """Get the global service container instance"""
    return _service_container

def initialize_services(google_api_key: Optional[str] = None):
    """Initialize all services"""
    container = get_service_container()
    container.initialize(google_api_key)
    return container