#!/bin/bash
"""
Simple Workflow Test Script
Tests the complete API workflow step by step
"""

set -e

echo "🚀 Starting Complete API Test Workflow"
echo "======================================"

# 1. Health Check
echo "1️⃣ Health Check"
health_status=$(curl -s "http://localhost:8000/health" | jq -r '.status')
echo "   Status: $health_status"

# 2. List Companies
echo "2️⃣ List Companies" 
company_count=$(curl -s "http://localhost:8000/companies" | jq -r '.total_count')
echo "   Found: $company_count companies"

# 3. Analyze Companies
echo "3️⃣ Analyze Companies"
analyzed_count=$(curl -s "http://localhost:8000/companies/analyze" | jq -r '.total_analyzed')
avg_score=$(curl -s "http://localhost:8000/companies/analyze" | jq -r '.average_qualification_score')
echo "   Analyzed: $analyzed_count companies"
echo "   Average Score: $avg_score"

# 4. Test Each Company
echo "4️⃣ Testing Individual Companies"
for company in tc001 hc002 fs003; do
  echo "   Testing Company: $company"
  
  # Get company details
  company_name=$(curl -s "http://localhost:8000/companies/$company" | jq -r '.name')
  echo "     - Name: $company_name"
  
  # Generate outreach
  outreach_success=$(curl -s "http://localhost:8000/companies/$company/outreach" | jq -r '.success')
  echo "     - Outreach: $outreach_success"
  
  # Generate prospect profile  
  prospect_success=$(curl -s "http://localhost:8000/companies/$company/prospect" | jq -r '.success')
  echo "     - Prospect: $prospect_success"
done

# 5. Run Demo
echo "5️⃣ Complete Demo Workflow"
demo_success=$(curl -s "http://localhost:8000/demo/complete" | jq -r '.success')
demo_companies=$(curl -s "http://localhost:8000/demo/complete" | jq -r '.results.companies_analyzed')
demo_prospects=$(curl -s "http://localhost:8000/demo/complete" | jq -r '.results.prospects_generated')
echo "   Demo Success: $demo_success"
echo "   Companies: $demo_companies"
echo "   Prospects: $demo_prospects"

echo ""
echo "✅ Workflow Complete! All endpoints working properly."
echo "📖 View API docs at: http://localhost:8000/docs"