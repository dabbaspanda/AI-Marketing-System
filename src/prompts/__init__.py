"""
Prompt Manager for the Lucidya AI Marketing System
Centralizes prompt loading and formatting
"""
from typing import Dict, Any
from langchain.prompts import ChatPromptTemplate, PromptTemplate

from .company_analysis_prompts import (
    COMPANY_DISCOVERY_SYSTEM_PROMPT,
    COMPANY_ANALYSIS_TEMPLATE,
    INDUSTRY_ANALYSIS_PROMPT
)
from .outreach_prompts import (
    OUTREACH_GENERATOR_SYSTEM_PROMPT,
    EMAIL_GENERATION_TEMPLATE,
    PERSONALIZATION_RESEARCH_PROMPT,
    SUBJECT_LINE_GENERATION_PROMPT,
    EMAIL_STRUCTURE_PROMPT,
    AGENT_INPUT_TEMPLATE
)
from .tool_prompts import (
    COMPANY_QUALIFICATION_PROMPT,
    INDUSTRY_ANALYSIS_DETAILED_PROMPT,
    PERSONALIZATION_RESEARCH_DETAILED_PROMPT,
    EMAIL_STRUCTURE_DETAILED_PROMPT
)


class PromptManager:
    """Centralized prompt management for the Lucidya AI Marketing System"""
    
    def __init__(self):
        self._prompts = {}
        self._load_prompts()
    
    def _load_prompts(self):
        """Load all prompts into the manager"""
        
        # Company Analysis Prompts
        self._prompts["company_discovery_system"] = ChatPromptTemplate.from_messages([
            ("system", COMPANY_DISCOVERY_SYSTEM_PROMPT),
            ("human", "{input}"),
            ("placeholder", "{agent_scratchpad}")
        ])
        
        self._prompts["company_analysis"] = PromptTemplate.from_template(COMPANY_ANALYSIS_TEMPLATE)
        
        self._prompts["industry_analysis"] = PromptTemplate.from_template(INDUSTRY_ANALYSIS_PROMPT)
        
        # Outreach Prompts
        self._prompts["outreach_generator_system"] = ChatPromptTemplate.from_messages([
            ("system", OUTREACH_GENERATOR_SYSTEM_PROMPT),
            ("human", "{input}"),
            ("placeholder", "{agent_scratchpad}")
        ])
        
        self._prompts["email_generation"] = PromptTemplate.from_template(EMAIL_GENERATION_TEMPLATE)
        
        self._prompts["personalization_research"] = PromptTemplate.from_template(PERSONALIZATION_RESEARCH_PROMPT)
        
        self._prompts["subject_line_generation"] = PromptTemplate.from_template(SUBJECT_LINE_GENERATION_PROMPT)
        
        self._prompts["email_structure"] = PromptTemplate.from_template(EMAIL_STRUCTURE_PROMPT)
        
        # Tool Prompts
        self._prompts["company_qualification"] = PromptTemplate.from_template(COMPANY_QUALIFICATION_PROMPT)
        
        self._prompts["industry_analysis_detailed"] = PromptTemplate.from_template(INDUSTRY_ANALYSIS_DETAILED_PROMPT)
        
        self._prompts["personalization_research_detailed"] = PromptTemplate.from_template(PERSONALIZATION_RESEARCH_DETAILED_PROMPT)
        
        self._prompts["email_structure_detailed"] = PromptTemplate.from_template(EMAIL_STRUCTURE_DETAILED_PROMPT)
    
    def get_prompt(self, prompt_name: str) -> ChatPromptTemplate:
        """Get a specific prompt by name"""
        if prompt_name not in self._prompts:
            raise ValueError(f"Prompt '{prompt_name}' not found. Available prompts: {list(self._prompts.keys())}")
        return self._prompts[prompt_name]
    
    def format_prompt(self, prompt_name: str, **kwargs) -> str:
        """Format a prompt with the provided variables"""
        prompt = self.get_prompt(prompt_name)
        if isinstance(prompt, ChatPromptTemplate):
            return prompt.format_messages(**kwargs)
        else:
            return prompt.format(**kwargs)
    
    def list_prompts(self) -> list:
        """List all available prompt names"""
        return list(self._prompts.keys())
    
    def add_custom_prompt(self, name: str, template: str, is_chat: bool = False):
        """Add a custom prompt to the manager"""
        if is_chat:
            self._prompts[name] = ChatPromptTemplate.from_messages([
                ("system", template),
                ("human", "{input}"),
                ("placeholder", "{agent_scratchpad}")
            ])
        else:
            self._prompts[name] = PromptTemplate.from_template(template)


# Global prompt manager instance
prompt_manager = PromptManager()


# Convenience functions for common prompt operations
def get_company_discovery_prompt():
    """Get the company discovery system prompt"""
    return prompt_manager.get_prompt("company_discovery_system")


def get_outreach_generator_prompt():
    """Get the outreach generator system prompt"""
    return prompt_manager.get_prompt("outreach_generator_system")


def get_company_analysis_prompt():
    """Get the company analysis prompt template"""
    return prompt_manager.get_prompt("company_analysis")


def get_email_generation_prompt():
    """Get the email generation prompt template"""
    return prompt_manager.get_prompt("email_generation")


def format_company_qualification_prompt(**kwargs):
    """Format the company qualification prompt with variables"""
    return prompt_manager.format_prompt("company_qualification", **kwargs)


def format_personalization_prompt(**kwargs):
    """Format the personalization research prompt with variables"""
    return prompt_manager.format_prompt("personalization_research_detailed", **kwargs)


def get_agent_input_template():
    """Get the agent input template for tool-based email generation"""
    return AGENT_INPUT_TEMPLATE


def format_agent_input(**kwargs):
    """Format the agent input template with company and contact data"""
    return AGENT_INPUT_TEMPLATE.format(**kwargs)