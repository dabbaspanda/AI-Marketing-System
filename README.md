# Lucidya AI-Driven Marketing System

An AI-powered solution for automated company identification, research, and personalized outreach.

## Overview

This system automates the process of:
- Identifying potential companies that could benefit from Lucidya's products
- Gathering useful information about these companies
- Finding relevant employees and decision-makers
- Generating personalized outreach emails
- Handling email communication and calendar bookings
- Sharing client information with human employees

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Google Gemini API Key ([Get one here](https://makersuite.google.com/app/apikey))

### Installation
```bash
# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env file and add your GOOGLE_API_KEY

# Run the prototype demo
python prototype_demo.py
```

For detailed setup instructions, see [SETUP.md](SETUP.md).

## 🎯 Prototype Demo

The working prototype demonstrates:

### ✅ **Company Discovery & Analysis**
- Analyzes 3 mock companies using AI
- Generates qualification scores (0-100)
- Identifies pain points and business priorities
- Maps challenges to Lucidya solutions

### ✅ **Contact Discovery**
- Finds key decision-makers (CMO, VP Customer Experience, etc.)
- Scores contacts by relevance and decision authority
- Enriches profiles with background information

### ✅ **Personalized Outreach Generation**
- Creates AI-powered personalized emails using Gemini
- References specific company challenges and news
- Includes relevant Lucidya use cases and ROI examples
- Maintains professional, consultative tone

### 🏢 **Mock Companies**
1. **TechCorp Solutions** - Retail Technology (churn challenges)
2. **HealthFirst Medical** - Healthcare (patient satisfaction issues)
3. **NextGen Financial** - FinTech (social media reputation crisis)

## Project Structure

```
lucidya-ai-marketing-system/
├── src/
│   ├── agents/              # AI agents for intelligent tasks
│   │   ├── company_discovery.py    # Company identification & analysis
│   │   └── outreach_generator.py   # Email generation
│   ├── services/            # Deterministic services
│   │   └── contact_discovery.py    # Contact finding & enrichment
│   └── models.py           # Data models and schemas
├── data/                   # Mock datasets
│   ├── mock_companies.json # Company profiles
│   └── mock_contacts.json  # Contact information
├── docs/                   # Documentation and architecture
│   ├── architecture.md     # High-level system design
│   ├── system-structure.md # Structural decisions and rationale
│   ├── technical-specifications.md # Implementation details
│   └── requirements-compliance.md # Requirements mapping
├── prototype_demo.py       # Main demo script
├── requirements.txt        # Python dependencies
└── README.md
```

## Architecture

- **High-Level Architecture**: See `docs/architecture.md` for system design, workflow, and key considerations
- **System Structure**: See `docs/system-structure.md` for detailed structural decisions and rationale
- **Technical Specifications**: See `docs/technical-specifications.md` for detailed implementation code examples
- **Requirements Compliance**: See `docs/requirements-compliance.md` for requirement mapping and verification
- **Prototype Summary**: See `docs/prototype-summary.md` for complete implementation details and results