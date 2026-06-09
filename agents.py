from crewai import Agent, LLM
from dotenv import load_dotenv
load_dotenv()
import os
from tools import tool, scrape_tool

# Model is selectable via CREW_LLM so we can swap providers without code changes (the old hardcoded
# Gemini 2.0 model was shut down June 1, 2026). Default: gemini-3.1-flash-lite — free, no credit card,
# 250k TPM (~4x our per-article token burst) and GA through ~May 2027. temperature=1.0 is required by
# the Gemini 3 family and reduces tool-call looping. Fallback: CREW_LLM=openrouter/deepseek/deepseek-chat-v3-0324:free
llm = LLM(model=os.getenv("CREW_LLM", "gemini/gemini-3.1-flash-lite"), temperature=1.0)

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
    
