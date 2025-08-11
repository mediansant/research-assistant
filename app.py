import os
import asyncio
from typing import Dict, Any, List
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import uvicorn
from dotenv import load_dotenv

from research_assistant import ResearchAssistant

# Load environment variables
load_dotenv()

app = FastAPI(title="Research Assistant", description="A research assistant using LangGraph and CrewAI")

# Mount static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Initialize the research assistant
research_assistant = ResearchAssistant()

class ResearchRequest(BaseModel):
    topic: str
    depth: str = "basic"  # basic, intermediate, advanced

class ResearchResponse(BaseModel):
    status: str
    result: str
    error: str = None

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Home page with research interface"""
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/research", response_model=ResearchResponse)
async def conduct_research(request: ResearchRequest):
    """Conduct research using LangGraph and CrewAI"""
    try:
        # Run the research workflow
        result = await research_assistant.research_topic(
            topic=request.topic,
            depth=request.depth
        )
        
        return ResearchResponse(
            status="success",
            result=result
        )
    except Exception as e:
        return ResearchResponse(
            status="error",
            result="",
            error=str(e)
        )

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "Research Assistant is running"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
