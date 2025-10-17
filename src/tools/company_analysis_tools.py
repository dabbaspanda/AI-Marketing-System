"""
LangChain tools for company analysis and qualification
"""
import json
from typing import List, Dict, Any, Optional
from pathlib import Path

from langchain.tools import BaseTool
from pydantic import BaseModel, Field
from langchain.callbacks.manager import CallbackManagerForToolRun

from models import Company


class CompanyDataLoaderInput(BaseModel):
    """Input for company data loader tool"""
    pass


class CompanyQualificationInput(BaseModel):
    """Input for company qualification tool"""
    company_name: str = Field(description="Name of the company to qualify")
    industry: str = Field(description="Company's industry")
    size: str = Field(description="Company size (employee count)")
    pain_points: List[str] = Field(description="List of company's pain points")
    business_priorities: List[str] = Field(description="List of business priorities")


class IndustryAnalysisInput(BaseModel):
    """Input for industry analysis tool"""
    industry: str = Field(description="Industry to analyze for Lucidya fit")
    company_size: str = Field(description="Company size category")


class CompanyDataLoaderTool(BaseTool):
    """Tool to load company data from mock dataset"""
    name: str = "company_data_loader"
    description: str = "Load company data from the mock dataset for analysis"
    args_schema: type = CompanyDataLoaderInput

    def _run(
        self,
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        """Load company data from JSON file"""
        try:
            data_path = Path(__file__).parent.parent.parent / "data" / "mock_companies.json"
            
            with open(data_path, 'r') as f:
                companies_data = json.load(f)
            
            companies_summary = []
            for company_data in companies_data:
                summary = {
                    "name": company_data["name"],
                    "industry": company_data["industry"],
                    "size": company_data["size"],
                    "revenue": company_data["revenue"],
                    "pain_points": company_data["pain_points"][:2],  # Top 2 pain points
                    "priorities": company_data["business_priorities"][:2]  # Top 2 priorities
                }
                companies_summary.append(summary)
            
            return json.dumps(companies_summary, indent=2)
            
        except Exception as e:
            return f"Error loading company data: {str(e)}"

    async def _arun(
        self,
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        """Async version of the tool"""
        return self._run(run_manager=run_manager)


class CompanyQualificationTool(BaseTool):
    """Tool to calculate company qualification score for Lucidya"""
    name: str = "company_qualification_calculator"
    description: str = "Calculate how well a company fits Lucidya's ideal customer profile (0-100 score)"
    args_schema: type = CompanyQualificationInput

    def _run(
        self,
        company_name: str,
        industry: str,
        size: str,
        pain_points: List[str],
        business_priorities: List[str],
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        """Calculate qualification score based on company attributes"""
        score = 0.0
        reasoning = []
        
        # Industry fit scoring
        high_fit_industries = ["retail", "technology", "healthcare", "financial", "e-commerce", "saas"]
        medium_fit_industries = ["manufacturing", "education", "media", "telecommunications"]
        
        industry_lower = industry.lower()
        industry_score = 0
        
        for high_industry in high_fit_industries:
            if high_industry in industry_lower:
                industry_score = 25
                reasoning.append(f"High industry fit: {industry} is ideal for Lucidya's solutions")
                break
        else:
            for medium_industry in medium_fit_industries:
                if medium_industry in industry_lower:
                    industry_score = 15
                    reasoning.append(f"Medium industry fit: {industry} has potential for Lucidya")
                    break
            else:
                industry_score = 10
                reasoning.append(f"Lower industry fit: {industry} requires custom approach")
        
        score += industry_score
        
        # Size fit scoring (Lucidya targets mid-market)
        size_score = 0
        if any(size_range in size for size_range in ["200-500", "500-1000", "1000-2500"]):
            size_score = 25
            reasoning.append(f"Perfect size fit: {size} employees is Lucidya's sweet spot")
        elif any(size_range in size for size_range in ["50-200", "2500+"]):
            size_score = 15
            reasoning.append(f"Good size fit: {size} employees can benefit from Lucidya")
        else:
            size_score = 5
            reasoning.append(f"Size consideration: {size} may need tailored approach")
        
        score += size_score
        
        # Pain point alignment
        lucidya_keywords = [
            "customer experience", "sentiment", "analytics", "churn", "satisfaction", 
            "feedback", "social", "reputation", "customer intelligence", "brand monitoring"
        ]
        
        pain_point_score = 0
        matching_pain_points = []
        
        for pain_point in pain_points:
            pain_lower = pain_point.lower()
            for keyword in lucidya_keywords:
                if keyword in pain_lower:
                    pain_point_score += 10
                    matching_pain_points.append(pain_point)
                    break
        
        pain_point_score = min(pain_point_score, 30)  # Cap at 30
        score += pain_point_score
        
        if matching_pain_points:
            reasoning.append(f"Strong pain point alignment: {', '.join(matching_pain_points)}")
        else:
            reasoning.append("Limited pain point alignment with Lucidya's core solutions")
        
        # Business priority alignment
        priority_score = 0
        matching_priorities = []
        
        for priority in business_priorities:
            priority_lower = priority.lower()
            for keyword in lucidya_keywords:
                if keyword in priority_lower:
                    priority_score += 10
                    matching_priorities.append(priority)
                    break
        
        priority_score = min(priority_score, 20)  # Cap at 20
        score += priority_score
        
        if matching_priorities:
            reasoning.append(f"Business priority alignment: {', '.join(matching_priorities)}")
        
        # Final score
        final_score = min(score, 100)
        
        # Determine qualification level
        if final_score >= 80:
            qualification = "HIGH - Excellent fit for Lucidya"
        elif final_score >= 60:
            qualification = "MEDIUM - Good potential with proper positioning"
        elif final_score >= 40:
            qualification = "LOW - Requires custom approach and education"
        else:
            qualification = "VERY LOW - Not recommended for immediate outreach"
        
        result = {
            "company": company_name,
            "qualification_score": final_score,
            "qualification_level": qualification,
            "reasoning": reasoning,
            "recommendation": self._get_recommendation(final_score, industry, matching_pain_points)
        }
        
        return json.dumps(result, indent=2)

    def _get_recommendation(self, score: float, industry: str, pain_points: List[str]) -> str:
        """Get recommendation based on qualification score"""
        if score >= 80:
            return f"Immediate outreach recommended. Focus on {industry}-specific use cases and ROI."
        elif score >= 60:
            return f"Qualified prospect. Lead with pain point solutions: {', '.join(pain_points[:2])}"
        elif score >= 40:
            return "Nurture prospect. Focus on education about customer intelligence benefits."
        else:
            return "Low priority. Consider for future marketing campaigns only."

    async def _arun(
        self,
        company_name: str,
        industry: str,
        size: str,
        pain_points: List[str],
        business_priorities: List[str],
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        """Async version of the tool"""
        return self._run(company_name, industry, size, pain_points, business_priorities, run_manager)


class IndustryAnalysisTool(BaseTool):
    """Tool to analyze industry fit for Lucidya solutions"""
    name: str = "industry_analyzer"
    description: str = "Analyze how well a specific industry fits with Lucidya's customer intelligence platform"
    args_schema: type = IndustryAnalysisInput

    def _run(
        self,
        industry: str,
        company_size: str,
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        """Analyze industry fit and provide specific insights"""
        
        industry_insights = {
            "retail": {
                "fit_score": 95,
                "key_challenges": ["Customer churn", "Brand reputation", "Omnichannel experience"],
                "lucidya_solutions": ["Social listening for brand mentions", "Customer sentiment analysis", "Churn prediction"],
                "success_metrics": ["Reduced churn rate", "Improved NPS", "Faster issue resolution"]
            },
            "technology": {
                "fit_score": 90,
                "key_challenges": ["Product adoption", "User feedback analysis", "Competitive intelligence"],
                "lucidya_solutions": ["User feedback aggregation", "Feature sentiment tracking", "Competitor monitoring"],
                "success_metrics": ["Higher product adoption", "Better feature prioritization", "Market positioning"]
            },
            "healthcare": {
                "fit_score": 85,
                "key_challenges": ["Patient satisfaction", "Service quality", "Reputation management"],
                "lucidya_solutions": ["Patient feedback analysis", "Service quality monitoring", "Crisis detection"],
                "success_metrics": ["Improved patient scores", "Service optimization", "Risk mitigation"]
            },
            "financial": {
                "fit_score": 88,
                "key_challenges": ["Customer trust", "Regulatory compliance", "Service quality"],
                "lucidya_solutions": ["Brand monitoring", "Compliance sentiment tracking", "Customer experience analytics"],
                "success_metrics": ["Trust score improvement", "Compliance efficiency", "Service excellence"]
            },
            "e-commerce": {
                "fit_score": 92,
                "key_challenges": ["Customer reviews", "Brand perception", "Purchase journey optimization"],
                "lucidya_solutions": ["Review sentiment analysis", "Brand health monitoring", "Journey analytics"],
                "success_metrics": ["Review score improvement", "Brand sentiment lift", "Conversion optimization"]
            }
        }
        
        # Find best match for industry
        industry_lower = industry.lower()
        best_match = None
        
        for key, data in industry_insights.items():
            if key in industry_lower:
                best_match = key
                break
        
        if best_match:
            insights = industry_insights[best_match]
            
            # Adjust fit score based on company size
            size_multiplier = 1.0
            if "200-500" in company_size or "500-1000" in company_size:
                size_multiplier = 1.0  # Perfect fit
            elif "50-200" in company_size or "1000-2500" in company_size:
                size_multiplier = 0.9  # Good fit
            else:
                size_multiplier = 0.8  # Moderate fit
            
            adjusted_score = insights["fit_score"] * size_multiplier
            
            result = {
                "industry": industry,
                "company_size": company_size,
                "fit_score": round(adjusted_score, 1),
                "analysis": {
                    "primary_challenges": insights["key_challenges"],
                    "recommended_solutions": insights["lucidya_solutions"],
                    "success_metrics": insights["success_metrics"]
                },
                "approach_strategy": self._get_approach_strategy(best_match, company_size),
                "roi_focus": self._get_roi_focus(best_match)
            }
        else:
            # Generic analysis for unknown industries
            result = {
                "industry": industry,
                "company_size": company_size,
                "fit_score": 65.0,
                "analysis": {
                    "primary_challenges": ["Customer experience optimization", "Data-driven insights", "Competitive intelligence"],
                    "recommended_solutions": ["Customer intelligence platform", "Multi-channel analytics", "Sentiment monitoring"],
                    "success_metrics": ["Improved customer satisfaction", "Better decision making", "Enhanced competitiveness"]
                },
                "approach_strategy": "Focus on customer intelligence and analytics capabilities",
                "roi_focus": "Operational efficiency and customer satisfaction improvements"
            }
        
        return json.dumps(result, indent=2)

    def _get_approach_strategy(self, industry: str, size: str) -> str:
        """Get industry-specific approach strategy"""
        strategies = {
            "retail": "Lead with omnichannel customer experience and brand reputation use cases",
            "technology": "Focus on product analytics and user feedback intelligence",
            "healthcare": "Emphasize patient experience and service quality monitoring",
            "financial": "Highlight compliance, trust, and customer experience solutions",
            "e-commerce": "Demonstrate review management and purchase journey optimization"
        }
        
        base_strategy = strategies.get(industry, "Focus on customer intelligence and operational insights")
        
        if "50-200" in size:
            return f"{base_strategy}. Emphasize easy implementation and quick wins."
        elif "2500+" in size:
            return f"{base_strategy}. Highlight enterprise-scale capabilities and integration options."
        else:
            return f"{base_strategy}. Focus on scalable solutions and ROI."

    def _get_roi_focus(self, industry: str) -> str:
        """Get industry-specific ROI focus areas"""
        roi_areas = {
            "retail": "Reduced churn costs, increased customer lifetime value, crisis prevention savings",
            "technology": "Faster feature development, improved user adoption, competitive advantage",
            "healthcare": "Higher patient satisfaction scores, reduced complaints, improved outcomes",
            "financial": "Enhanced trust metrics, compliance efficiency, customer retention",
            "e-commerce": "Higher conversion rates, improved review scores, brand value protection"
        }
        
        return roi_areas.get(industry, "Operational efficiency gains, customer satisfaction improvements, data-driven decision making")

    async def _arun(
        self,
        industry: str,
        company_size: str,
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        """Async version of the tool"""
        return self._run(industry, company_size, run_manager)