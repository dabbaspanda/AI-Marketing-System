# Lucidya AI Marketing System - Setup Guide

## Prerequisites

1. **Python 3.8+** installed on your system
2. **Google Gemini API Key** (get one from [Google AI Studio](https://makersuite.google.com/app/apikey))

## Installation Steps

### 1. Clone/Download the Project
```bash
cd lucidya-ai-marketing-system
```

### 2. Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables
```bash
# Copy the example environment file
cp .env.example .env

# Edit the .env file and add your Google API key
# Replace 'your_gemini_api_key_here' with your actual API key
```

**Get your Gemini API key:**
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Copy the key and paste it in your `.env` file

### 5. Run the Prototype Demo
```bash
python prototype_demo.py
```

## Expected Output

The demo will:
1. **Analyze 3 mock companies** using AI
2. **Generate qualification scores** based on Lucidya fit
3. **Find decision-makers** for each company
4. **Create personalized outreach emails** using Gemini AI
5. **Display complete prospect profiles** with summaries

## Demo Features

### Company Analysis
- ✅ Multi-factor qualification scoring
- ✅ Pain point identification
- ✅ Business priority mapping
- ✅ Lucidya solution fit analysis

### Contact Discovery
- ✅ Role-based targeting (CMO, VP Customer Experience, etc.)
- ✅ Decision authority assessment
- ✅ Contact relevance scoring

### Email Generation
- ✅ AI-powered personalization using Gemini
- ✅ Company-specific pain point addressing
- ✅ Industry-relevant use cases
- ✅ Professional tone and structure
- ✅ Clear call-to-action

## Mock Data

The prototype uses realistic mock data for:
- **3 Companies**: TechCorp Solutions (Retail Tech), HealthFirst Medical (Healthcare), NextGen Financial (FinTech)
- **6 Contacts**: C-level and VP-level decision-makers
- **Realistic scenarios**: Customer churn, patient satisfaction, brand reputation challenges

## Troubleshooting

### Common Issues

1. **API Key Error**
   ```
   ❌ Error: GOOGLE_API_KEY not found in environment variables
   ```
   **Solution**: Make sure you've set your Google API key in the `.env` file

2. **Import Errors**
   ```
   ModuleNotFoundError: No module named 'langchain'
   ```
   **Solution**: Run `pip install -r requirements.txt`

3. **Permission Errors**
   **Solution**: Make sure your virtual environment is activated

4. **API Rate Limits**
   **Solution**: Wait a moment and try again. The prototype uses conservative API calls.

### Getting Help

If you encounter issues:
1. Check that your API key is valid and has quota
2. Ensure all dependencies are installed
3. Verify your internet connection
4. Check the console output for specific error messages

## Next Steps

After running the demo, you can:
1. Modify the mock data in `data/` directory
2. Experiment with different prompts in the agents
3. Add additional qualification criteria
4. Extend the contact discovery logic
5. Implement email sending functionality

The prototype demonstrates the core AI-driven workflow and can be extended with real APIs, databases, and production features.