"""
Tool-specific prompts for LangChain tools in the Lucidya AI Marketing System
"""

COMPANY_QUALIFICATION_PROMPT = """Calculate the qualification score for this company based on Lucidya's ideal customer profile:

Company: {company_name}
Industry: {industry}
Size: {size}
Pain Points: {pain_points}
Business Priorities: {business_priorities}

Scoring Criteria:
1. Industry Fit (0-25 points):
   - High fit: Retail, Technology, Healthcare, Financial, E-commerce (25 points)
   - Medium fit: Manufacturing, Education, Media, Telecommunications (15 points)
   - Other industries: (10 points)

2. Company Size (0-25 points):
   - Sweet spot: 200-500, 500-1000, 1000-2500 employees (25 points)
   - Good fit: 50-200, 2500+ employees (15 points)
   - Other sizes: (5 points)

3. Pain Point Alignment (0-30 points):
   - Look for: customer experience, sentiment, analytics, churn, satisfaction, feedback, social, reputation
   - Score up to 10 points per aligned pain point (max 30)

4. Business Priority Alignment (0-20 points):
   - Look for: customer intelligence keywords in priorities
   - Score up to 10 points per aligned priority (max 20)

Provide:
- Total qualification score (0-100)
- Qualification level (HIGH 80+, MEDIUM 60-79, LOW 40-59, VERY LOW <40)
- Detailed reasoning for each scoring component
- Specific recommendation for next steps"""

INDUSTRY_ANALYSIS_DETAILED_PROMPT = """Provide detailed industry analysis for Lucidya fit assessment:

Industry: {industry}
Company Size: {company_size}

Analysis Framework:
1. Current Industry Trends (3-5 key trends)
2. Market Pressures (3-5 main challenges)
3. Success Factors (what drives success in this industry)
4. Lucidya Solution Fit:
   - Primary challenges Lucidya can address
   - Recommended solutions and features
   - Expected success metrics and ROI areas
5. Sales Approach Strategy:
   - Key messaging themes
   - Decision-maker considerations
   - Implementation approach

Provide industry-specific insights that help position Lucidya's value proposition effectively."""

PERSONALIZATION_RESEARCH_DETAILED_PROMPT = """Research comprehensive personalization elements for outreach:

Target Profile:
- Company: {company_name}
- Contact: {contact_name}
- Title: {contact_title}
- Industry: {industry}
- Known Challenges: {challenges}

Research Areas:
1. Role Analysis:
   - Primary KPIs and success metrics for this role
   - Common pain points and challenges
   - Decision-making factors and process
   - Preferred communication style

2. Industry Context:
   - Current trends affecting this industry
   - Market pressures and competitive dynamics
   - Technology adoption patterns
   - Regulatory or compliance considerations

3. Company Context:
   - Challenge-specific impact and urgency
   - Business implications of current pain points
   - Potential ROI areas and success metrics

4. Engagement Strategy:
   - Opening hooks and conversation starters
   - Credibility elements and social proof
   - Value proposition positioning
   - Next step recommendations

Focus on actionable insights that enable highly personalized outreach."""

EMAIL_STRUCTURE_DETAILED_PROMPT = """Generate comprehensive email structure and components:

Email Context:
- Recipient: {contact_name}, {contact_title}
- Company: {company_name}
- Industry: {industry}
- Primary Challenge: {primary_pain_point}
- Solution Focus: {recommended_solution}

Email Components:
1. Subject Line Strategy:
   - Length optimization (30-50 chars ideal)
   - Personalization elements
   - Value proposition hints
   - Urgency/curiosity balance

2. Email Structure:
   - Greeting (appropriate for seniority/culture)
   - Opening (hook + relevance)
   - Value Proposition (problem + solution + benefit)
   - Social Proof (credibility + results)
   - Call-to-Action (clear + low commitment)
   - Closing (professional + next steps)

3. Personalization Elements:
   - Company-specific references
   - Role-relevant pain points
   - Industry context and trends
   - Challenge-solution alignment

4. Optimization Guidelines:
   - Tone and voice recommendations
   - Length and formatting
   - Key message hierarchy
   - Conversion optimization tips

Provide actionable templates and specific recommendations."""