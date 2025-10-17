"""
Outreach Generator Agent - Creates personalized outreach emails using LangChain tools and agents
"""
from typing import Dict, List
from datetime import datetime
import json

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain.schema import HumanMessage

from models import Company, Contact, OutreachEmail, CompanySummary
from tools.outreach_tools import (
    PersonalizationResearchTool,
    EmailStructureGeneratorTool,
    SubjectLineGeneratorTool
)
from prompts import (
    get_outreach_generator_prompt, 
    format_agent_input
)


class OutreachGeneratorAgent:
    def __init__(self, api_key: str):
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",
            google_api_key=api_key,
            temperature=0.3  # Slightly higher for creative content
        )
        
        # Initialize tools
        self.tools = [
            PersonalizationResearchTool(),
            EmailStructureGeneratorTool(),
            SubjectLineGeneratorTool()
        ]
        
        # Get prompts from prompt manager
        self.prompt = get_outreach_generator_prompt()
        
        # Create agent
        self.agent = create_tool_calling_agent(self.llm, self.tools, self.prompt)
        self.agent_executor = AgentExecutor(agent=self.agent, tools=self.tools, verbose=True)

    def generate_outreach_email(self, company: Company, contact: Contact, company_summary: CompanySummary) -> OutreachEmail:
        """Generate personalized outreach email using LangChain agent and tools"""
        
        print(f"✉️ Generating personalized email for {contact.name} at {company.name}")
        
        # Prepare input for the agent using centralized template
        agent_input = format_agent_input(
            company_name=company.name,
            industry=company.industry,
            size=company.size,
            pain_points=', '.join(company.pain_points[:3]),
            business_priorities=', '.join(company.business_priorities[:3]),
            recent_news='; '.join([news.title for news in company.recent_news[:2]]),
            contact_name=contact.name,
            contact_title=contact.title,
            department=contact.department,
            contact_email=contact.email,
            qualification_score=company_summary.qualification_score,
            key_insights='; '.join(company_summary.key_insights[:3]),
            fit_analysis=company_summary.lucidya_fit_analysis,
            recommended_approach=company_summary.recommended_approach
        )
        
        # Execute agent to generate email
        result = self.agent_executor.invoke({"input": agent_input})
        agent_output = result.get("output", "")
        
        # Extract email components from agent output
        email_components = self._extract_email_from_agent(agent_output, company, contact)
        
        # Create OutreachEmail object
        outreach_email = OutreachEmail(
            to_email=contact.email,
            to_name=contact.name,
            company_name=company.name,
            subject=email_components["subject"],
            body=email_components["body"],
            personalization_elements=email_components["personalization_elements"],
            lucidya_use_cases=email_components["use_cases"],
            call_to_action=email_components["call_to_action"]
        )
        
        print(f"   ✅ Email generated successfully using LangChain agent")
        print(f"   📧 Subject: {outreach_email.subject}")
        
        return outreach_email

    def _extract_email_from_agent(self, agent_output: str, company: Company, contact: Contact) -> Dict[str, any]:
        """Extract email components from agent output - simplified version relying on agent tools"""
        
        # Initialize with reasonable defaults
        components = {
            "subject": f"{company.name}: AI-Powered Customer Intelligence",
            "body": "",
            "personalization_elements": [],
            "use_cases": [],
            "call_to_action": "Would you be open to a brief conversation about your customer intelligence goals?"
        }
        
        # The agent should have used tools to generate structured content
        # Look for the final email in the agent output
        import re
        
        # Look for subject line
        subject_match = re.search(r'Subject:\s*(.+)', agent_output, re.IGNORECASE)
        if subject_match:
            components["subject"] = subject_match.group(1).strip()
        
        # Extract the email body - look for email-like content
        lines = agent_output.split('\n')
        email_body_lines = []
        found_email_start = False
        
        for line in lines:
            line = line.strip()
            # Skip empty lines and metadata
            if not line or line.startswith('Subject:') or line.startswith('To:'):
                continue
            
            # Look for email greeting
            if any(greeting in line.lower() for greeting in ['hi ', 'dear ', 'hello ']):
                found_email_start = True
            
            if found_email_start:
                email_body_lines.append(line)
                
                # Stop at signature or sign-off
                if any(closing in line.lower() for closing in ['best regards', 'sincerely', 'thank you']):
                    break
        
        if email_body_lines:
            components["body"] = '\n\n'.join(email_body_lines)
        else:
            # Provide structured email content
            components["body"] = f"""Hi {contact.name.split()[0]},

I noticed {company.name}'s focus on customer experience and thought you might be interested in how Lucidya's AI-powered customer intelligence can help address your challenges.

Our platform provides real-time insights from customer feedback across all channels, enabling faster response times and better decision-making.

{components['call_to_action']}

Best regards,
Lucidya Team"""
        
        # Extract use cases based on pain points
        if company.pain_points:
            pain_point_mapping = {
                "churn": "Predictive churn analysis and early warning systems",
                "satisfaction": "Real-time customer satisfaction monitoring and response optimization",
                "reputation": "Brand reputation monitoring and crisis prevention",
                "feedback": "Automated feedback aggregation and sentiment analysis"
            }
            
            for pain_point in company.pain_points[:2]:
                for key, use_case in pain_point_mapping.items():
                    if key in pain_point.lower():
                        components["use_cases"].append(use_case)
                        break
        
        if not components["use_cases"]:
            components["use_cases"] = ["Customer intelligence and sentiment analysis", "Multi-channel feedback aggregation"]
        
        # Simple personalization elements
        components["personalization_elements"] = [
            f"Company: {company.name}",
            f"Industry: {company.industry}",
            f"Contact: {contact.title}"
        ]
        
        return components

    def display_email_preview(self, email: OutreachEmail) -> None:
        """Display a formatted preview of the generated email"""
        print("\n" + "="*60)
        print("📧 GENERATED OUTREACH EMAIL")
        print("="*60)
        print(f"To: {email.to_name} <{email.to_email}>")
        print(f"Subject: {email.subject}")
        print("-"*60)
        print(email.body)
        print("-"*60)
        print("🎯 Personalization Elements:")
        for element in email.personalization_elements:
            print(f"   • {element}")
        print("\n💡 Lucidya Use Cases Highlighted:")
        for use_case in email.lucidya_use_cases:
            print(f"   • {use_case}")
        print(f"\n📞 Call to Action: {email.call_to_action}")
        print("="*60)