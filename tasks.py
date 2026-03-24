from crewai import Task
from pydantic import BaseModel, Field
from agents import researcher, analyst
from tools import tool, scrape_tool


class ResearchOutput(BaseModel):
    title: str = Field(description="Article title")
    author: str = Field(default="", description="Author name if available")
    publication_date: str = Field(default="", description="Publication date")
    main_content: str = Field(description="Clean article text without ads, navigation, or comments")


class AnalysisOutput(BaseModel):
    core_claims: list[str] = Field(
        description="3-5 main factual claims from the article",
        min_length=3,
        max_length=5
    )
    tone_analysis: str = Field(
        description="Language and tone classification (neutral, emotional, persuasive, etc.)"
    )
    red_flags: list[str] = Field(
        description="List of indicators of bias or weak reporting"
    )
    verification_questions: list[str] = Field(
        description="3-4 questions the reader should ask to verify claims",
        min_length=3,
        max_length=4
    )
    named_entities: dict[str, list[str]] = Field(
        default_factory=dict,
        description="Key people, organizations, and locations identified in the article"
    )
    opposing_viewpoint: str = Field(
        default="",
        description="Summary of the article from a hypothetical opposing viewpoint"
    )


research_task = Task(
    description=(
        "Retrieve and extract the full content of the news article at this URL: {url}\n"
        "STEP 1: Use the ScrapeWebsiteTool to directly scrape the article content from the URL.\n"
        "STEP 2: If scraping fails or returns empty content, use the SerperDevTool search tool with the URL as a query to find relevant information.\n"
        "From the retrieved content, extract:\n"
        "- The article title\n"
        "- Author name (if available)\n"
        "- Publication date\n"
        "- All main text paragraphs (clean content without ads, navigation, or comments)\n"
        "IMPORTANT: The main_content field MUST contain the full article text. Do NOT return empty content."
    ),
    expected_output="Structured article data with title, author, date, and clean main content.",
    agent=researcher,
    tools=[tool, scrape_tool],
    output_pydantic=ResearchOutput
)

analysis_task = Task(
    description=(
        "Analyze the provided news article text with the following sections:\n"
        "1. Core Claims — 3–5 main factual claims from the article.\n"
        "2. Language & Tone Analysis — describe and classify tone (neutral, emotional, persuasive, etc.).\n"
        "3. Potential Red Flags — list indicators of bias or weak reporting.\n"
        "4. Verification Questions — 3–4 questions the reader should ask to verify claims.\n"
        "BONUS: Perform Named Entity Recognition to identify key people, organizations, and locations.\n"
        "BONUS: Summarize the article from a hypothetical opposing viewpoint."
    ),
    expected_output="Structured analysis with core claims, tone analysis, red flags, verification questions, named entities, and opposing viewpoint.",
    agent=analyst,
    context=[research_task],
    output_pydantic=AnalysisOutput
)
