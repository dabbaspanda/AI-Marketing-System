"""
Outreach and Prospect Endpoints
Email generation and prospect profiling
"""

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from datetime import datetime
import sys
from pathlib import Path

# Add the src directory to the path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from models import OutreachEmail, ProspectProfile
from agents.company_discovery import CompanyDiscoveryAgent
from services.contact_discovery import ContactDiscoveryService
from agents.outreach_generator import OutreachGeneratorAgent

router = APIRouter(prefix="", tags=["outreach"])

# Response models
class ProspectResponse(BaseModel):
    prospect_profile: ProspectProfile
    success: bool
    message: str

class OutreachResponse(BaseModel):
    email: OutreachEmail
    success: bool
    message: str

class OutreachRequest(BaseModel):
    company_id: str
    contact_id: str

# Dependencies
def get_services():
    """Get all required services"""
    from core.services import get_service_container
    container = get_service_container()
    
    if not container.is_initialized:
        raise HTTPException(
            status_code=503, 
            detail="Service not available - API key not configured"
        )
    
    return {
        "company_agent": container.company_agent,
        "contact_service": container.contact_service,
        "outreach_agent": container.outreach_agent
    }

@router.get("/companies/{company_id}/prospect", response_model=ProspectResponse)
async def generate_prospect_profile(company_id: str, services=Depends(get_services)):
    """Generate complete prospect profile for a specific company"""
    try:
        company_agent = services["company_agent"]
        contact_service = services["contact_service"]
        outreach_agent = services["outreach_agent"]
        
        # First get company analysis
        company_summaries = company_agent.discover_and_analyze_companies()
        
        # Find the requested company
        company_summary = None
        for summary in company_summaries:
            if summary.company.id == company_id:
                company_summary = summary
                break
        
        if not company_summary:
            raise HTTPException(status_code=404, detail=f"Company {company_id} not found")
        
        company = company_summary.company
        
        # Find primary contact
        primary_contact = contact_service.get_primary_contact(company)
        if not primary_contact:
            raise HTTPException(status_code=404, detail=f"No suitable contacts found for {company.name}")
        
        # Generate outreach email
        outreach_email = outreach_agent.generate_outreach_email(company, primary_contact, company_summary)
        
        # Create prospect profile
        prospect_profile = ProspectProfile(
            company=company,
            primary_contact=primary_contact,
            company_summary=company_summary,
            outreach_email=outreach_email
        )
        
        return ProspectResponse(
            prospect_profile=prospect_profile,
            success=True,
            message="Prospect profile generated successfully"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prospect generation failed: {str(e)}")

@router.get("/companies/{company_id}/outreach", response_model=OutreachResponse)
async def generate_outreach_email(company_id: str, services=Depends(get_services)):
    """Generate personalized outreach email for a specific company"""
    try:
        company_agent = services["company_agent"]
        contact_service = services["contact_service"]
        outreach_agent = services["outreach_agent"]
        
        # Get company analysis
        company_summaries = company_agent.discover_and_analyze_companies()
        
        # Find the requested company
        company_summary = None
        for summary in company_summaries:
            if summary.company.id == company_id:
                company_summary = summary
                break
        
        if not company_summary:
            raise HTTPException(status_code=404, detail=f"Company {company_id} not found")
        
        company = company_summary.company
        
        # Find primary contact
        primary_contact = contact_service.get_primary_contact(company)
        if not primary_contact:
            raise HTTPException(status_code=404, detail=f"No suitable contacts found for {company.name}")
        
        # Generate outreach email
        outreach_email = outreach_agent.generate_outreach_email(company, primary_contact, company_summary)
        
        return OutreachResponse(
            email=outreach_email,
            success=True,
            message="Outreach email generated successfully"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Outreach email generation failed: {str(e)}")

@router.post("/outreach/generate", response_model=OutreachResponse)
async def generate_outreach_email_advanced(request: OutreachRequest, services=Depends(get_services)):
    """Generate personalized outreach email for specific company and contact"""
    try:
        company_agent = services["company_agent"]
        contact_service = services["contact_service"]
        outreach_agent = services["outreach_agent"]
        
        # Get company analysis
        company_summaries = company_agent.discover_and_analyze_companies()
        
        # Find company
        company_summary = None
        for summary in company_summaries:
            if summary.company.id == request.company_id:
                company_summary = summary
                break
        
        if not company_summary:
            raise HTTPException(status_code=404, detail=f"Company {request.company_id} not found")
        
        # Find contact
        contacts = contact_service.find_decision_makers(company_summary.company)
        contact = None
        for c in contacts:
            if c.id == request.contact_id:
                contact = c
                break
        
        if not contact:
            raise HTTPException(status_code=404, detail=f"Contact {request.contact_id} not found")
        
        # Generate email
        outreach_email = outreach_agent.generate_outreach_email(
            company_summary.company, 
            contact, 
            company_summary
        )
        
        return OutreachResponse(
            email=outreach_email,
            success=True,
            message="Outreach email generated successfully"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Outreach email generation failed: {str(e)}")