"""
LangChain tools for outreach email generation
"""
import json
from typing import List, Dict, Any, Optional
from datetime import datetime

from langchain.tools import BaseTool
from pydantic import BaseModel, Field
from langchain.callbacks.manager import CallbackManagerForToolRun


class PersonalizationResearchInput(BaseModel):
    """Input for personalization research tool"""
    company_name: str = Field(description="Name of the target company")
    contact_name: str = Field(description="Name of the contact person")
    contact_title: str = Field(description="Job title of the contact")
    company_industry: str = Field(description="Company's industry")
    company_challenges: List[str] = Field(description="Known company challenges")


class EmailStructureInput(BaseModel):
    """Input for email structure generator"""
    contact_name: str = Field(description="Name of the contact person")
    contact_title: str = Field(description="Job title of the contact")
    company_name: str = Field(description="Name of the target company")
    industry: str = Field(description="Company's industry")
    primary_pain_point: str = Field(description="Primary pain point to address")
    recommended_solution: str = Field(description="Recommended Lucidya solution")


class SubjectLineInput(BaseModel):
    """Input for subject line generator"""
    company_name: str = Field(description="Name of the target company")
    primary_benefit: str = Field(description="Primary benefit/value proposition")
    urgency_level: str = Field(description="Urgency level: low, medium, high")


