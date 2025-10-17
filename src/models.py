"""
Data models for the Lucidya AI Marketing System prototype
"""
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum


class SeniorityLevel(str, Enum):
    C_LEVEL = "C-level"
    VP_LEVEL = "VP-level"
    DIRECTOR_LEVEL = "Director-level"
    MANAGER_LEVEL = "Manager-level"


class DecisionAuthority(str, Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class NewsItem(BaseModel):
    title: str
    date: str
    summary: str


class Company(BaseModel):
    id: str
    name: str
    industry: str
    size: str
    revenue: str
    location: str
    founded: int
    description: str
    website: str
    recent_news: List[NewsItem]
    technology_stack: List[str]
    pain_points: List[str]
    business_priorities: List[str]
    qualification_score: Optional[float] = None
    research_summary: Optional[str] = None


class Contact(BaseModel):
    id: str
    company_id: str
    name: str
    title: str
    email: str
    linkedin: str
    tenure: str
    department: str
    seniority: SeniorityLevel
    decision_authority: DecisionAuthority
    background: str
    recent_activity: str


class OutreachEmail(BaseModel):
    to_email: str
    to_name: str
    company_name: str
    subject: str
    body: str
    personalization_elements: List[str]
    lucidya_use_cases: List[str]
    call_to_action: str
    created_at: datetime = Field(default_factory=datetime.now)


class CompanySummary(BaseModel):
    company: Company
    key_insights: List[str]
    lucidya_fit_analysis: str
    recommended_approach: str
    priority_score: float
    next_steps: List[str]
    qualification_score: Optional[float] = None


class ProspectProfile(BaseModel):
    company: Company
    primary_contact: Contact
    company_summary: CompanySummary
    outreach_email: OutreachEmail
    interaction_history: List[Dict[str, Any]] = Field(default_factory=list)