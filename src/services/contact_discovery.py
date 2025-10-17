"""
Contact Discovery Service - Finds and enriches contact information
"""
import json
from typing import List, Optional
from pathlib import Path

from models import Contact, Company


class ContactDiscoveryService:
    def __init__(self):
        self.contact_data = self._load_mock_contacts()
    
    def _load_mock_contacts(self) -> List[Contact]:
        """Load mock contact data from JSON file"""
        data_path = Path(__file__).parent.parent.parent / "data" / "mock_contacts.json"
        
        with open(data_path, 'r') as f:
            contacts_data = json.load(f)
        
        contacts = []
        for company_contacts in contacts_data:
            company_id = company_contacts["company_id"]
            for contact_data in company_contacts["contacts"]:
                # Add company_id to each contact
                contact_data["company_id"] = company_id
                contact = Contact(**contact_data)
                contacts.append(contact)
        
        return contacts
    
    def find_decision_makers(self, company: Company) -> List[Contact]:
        """Find key decision-makers at the target company"""
        
        # Filter contacts for this company
        company_contacts = [
            contact for contact in self.contact_data 
            if contact.company_id == company.id
        ]
        
        # Priority roles for Lucidya solutions
        priority_roles = [
            "chief marketing officer", "cmo",
            "chief customer officer", "cco", 
            "vp marketing", "vice president marketing",
            "vp customer experience", "vice president customer experience",
            "chief patient experience officer", "cpeo",
            "director customer experience", "director marketing",
            "head of customer success", "vp customer success"
        ]
        
        # Score and rank contacts
        scored_contacts = []
        for contact in company_contacts:
            score = self._score_contact_relevance(contact, priority_roles)
            scored_contacts.append((contact, score))
        
        # Sort by relevance score
        scored_contacts.sort(key=lambda x: x[1], reverse=True)
        
        # Return top contacts
        return [contact for contact, score in scored_contacts]
    
    def _score_contact_relevance(self, contact: Contact, priority_roles: List[str]) -> float:
        """Score contact relevance for Lucidya outreach"""
        score = 0.0
        
        # Title relevance
        title_lower = contact.title.lower()
        for role in priority_roles:
            if role in title_lower:
                if "chief" in role or "cmo" in role or "cco" in role:
                    score += 50  # C-level executives
                elif "vp" in role or "vice president" in role:
                    score += 40  # VPs
                elif "director" in role:
                    score += 30  # Directors
                else:
                    score += 20  # Other relevant roles
                break
        
        # Decision authority
        if contact.decision_authority == "High":
            score += 30
        elif contact.decision_authority == "Medium":
            score += 20
        elif contact.decision_authority == "Low":
            score += 10
        
        # Department relevance
        relevant_departments = ["marketing", "customer experience", "customer success", "strategy"]
        if any(dept in contact.department.lower() for dept in relevant_departments):
            score += 15
        
        # Recent activity relevance (looking for customer/analytics keywords)
        activity_keywords = ["customer", "analytics", "sentiment", "experience", "retention", "satisfaction"]
        if any(keyword in contact.recent_activity.lower() for keyword in activity_keywords):
            score += 10
        
        return score
    
    def enrich_contact_profile(self, contact: Contact) -> Contact:
        """Enrich contact with additional insights"""
        # For prototype, we already have rich mock data
        # In production, this would call external APIs for enrichment
        
        print(f"   📇 Found decision-maker: {contact.name} ({contact.title})")
        print(f"      📧 {contact.email}")
        print(f"      🎯 Decision Authority: {contact.decision_authority}")
        print(f"      📅 Tenure: {contact.tenure}")
        
        return contact
    
    def get_primary_contact(self, company: Company) -> Optional[Contact]:
        """Get the primary contact for outreach"""
        contacts = self.find_decision_makers(company)
        
        if not contacts:
            print(f"   ⚠️ No decision-makers found for {company.name}")
            return None
        
        primary_contact = contacts[0]  # Highest scored contact
        return self.enrich_contact_profile(primary_contact)