class PersonalizationResearchTool(BaseTool):
    """Tool to research personalization elements for outreach"""
    name: str = "personalization_researcher"
    description: str = "Research and generate personalization elements for outreach emails based on contact and company information"
    args_schema: type = PersonalizationResearchInput

    def _run(
        self,
        company_name: str,
        contact_name: str,
        contact_title: str,
        company_industry: str,
        company_challenges: List[str],
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        """Generate personalization elements for the outreach email"""
        
        # Role-specific insights
        role_insights = self._get_role_insights(contact_title)
        
        # Industry-specific challenges and trends
        industry_context = self._get_industry_context(company_industry)
        
        # Challenge-specific personalization
        challenge_context = self._get_challenge_context(company_challenges, company_industry)
        
        # Generate personalization elements
        personalization = {
            "opening_hooks": self._generate_opening_hooks(company_name, contact_name, contact_title, company_industry),
            "role_relevance": role_insights,
            "industry_context": industry_context,
            "challenge_alignment": challenge_context,
            "credibility_elements": self._get_credibility_elements(company_industry),
            "conversation_starters": self._get_conversation_starters(contact_title, company_challenges),
            "social_proof": self._get_social_proof(company_industry, company_challenges)
        }
        
        return json.dumps(personalization, indent=2)

    def _get_role_insights(self, title: str) -> Dict[str, Any]:
        """Get role-specific insights and priorities"""
        title_lower = title.lower()
        
        if "cmo" in title_lower or "marketing" in title_lower:
            return {
                "primary_kpis": ["Customer acquisition cost", "Customer lifetime value", "Brand awareness", "Lead quality"],
                "pain_points": ["Attribution tracking", "Campaign ROI", "Brand reputation", "Customer insights"],
                "decision_factors": ["ROI measurement", "Integration capabilities", "Scalability", "Competitive advantage"],
                "communication_style": "Data-driven, results-focused, strategic"
            }
        elif "customer experience" in title_lower or "cx" in title_lower:
            return {
                "primary_kpis": ["Customer satisfaction", "NPS score", "Customer effort score", "Retention rate"],
                "pain_points": ["Siloed customer data", "Response time", "Experience consistency", "Feedback analysis"],
                "decision_factors": ["Customer impact", "Operational efficiency", "Team productivity", "Measurable outcomes"],
                "communication_style": "Customer-centric, empathetic, process-oriented"
            }
        elif "product" in title_lower:
            return {
                "primary_kpis": ["User adoption", "Feature usage", "User satisfaction", "Product-market fit"],
                "pain_points": ["User feedback analysis", "Feature prioritization", "User behavior insights", "Competitive intelligence"],
                "decision_factors": ["User impact", "Development efficiency", "Data quality", "Innovation enablement"],
                "communication_style": "User-focused, analytical, innovation-driven"
            }
        else:
            return {
                "primary_kpis": ["Business growth", "Operational efficiency", "Customer satisfaction", "Competitive advantage"],
                "pain_points": ["Data silos", "Decision making", "Customer insights", "Market intelligence"],
                "decision_factors": ["Business impact", "ROI", "Implementation ease", "Strategic value"],
                "communication_style": "Business-focused, results-oriented, strategic"
            }

    def _get_industry_context(self, industry: str) -> Dict[str, Any]:
        """Get industry-specific context and trends"""
        industry_lower = industry.lower()
        
        contexts = {
            "retail": {
                "current_trends": ["Omnichannel experience", "Personalization at scale", "Social commerce", "Sustainability focus"],
                "market_pressures": ["E-commerce competition", "Customer expectations", "Supply chain disruption", "Economic uncertainty"],
                "success_factors": ["Customer loyalty", "Brand differentiation", "Operational efficiency", "Data-driven decisions"]
            },
            "technology": {
                "current_trends": ["AI/ML adoption", "Remote work tools", "Cybersecurity focus", "Cloud-first strategies"],
                "market_pressures": ["Rapid innovation", "Talent competition", "Regulatory changes", "Market saturation"],
                "success_factors": ["Product innovation", "User adoption", "Developer experience", "Competitive positioning"]
            },
            "healthcare": {
                "current_trends": ["Digital health", "Patient-centered care", "Telehealth expansion", "AI diagnostics"],
                "market_pressures": ["Regulatory compliance", "Cost pressures", "Staffing challenges", "Patient expectations"],
                "success_factors": ["Patient outcomes", "Operational efficiency", "Compliance adherence", "Provider satisfaction"]
            },
            "financial": {
                "current_trends": ["Digital banking", "Fintech disruption", "Open banking", "ESG investing"],
                "market_pressures": ["Regulatory changes", "Cybersecurity threats", "Customer expectations", "Competition"],
                "success_factors": ["Customer trust", "Operational efficiency", "Risk management", "Innovation"]
            }
        }
        
        # Find best match
        for key, context in contexts.items():
            if key in industry_lower:
                return context
        
        # Default context
        return {
            "current_trends": ["Digital transformation", "Data-driven decisions", "Customer-centricity", "Operational efficiency"],
            "market_pressures": ["Competition", "Customer expectations", "Economic uncertainty", "Technology disruption"],
            "success_factors": ["Customer satisfaction", "Operational excellence", "Innovation", "Market positioning"]
        }

    def _get_challenge_context(self, challenges: List[str], industry: str) -> Dict[str, Any]:
        """Get context around specific challenges"""
        challenge_mapping = {
            "churn": {
                "impact": "Customer churn directly affects revenue and growth",
                "urgency": "High - immediate revenue impact",
                "solution_angle": "Predictive analytics and early warning systems"
            },
            "satisfaction": {
                "impact": "Customer satisfaction drives loyalty and referrals",
                "urgency": "Medium - affects long-term business health",
                "solution_angle": "Real-time feedback analysis and response optimization"
            },
            "reputation": {
                "impact": "Brand reputation affects customer acquisition and retention",
                "urgency": "High - can escalate quickly",
                "solution_angle": "Proactive monitoring and crisis prevention"
            },
            "feedback": {
                "impact": "Unanalyzed feedback means missed opportunities",
                "urgency": "Medium - continuous improvement need",
                "solution_angle": "Automated feedback aggregation and insights"
            }
        }
        
        relevant_challenges = []
        for challenge in challenges:
            challenge_lower = challenge.lower()
            for key, context in challenge_mapping.items():
                if key in challenge_lower:
                    relevant_challenges.append({
                        "challenge": challenge,
                        "context": context
                    })
                    break
        
        return {
            "identified_challenges": relevant_challenges,
            "industry_specific_impact": self._get_industry_challenge_impact(industry, challenges)
        }

    def _get_industry_challenge_impact(self, industry: str, challenges: List[str]) -> str:
        """Get industry-specific impact of challenges"""
        industry_lower = industry.lower()
        
        if "retail" in industry_lower:
            return "In retail, customer feedback and reputation directly impact sales and brand loyalty"
        elif "healthcare" in industry_lower:
            return "In healthcare, patient satisfaction and reputation are critical for outcomes and compliance"
        elif "financial" in industry_lower:
            return "In financial services, trust and reputation are fundamental to customer relationships"
        elif "technology" in industry_lower:
            return "In technology, user feedback drives product development and market success"
        else:
            return "Customer insights and reputation management are critical for competitive advantage"

    def _generate_opening_hooks(self, company_name: str, contact_name: str, title: str, industry: str) -> List[str]:
        """Generate compelling opening hooks"""
        hooks = [
            f"I noticed {company_name}'s recent focus on customer experience initiatives",
            f"Given your role as {title}, I thought you'd be interested in how {industry} leaders are leveraging AI",
            f"I saw {company_name}'s commitment to innovation and thought this might resonate",
            f"Your background in {industry} customer experience caught my attention"
        ]
        return hooks

    def _get_credibility_elements(self, industry: str) -> List[str]:
        """Get industry-specific credibility elements"""
        return [
            f"Trusted by leading {industry} companies",
            "Proven ROI in customer intelligence",
            "Industry-specific expertise and solutions",
            "Real-time insights and actionable recommendations"
        ]

    def _get_conversation_starters(self, title: str, challenges: List[str]) -> List[str]:
        """Get role-appropriate conversation starters"""
        if "marketing" in title.lower():
            return [
                "How are you currently measuring customer sentiment across channels?",
                "What's your biggest challenge in understanding customer feedback?",
                "Are you seeing attribution challenges in your current analytics?"
            ]
        elif "customer" in title.lower():
            return [
                "How do you currently aggregate feedback from different touchpoints?",
                "What's your process for identifying emerging customer issues?",
                "How quickly can you respond to customer sentiment changes?"
            ]
        else:
            return [
                "How do you currently gather customer insights across your organization?",
                "What's your biggest challenge in understanding customer sentiment?",
                "Are you looking to improve your customer intelligence capabilities?"
            ]

    def _get_social_proof(self, industry: str, challenges: List[str]) -> Dict[str, str]:
        """Get relevant social proof examples"""
        return {
            "similar_company": f"Similar {industry} company saw 25% improvement in customer satisfaction",
            "roi_example": "Average ROI of 300% within 6 months of implementation",
            "challenge_specific": f"Helped companies reduce customer churn by 20% on average"
        }

    async def _arun(
        self,
        company_name: str,
        contact_name: str,
        contact_title: str,
        company_industry: str,
        company_challenges: List[str],
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        return self._run(company_name, contact_name, contact_title, company_industry, company_challenges, run_manager)


class EmailStructureGeneratorTool(BaseTool):
    """Tool to generate structured email templates"""
    name: str = "email_structure_generator"
    description: str = "Generate structured email templates with proper flow and sections"
    args_schema: type = EmailStructureInput

    def _run(
        self,
        contact_name: str,
        contact_title: str,
        company_name: str,
        industry: str,
        primary_pain_point: str,
        recommended_solution: str,
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        """Generate structured email template"""
        
        structure = {
            "greeting": self._generate_greeting(contact_name, contact_title),
            "opening": self._generate_opening(company_name, industry, primary_pain_point),
            "value_proposition": self._generate_value_prop(recommended_solution, industry),
            "social_proof": self._generate_social_proof(industry, primary_pain_point),
            "call_to_action": self._generate_cta(contact_title),
            "closing": self._generate_closing(),
            "signature": self._generate_signature(),
            "email_guidelines": {
                "tone": "Professional but approachable",
                "length": "150-200 words maximum",
                "focus": "Value-driven, not product-focused",
                "personalization": "High - reference specific company/role elements"
            }
        }
        
        return json.dumps(structure, indent=2)

    def _generate_greeting(self, name: str, title: str) -> str:
        """Generate appropriate greeting"""
        if "dr." in title.lower():
            return f"Dear Dr. {name.split()[-1]},"
        else:
            return f"Hi {name.split()[0]},"

    def _generate_opening(self, company: str, industry: str, pain_point: str) -> List[str]:
        """Generate opening options"""
        return [
            f"I noticed {company}'s recent initiatives in {industry} and thought you might be interested in how leading companies are addressing {pain_point.lower()}.",
            f"Given your role and {company}'s focus on customer experience, I wanted to share a quick insight about {pain_point.lower()}.",
            f"I've been following {company}'s growth in the {industry} space and noticed the challenge of {pain_point.lower()} is becoming increasingly important."
        ]

    def _generate_value_prop(self, solution: str, industry: str) -> Dict[str, str]:
        """Generate value proposition"""
        return {
            "problem_statement": f"Many {industry} companies struggle with fragmented customer insights",
            "solution_overview": solution,
            "unique_value": "Real-time, AI-powered insights that turn customer feedback into actionable intelligence",
            "business_impact": "Measurable improvements in customer satisfaction and operational efficiency"
        }

    def _generate_social_proof(self, industry: str, pain_point: str) -> Dict[str, str]:
        """Generate social proof elements"""
        return {
            "statistic": f"Companies in {industry} typically see 25-40% improvement in customer insights clarity",
            "case_study": f"A similar company reduced {pain_point.lower()} by 30% within 3 months",
            "credibility": "Trusted by Fortune 500 companies across multiple industries"
        }

    def _generate_cta(self, title: str) -> List[str]:
        """Generate call-to-action options"""
        if "c-level" in title.lower() or "chief" in title.lower():
            return [
                "Would you be open to a brief conversation about your customer intelligence strategy?",
                "I'd love to share how other executives in your position have approached this challenge.",
                "Would a 15-minute call to discuss your customer insights goals be valuable?"
            ]
        else:
            return [
                "Would you be interested in seeing how this could work for your team?",
                "I'd be happy to show you a quick demo of how this addresses your specific challenges.",
                "Would you like to explore how this could improve your current processes?"
            ]

    def _generate_closing(self) -> List[str]:
        """Generate closing options"""
        return [
            "Looking forward to your thoughts.",
            "Hope this is helpful, and I'd welcome your perspective.",
            "Thanks for your time, and I hope we can connect soon."
        ]

    def _generate_signature(self) -> str:
        """Generate professional signature"""
        return """Best regards,
[Your Name]
Customer Intelligence Specialist
Lucidya
[Email] | [Phone] | lucidya.com"""

    async def _arun(
        self,
        contact_name: str,
        contact_title: str,
        company_name: str,
        industry: str,
        primary_pain_point: str,
        recommended_solution: str,
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        return self._run(contact_name, contact_title, company_name, industry, primary_pain_point, recommended_solution, run_manager)


class SubjectLineGeneratorTool(BaseTool):
    """Tool to generate compelling email subject lines"""
    name: str = "subject_line_generator"
    description: str = "Generate compelling, personalized email subject lines that improve open rates"
    args_schema: type = SubjectLineInput

    def _run(
        self,
        company_name: str,
        primary_benefit: str,
        urgency_level: str,
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        """Generate compelling subject lines"""
        
        # Base subject line templates
        templates = {
            "direct_benefit": [
                f"{company_name}: {primary_benefit}",
                f"Quick wins for {company_name}: {primary_benefit}",
                f"{primary_benefit} for {company_name}"
            ],
            "question_based": [
                f"How is {company_name} handling customer intelligence?",
                f"Quick question about {company_name}'s customer insights",
                f"Are you seeing these challenges at {company_name}?"
            ],
            "industry_specific": [
                f"{company_name}: Industry insights on {primary_benefit.lower()}",
                f"What other companies like {company_name} are doing",
                f"{company_name} + customer intelligence = ?"
            ],
            "value_focused": [
                f"{primary_benefit} - 15-minute conversation?",
                f"Improve {primary_benefit.lower()} at {company_name}",
                f"Quick insight for {company_name}"
            ]
        }
        
        # Urgency modifiers
        urgency_modifiers = {
            "high": ["Time-sensitive: ", "Urgent: ", "Don't miss: "],
            "medium": ["Important: ", "Worth considering: ", "Opportunity: "],
            "low": ["", "Thought this might interest you: ", "Quick idea: "]
        }
        
        # Generate subject lines
        all_subject_lines = []
        
        for category, lines in templates.items():
            for line in lines:
                # Add urgency modifier if applicable
                if urgency_level in urgency_modifiers:
                    modifiers = urgency_modifiers[urgency_level]
                    for modifier in modifiers:
                        if modifier:  # Don't add empty modifiers
                            all_subject_lines.append(f"{modifier}{line}")
                        else:
                            all_subject_lines.append(line)
                else:
                    all_subject_lines.append(line)
        
        # Score and rank subject lines
        scored_lines = []
        for line in all_subject_lines:
            score = self._score_subject_line(line, company_name, primary_benefit)
            scored_lines.append({
                "subject_line": line,
                "score": score,
                "length": len(line),
                "category": self._categorize_line(line)
            })
        
        # Sort by score
        scored_lines.sort(key=lambda x: x["score"], reverse=True)
        
        result = {
            "recommended_subject_lines": scored_lines[:5],  # Top 5
            "guidelines": {
                "optimal_length": "30-50 characters",
                "avoid": ["Spam trigger words", "All caps", "Excessive punctuation"],
                "best_practices": ["Personalize with company name", "Lead with value", "Create curiosity"]
            },
            "a_b_test_suggestions": [
                "Test question vs statement format",
                "Test with/without company name",
                "Test benefit-focused vs curiosity-driven"
            ]
        }
        
        return json.dumps(result, indent=2)

    def _score_subject_line(self, line: str, company: str, benefit: str) -> float:
        """Score subject line based on best practices"""
        score = 50.0  # Base score
        
        # Length scoring (30-50 chars is optimal)
        length = len(line)
        if 30 <= length <= 50:
            score += 20
        elif 20 <= length <= 60:
            score += 10
        else:
            score -= 10
        
        # Personalization bonus
        if company.lower() in line.lower():
            score += 15
        
        # Value proposition bonus
        if any(word in line.lower() for word in ["improve", "increase", "reduce", "save", "optimize"]):
            score += 10
        
        # Question format bonus (higher engagement)
        if line.endswith("?"):
            score += 8
        
        # Avoid spam triggers
        spam_words = ["free", "guaranteed", "urgent", "act now", "limited time"]
        if any(word in line.lower() for word in spam_words):
            score -= 15
        
        # Curiosity factor
        if any(word in line.lower() for word in ["how", "what", "why", "secret", "insight"]):
            score += 5
        
        return min(score, 100)  # Cap at 100

    def _categorize_line(self, line: str) -> str:
        """Categorize the subject line type"""
        if line.endswith("?"):
            return "Question-based"
        elif any(word in line.lower() for word in ["improve", "increase", "reduce"]):
            return "Benefit-focused"
        elif ":" in line:
            return "Company-specific"
        else:
            return "General"

    async def _arun(
        self,
        company_name: str,
        primary_benefit: str,
        urgency_level: str,
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        return self._run(company_name, primary_benefit, urgency_level, run_manager)