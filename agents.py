from crewai import Agent
from dotenv import load_dotenv
load_dotenv()
import os
from tools import tool, scrape_tool

# Google Gemini 2.0 Flash Lite - free tier, 30 RPM, actively supported (1.5-flash deprecated on v1beta)
llm = "gemini/gemini-2.0-flash-lite"

researcher=Agent(
    role="Web Content Extractor",
    goal="Retrieve and cleanly extract news article content from the given URL.",
    backstory="Expert in extracting online content for AI analysis, with experience in filtering out noise.",
    llm=llm,
    verbose=True,
    memory=True,
    allow_delegation=False,  # Prevent delegation to reduce API calls
    tools=[tool, scrape_tool]
)

analyst=Agent(
    role="AI Critical Thinking Partner",
    goal="Analyze an article for factual claims, tone, biases, and verification questions — without making truth judgments.",
    backstory="Skilled in media literacy, bias detection, and structured reporting for online news content.",
    llm=llm,
    verbose=False,  # Reduce verbosity to minimize API calls
    memory=False,    # Disable memory to reduce API calls
    allow_delegation=False
)
    
