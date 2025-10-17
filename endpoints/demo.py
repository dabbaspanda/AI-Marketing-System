"""
Demo Endpoints
Complete workflow demonstrations
"""

from fastapi import APIRouter, HTTPException, Depends
from datetime import datetime
import sys
from pathlib import Path

# Add the src directory to the path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from models import ProspectProfile

router = APIRouter(prefix="/demo", tags=["demo"])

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

@router.get("/complete")
async def run_complete_demo(services=Depends(get_services)):
    """Run the complete demo workflow for all companies"""
    try:
        company_agent = services["company_agent"]
        contact_service = services["contact_service"]
        outreach_agent = services["outreach_agent"]
        
        # Step 1: Analyze companies
        print("🔍 Step 1: Analyzing companies...")
        company_summaries = company_agent.discover_and_analyze_companies()
        
        # Step 2: Process prospects
        print("👥 Step 2: Processing prospects...")
        prospect_profiles = []
        
        for summary in company_summaries:
            company = summary.company
            
            # Find primary contact
            primary_contact = contact_service.get_primary_contact(company)
            if not primary_contact:
                continue
            
            # Generate outreach email
            outreach_email = outreach_agent.generate_outreach_email(company, primary_contact, summary)
            
            # Create prospect profile
            prospect_profile = ProspectProfile(
                company=company,
                primary_contact=primary_contact, 
                company_summary=summary,
                outreach_email=outreach_email
            )
            prospect_profiles.append(prospect_profile)
        
        # Return comprehensive results
        return {
            "success": True,
            "message": f"Complete demo workflow executed successfully",
            "results": {
                "companies_analyzed": len(company_summaries),
                "prospects_generated": len(prospect_profiles),
                "average_qualification_score": sum(s.company.qualification_score or 0 for s in company_summaries) / len(company_summaries),
                "top_prospect": {
                    "company": prospect_profiles[0].company.name if prospect_profiles else None,
                    "contact": prospect_profiles[0].primary_contact.name if prospect_profiles else None,
                    "qualification_score": prospect_profiles[0].company.qualification_score if prospect_profiles else None
                },
                "prospect_profiles": prospect_profiles
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Demo execution failed: {str(e)}")