"""
Company Discovery Agent - Identifies and researches potential companies using LangChain tools and agents
"""
import json
import re

from typing import List, Dict, Any
from pathlib import Path

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain.schema import HumanMessage

from models import Company, CompanySummary
from tools.company_analysis_tools import (
    CompanyDataLoaderTool, 
    CompanyQualificationTool, 
    IndustryAnalysisTool
)
from prompts import get_company_discovery_prompt


class CompanyDiscoveryAgent:
    def __init__(self, api_key: str):
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",
            google_api_key=api_key,
            temperature=0.1  # Low temperature for consistent analysis
        )
        
        # Initialize tools
        self.tools = [
            CompanyDataLoaderTool(),
            CompanyQualificationTool(),
            IndustryAnalysisTool()
        ]
        
        # Get prompts from prompt manager
        self.prompt = get_company_discovery_prompt()
        
        # Create agent
        self.agent = create_tool_calling_agent(self.llm, self.tools, self.prompt)
        self.agent_executor = AgentExecutor(agent=self.agent, tools=self.tools, verbose=True)

    def load_mock_companies(self) -> List[Company]:
        """Load mock company data from JSON file"""
        data_path = Path(__file__).parent.parent.parent / "data" / "mock_companies.json"
        
        with open(data_path, 'r') as f:
            companies_data = json.load(f)
        
        companies = []
        for company_data in companies_data:
            company = Company(**company_data)
            companies.append(company)
        
        return companies

    def analyze_company(self, company: Company) -> CompanySummary:
        """Generate comprehensive company analysis using LangChain agent and tools"""
        
        # Use agent to analyze the company
        analysis_input = f"""
        Analyze this company for Lucidya fit:
        
        Company: {company.name}
        Industry: {company.industry}
        Size: {company.size}
        Revenue: {company.revenue}
        Description: {company.description}
        Pain Points: {', '.join(company.pain_points)}
        Business Priorities: {', '.join(company.business_priorities)}
        Recent News: {[news.title for news in company.recent_news]}
        
        Please:
        1. Use the industry_analyzer tool to get industry-specific insights
        2. Use the company_qualification_calculator to get a qualification score
        3. Provide detailed analysis and recommendations
        """
        
        try:
            # Execute agent analysis
            result = self.agent_executor.invoke({"input": analysis_input})
            agent_output = result.get("output", "")
            
            # Extract structured insights from agent output
            insights = self._extract_insights_from_agent(agent_output, company)
            
            # Use qualification tool directly for score
            qualification_result = self.tools[1]._run(
                company_name=company.name,
                industry=company.industry,
                size=company.size,
                pain_points=company.pain_points,
                business_priorities=company.business_priorities
            )
            
            qual_data = json.loads(qualification_result) if qualification_result else {"qualification_score": 75.0}
            qualification_score = qual_data.get("qualification_score", 75.0)
            company.qualification_score = qualification_score
            
            return CompanySummary(
                company=company,
                key_insights=insights["key_insights"],
                lucidya_fit_analysis=insights["fit_analysis"],
                recommended_approach=insights["recommended_approach"],
                priority_score=insights["priority_score"],
                next_steps=insights["next_steps"],
                qualification_score=qualification_score
            )
            
        except Exception as e:
            print(f"⚠️ Agent analysis failed: {e}")
            raise  # Re-raise the exception instead of falling back

    def _extract_insights_from_agent(self, agent_output: str, company: Company) -> Dict[str, Any]:
        """Extract structured insights from agent analysis output"""
        
        # Try to parse any JSON in the output first
        insights = {
            "key_insights": [],
            "fit_analysis": "",
            "recommended_approach": "",
            "priority_score": 75.0,
            "next_steps": []
        }
        
        # Look for JSON blocks in the output
        json_pattern = r'\{[^{}]*\}'
        json_matches = re.findall(json_pattern, agent_output, re.DOTALL)
        
        for match in json_matches:
            try:
                parsed = json.loads(match)
                if "qualification_score" in parsed:
                    insights["priority_score"] = parsed.get("qualification_score", 75.0)
                if "reasoning" in parsed:
                    insights["key_insights"] = parsed["reasoning"]
                if "recommendation" in parsed:
                    insights["recommended_approach"] = parsed["recommendation"]
            except:
                continue
        
        return insights

    def _calculate_qualification_score(self, company: Company) -> float:
        """Calculate company qualification score based on fit indicators"""
        score = 0.0
        
        # Industry fit scoring
        high_fit_industries = ["retail", "technology", "healthcare", "financial", "e-commerce"]
        for industry in high_fit_industries:
            if industry.lower() in company.industry.lower():
                score += 25
                break
        else:
            score += 10  # Moderate fit for other industries
        
        # Size fit scoring (mid-market sweet spot)
        if "200-500" in company.size or "500-1000" in company.size or "1000-2500" in company.size:
            score += 25
        elif "50-200" in company.size or "2500+" in company.size:
            score += 15
        
        # Pain point alignment
        lucidya_keywords = ["customer", "sentiment", "analytics", "experience", "churn", "satisfaction", "feedback", "social", "reputation"]
        pain_point_score = 0
        for pain_point in company.pain_points:
            for keyword in lucidya_keywords:
                if keyword in pain_point.lower():
                    pain_point_score += 5
                    break
        score += min(pain_point_score, 30)  # Cap at 30 points
        
        # Business priority alignment
        priority_score = 0
        for priority in company.business_priorities:
            for keyword in lucidya_keywords:
                if keyword in priority.lower():
                    priority_score += 5
                    break
        score += min(priority_score, 20)  # Cap at 20 points
        
        return min(score, 100)  # Cap at 100

    def discover_and_analyze_companies(self) -> List[CompanySummary]:
        """Main method to discover and analyze companies using LangChain agent"""
        
        # Load companies using agent
        load_result = self.agent_executor.invoke({
            "input": "Load company data and provide a summary of available companies for analysis"
        })
        
        print(f"🤖 Agent loaded company data")
        companies = self.load_mock_companies()
        
        summaries = []
        
        print(f"🔍 Analyzing {len(companies)} companies using LangChain agent...")
        
        for i, company in enumerate(companies, 1):
            print(f"📊 Analyzing company {i}/{len(companies)}: {company.name}")
            summary = self.analyze_company(company)
            summaries.append(summary)
            print(f"   ✅ Qualification Score: {company.qualification_score:.1f}/100")
        
        # Sort by qualification score
        summaries.sort(key=lambda x: x.company.qualification_score or 0, reverse=True)
        
        print(f"\n🎯 Analysis complete! {len(summaries)} companies analyzed and ranked using LangChain tools.")
        return summaries