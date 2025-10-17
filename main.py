#!/usr/bin/env python3
"""
Lucidya AI Marketing System - Main Server
FastAPI application entry point with modular endpoint routing
"""
import os
import sys
from pathlib import Path
from dotenv import load_dotenv

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse

# Add the src directory to the path
sys.path.append(str(Path(__file__).parent / "src"))

# Import endpoint routers
from endpoints import health_router, companies_router, outreach_router, demo_router
from core.services import initialize_services, get_service_container

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="Lucidya AI Marketing System",
    description="AI-powered automated company identification, research, and personalized outreach",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services on startup
@app.on_event("startup")
async def startup_event():
    """Initialize services when the application starts"""
    try:
        google_api_key = os.getenv("GOOGLE_API_KEY")
        if google_api_key:
            initialize_services(google_api_key)
            print("✅ Services initialized successfully")
        else:
            print("⚠️  Warning: GOOGLE_API_KEY not found - some endpoints may not work")
    except Exception as e:
        print(f"❌ Failed to initialize services: {str(e)}")

# Health check for service status
@app.get("/service-status")
async def service_status():
    """Get service initialization status"""
    container = get_service_container()
    return {
        "initialized": container.is_initialized,
        "api_key_configured": container.has_api_key,
        "status": "ready" if container.is_initialized else "not_ready"
    }

# Include endpoint routers
app.include_router(health_router)
app.include_router(companies_router)
app.include_router(outreach_router)
app.include_router(demo_router)

# Root endpoint
@app.get("/", response_class=HTMLResponse)
async def root():
    """Welcome page with API documentation links"""
    return """
    <html>
        <head>
            <title>Lucidya AI Marketing System</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 40px; background-color: #f5f5f5; }
                .container { background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
                h1 { color: #2c3e50; }
                .endpoint { background: #ecf0f1; padding: 15px; margin: 10px 0; border-left: 4px solid #3498db; }
                .method { font-weight: bold; color: #27ae60; }
                .description { color: #7f8c8d; margin-top: 5px; }
                a { color: #3498db; text-decoration: none; }
                a:hover { text-decoration: underline; }
                .curl-example { background: #2c3e50; color: #ecf0f1; padding: 15px; border-radius: 5px; font-family: monospace; margin: 10px 0; overflow-x: auto; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>🚀 Lucidya AI Marketing System API</h1>
                <p>AI-powered automated company identification, research, and personalized outreach</p>
                
                <h2>📋 Available Endpoints</h2>
                
                <div class="endpoint">
                    <span class="method">GET</span> <strong>/health</strong>
                    <div class="description">Check system health and component status</div>
                    <div class="curl-example">curl -X GET "http://localhost:8000/health"</div>
                </div>
                
                <div class="endpoint">
                    <span class="method">GET</span> <strong>/status</strong>
                    <div class="description">Get detailed system status and configuration</div>
                    <div class="curl-example">curl -X GET "http://localhost:8000/status"</div>
                </div>
                
                <div class="endpoint">
                    <span class="method">GET</span> <strong>/companies</strong>
                    <div class="description">Get list of all available companies</div>
                    <div class="curl-example">curl -X GET "http://localhost:8000/companies"</div>
                </div>
                
                <div class="endpoint">
                    <span class="method">GET</span> <strong>/companies/analyze</strong>
                    <div class="description">Analyze all companies and generate qualification scores</div>
                    <div class="curl-example">curl -X GET "http://localhost:8000/companies/analyze"</div>
                </div>
                
                <div class="endpoint">
                    <span class="method">GET</span> <strong>/companies/{company_id}</strong>
                    <div class="description">Get details for a specific company</div>
                    <div class="curl-example">curl -X GET "http://localhost:8000/companies/tc001"</div>
                </div>
                
                <div class="endpoint">
                    <span class="method">GET</span> <strong>/companies/{company_id}/analyze</strong>
                    <div class="description">Analyze a specific company</div>
                    <div class="curl-example">curl -X GET "http://localhost:8000/companies/tc001/analyze"</div>
                </div>
                
                <div class="endpoint">
                    <span class="method">GET</span> <strong>/companies/{company_id}/prospect</strong>
                    <div class="description">Generate complete prospect profile for a company</div>
                    <div class="curl-example">curl -X GET "http://localhost:8000/companies/tc001/prospect"</div>
                </div>
                
                <div class="endpoint">
                    <span class="method">GET</span> <strong>/companies/{company_id}/outreach</strong>
                    <div class="description">Generate personalized outreach email</div>
                    <div class="curl-example">curl -X GET "http://localhost:8000/companies/tc001/outreach"</div>
                </div>
                
                <div class="endpoint">
                    <span class="method">POST</span> <strong>/outreach/generate</strong>
                    <div class="description">Generate outreach for specific company and contact</div>
                    <div class="curl-example">curl -X POST "http://localhost:8000/outreach/generate" \\<br>
  -H "Content-Type: application/json" \\<br>
  -d '{"company_id": "tc001", "contact_id": "contact_001"}'</div>
                </div>
                
                <div class="endpoint">
                    <span class="method">GET</span> <strong>/demo/complete</strong>
                    <div class="description">Run complete demo workflow for all companies</div>
                    <div class="curl-example">curl -X GET "http://localhost:8000/demo/complete"</div>
                </div>
                
                <h2>📖 Documentation</h2>
                <p><a href="/docs">Interactive API Documentation (Swagger UI)</a></p>
                <p><a href="/redoc">Alternative API Documentation (ReDoc)</a></p>
                
                <h2>🧪 Test Suite</h2>
                <p>Run comprehensive tests:</p>
                <div class="curl-example">python3 test_api_comprehensive.py</div>
                
                <h2>🎯 Quick Test Commands</h2>
                <p>Test basic functionality:</p>
                <div class="curl-example">
# Health check<br>
curl "http://localhost:8000/health"<br><br>
# List companies<br>
curl "http://localhost:8000/companies"<br><br>
# Analyze companies<br>
curl "http://localhost:8000/companies/analyze"<br><br>
# Generate outreach for TechCorp<br>
curl "http://localhost:8000/companies/tc001/outreach"
                </div>
            </div>
        </body>
    </html>
    """

if __name__ == "__main__":
    import uvicorn
    
    # Check for API key
    if not os.getenv("GOOGLE_API_KEY"):
        print("⚠️  Warning: GOOGLE_API_KEY not found in environment variables")
        print("   Some endpoints may not function properly without API key")
        print("   Set your API key: export GOOGLE_API_KEY='your-key-here'")
    
    print("🚀 Starting Lucidya AI Marketing System API...")
    print("📍 Server: http://localhost:8000")
    print("📖 API Docs: http://localhost:8000/docs")
    print("🔍 Demo: http://localhost:8000/demo/complete")
    print("🏥 Health: http://localhost:8000/health")
    
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)