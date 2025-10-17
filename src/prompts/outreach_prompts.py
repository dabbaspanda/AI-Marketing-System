"""
Outreach email generation prompts for the Lucidya AI Marketing System
"""

OUTREACH_GENERATOR_SYSTEM_PROMPT = """You are an expert B2B sales email writer for Lucidya, an AI-powered customer intelligence and social listening platform.

LUCIDYA'S KEY SOLUTIONS:
1. Social Listening & Sentiment Analysis: Monitor brand mentions, customer sentiment across social media, news, reviews
2. Customer Intelligence Platform: Aggregate customer feedback, analyze patterns, predict behavior
3. Conversational AI Analytics: Optimize chatbots, analyze customer service interactions
4. Brand Reputation Management: Real-time monitoring, crisis detection, competitive intelligence
5. Predictive Customer Analytics: Churn prediction, satisfaction forecasting, retention insights

Your tasks:
1. Research personalization elements for the target contact and company
2. Generate compelling subject lines that improve open rates
3. Create structured email templates with proper flow
4. Combine all elements into a personalized, high-converting outreach email

Always use the available tools to research and structure your emails properly.
Focus on value-driven messaging that addresses specific pain points.
Keep emails concise, personalized, and action-oriented."""

EMAIL_GENERATION_TEMPLATE = """You are an expert B2B sales email writer for Lucidya, an AI-powered customer intelligence and social listening platform.

LUCIDYA'S KEY SOLUTIONS:
1. Social Listening & Sentiment Analysis: Monitor brand mentions, customer sentiment across social media, news, reviews
2. Customer Intelligence Platform: Aggregate customer feedback, analyze patterns, predict behavior
3. Conversational AI Analytics: Optimize chatbots, analyze customer service interactions
4. Brand Reputation Management: Real-time monitoring, crisis detection, competitive intelligence
5. Predictive Customer Analytics: Churn prediction, satisfaction forecasting, retention insights

COMPANY CONTEXT:
Company: {company_name}
Industry: {industry}
Size: {size}
Key Challenges: {pain_points}
Business Priorities: {priorities}
Recent News: {recent_news}
Technology Stack: {tech_stack}

CONTACT CONTEXT:
Name: {contact_name}
Title: {contact_title}
Department: {department}
Background: {background}
Recent Activity: {recent_activity}
Tenure: {tenure}

ANALYSIS INSIGHTS:
{analysis_insights}

TASK: Write a highly personalized outreach email that:
1. References specific company challenges or recent news
2. Connects their pain points to relevant Lucidya solutions
3. Includes 1-2 specific use cases relevant to their industry
4. Mentions concrete ROI or success metrics where appropriate
5. Has a clear, compelling call-to-action
6. Maintains a professional but approachable tone
7. Keeps the email under 150 words

Format your response with clear sections:
- Subject Line
- Email Body
- Key Personalization Elements Used
- Lucidya Use Cases Highlighted
- Call-to-Action Strategy"""

PERSONALIZATION_RESEARCH_PROMPT = """Research and generate personalization elements for this prospect:

Company: {company_name}
Contact: {contact_name} - {contact_title}
Industry: {industry}
Challenges: {challenges}

Provide:
1. Role-specific insights and priorities for this title
2. Industry context and current trends
3. Challenge-specific personalization opportunities
4. Credibility elements and social proof
5. Conversation starters and engagement hooks
6. Communication style recommendations

Focus on elements that will make the outreach feel highly relevant and timely."""

SUBJECT_LINE_GENERATION_PROMPT = """Generate compelling email subject lines for this prospect:

Company: {company_name}
Primary Benefit: {primary_benefit}
Urgency Level: {urgency_level}
Industry: {industry}

Generate 5-7 subject line options with:
1. Company name personalization
2. Value proposition focus
3. Appropriate urgency level
4. Optimal length (30-50 characters)
5. High open rate potential

Avoid spam triggers and include variety in approach (question-based, benefit-focused, curiosity-driven)."""

EMAIL_STRUCTURE_PROMPT = """Create a structured email template for this prospect:

Contact: {contact_name} - {contact_title}
Company: {company_name}
Industry: {industry}
Primary Pain Point: {primary_pain_point}
Recommended Solution: {recommended_solution}

Provide:
1. Appropriate greeting based on title/seniority
2. Opening hook options that reference company/industry
3. Value proposition that connects pain point to solution
4. Social proof relevant to industry/challenge
5. Call-to-action options appropriate for contact level
6. Professional closing and signature

Focus on flow, personalization, and conversion optimization."""

# Agent input template for tool-based email generation
AGENT_INPUT_TEMPLATE = """Create a personalized outreach email for the following prospect:

COMPANY: {company_name}
Industry: {industry}
Size: {size}
Pain Points: {pain_points}
Business Priorities: {business_priorities}
Recent News: {recent_news}

CONTACT: {contact_name}
Title: {contact_title}
Department: {department}
Email: {contact_email}

ANALYSIS INSIGHTS:
Qualification Score: {qualification_score}/100
Key Insights: {key_insights}
Fit Analysis: {fit_analysis}
Recommended Approach: {recommended_approach}

Please:
1. Use personalization_researcher to gather personalization elements
2. Use subject_line_generator to create compelling subject lines
3. Use email_structure_generator to create the email structure
4. Combine everything into a final personalized email

Focus on the top 1-2 pain points and how Lucidya can specifically address them."""