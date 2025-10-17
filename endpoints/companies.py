"""
Company Analysis Endpoints
Company discovery, analysis, and qualification
"""

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import List
from datetime import datetime
import sys
from pathlib import Path

# Add the src directory to the path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from models import Company, CompanySummary
from agents.company_discovery import CompanyDiscoveryAgent

router = APIRouter(prefix="/companies", tags=["companies"])

# Response models
class CompanyAnalysisResponse(BaseModel):
    companies: List[CompanySummary]
    total_analyzed: int
    average_qualification_score: float
    timestamp: datetime

class CompanyListResponse(BaseModel):
    companies: List[Company]
    total_count: int

# Dependency to get company agent
def get_company_agent() -> CompanyDiscoveryAgent:
    """Get company agent with proper error handling"""
    from core.services import get_service_container
    container = get_service_container()
    
    if not container.is_initialized:
        raise HTTPException(
            status_code=503, 
            detail="Service not available - API key not configured"
        )
    
    return container.company_agent

@router.get("", response_model=CompanyListResponse)
async def get_companies(company_agent: CompanyDiscoveryAgent = Depends(get_company_agent)):
    """Get list of all available companies for analysis"""
    try:
        companies = company_agent.load_mock_companies()
        return CompanyListResponse(
            companies=companies,
            total_count=len(companies)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to load companies: {str(e)}")

@router.get("/analyze", response_model=CompanyAnalysisResponse)
async def analyze_companies(company_agent: CompanyDiscoveryAgent = Depends(get_company_agent)):
    """Analyze all companies and generate qualification scores using AI"""
    try:
        print("🔍 Starting company analysis...")
        company_summaries = company_agent.discover_and_analyze_companies()
        
        avg_score = sum(s.company.qualification_score or 0 for s in company_summaries) / len(company_summaries)
        
        return CompanyAnalysisResponse(
            companies=company_summaries,
            total_analyzed=len(company_summaries),
            average_qualification_score=avg_score,
            timestamp=datetime.now()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Company analysis failed: {str(e)}")

@router.get("/{company_id}")
async def get_company(company_id: str, company_agent: CompanyDiscoveryAgent = Depends(get_company_agent)):
    """Get details for a specific company"""
    try:
        companies = company_agent.load_mock_companies()
        
        company = None
        for c in companies:
            if c.id == company_id:
                company = c
                break
        
        if not company:
            raise HTTPException(status_code=404, detail=f"Company {company_id} not found")
        
        return company
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get company: {str(e)}")

@router.get("/{company_id}/analyze")
async def analyze_single_company(company_id: str, company_agent: CompanyDiscoveryAgent = Depends(get_company_agent)):
    """Analyze a specific company and generate qualification score"""
    try:
        companies = company_agent.load_mock_companies()
        
        company = None
        for c in companies:
            if c.id == company_id:
                company = c
                break
        
        if not company:
            raise HTTPException(status_code=404, detail=f"Company {company_id} not found")
        
        # Analyze the specific company
        company_summary = company_agent.analyze_company(company)
        
        return {
            "company_summary": company_summary,
            "analysis_timestamp": datetime.now(),
            "success": True
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Company analysis failed: {str(e)}")