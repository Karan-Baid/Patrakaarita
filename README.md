# Patrakaarita 📰

**Patrakaarita** is an AI-powered news article analysis system that leverages a **CrewAI multi-agent system** to extract, analyze, and objectively report on news content. Built with **Google Gemini 2.5 Flash** for sophisticated reasoning and **Pydantic** for structured, validated outputs.

---

## ✨ Features

- **🤖 Intelligent Multi-Agent Architecture**: 
  - **Web Content Extractor**: Uses Serper-based search queries to find and cleanly extract article content, including title, author, and date.
  - **AI Critical Thinking Partner**: Analyzes claims, detects tone/bias, and generates verification questions without making subjective truth judgments.
- **📊 Structured & Validated Outputs**: Utilizing Pydantic models to ensure reports are clean, consistent, and free from LLM "mental chatter."
- **🌐 Dual Interface**: Supports both a sleek **FastAPI** web endpoint (with HTML/CSS frontend) and a modern **Streamlit** dashboard.
- **🛡️ Resilience**: Robust error handling for API rate limits and connection issues.
- **🔧 Modern Python Tooling**: Managed entirely with **UV** for lighting-fast dependency resolution and deterministic environments.

---

## 🏗️ Architecture

### Agents
1. **Web Content Extractor** (Researcher): Specialized in finding the needle in the haystack. Uses a search-based strategy to bypass complex HTML parsing issues and extract the raw signal from the noise of modern news sites.
2. **AI Critical Thinking Partner** (Analyst): A media literacy expert that breaks down text into factual claims, analyzes linguistic tone, identifies red flags (bias, omission), and provides actionable verification steps for the reader.

### Tech Stack
- **Orchestration**: [CrewAI](https://crewai.com) (Multi-agent workflows)
- **Primary LLM**: **Google Gemini 2.5 Flash** (via LiteLLM)
- **Secondary LLM**: Groq Llama 3.3 (Configuration supported)
- **Web Frameworks**: FastAPI (Web API) & Streamlit (Dashboard)
- **Data Integrity**: Pydantic v2
- **Search Infrastructure**: Serper.dev API
- **Environment Management**: [astral-sh/uv](https://github.com/astral-sh/uv)

---

## 📋 Requirements

- **Python 3.10+** (3.11+ recommended)
- **Google AI API Key** (for Gemini 2.5) or **Groq API Key**
- **Serper API Key** (for web searching/extraction)
- **UV** installed on your system

---

## 🚀 Quick Start

### 1. Project Setup

```bash
# Clone the repository
git clone https://github.com/Karan-Baid/Patrakaarita-main.git
cd Patrakaarita-main/Patrakaarita

# Initialize environment and install dependencies using UV
uv sync
```

### 2. Configure Environment

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key_here
SERPER_API_KEY=your_serper_api_key_here
# Optional:
GROQ_API_KEY=your_groq_api_key_here
```

### 3. Launch the Application

**Run the Streamlit Dashboard (Recommended):**
```bash
uv run streamlit run streamlit_app.py
```

**Run the FastAPI Web Server:**
```bash
uv run uvicorn web:app --reload
```
Navigate to `http://localhost:8000` to use the web interface.

**Run in CLI Mode:**
```bash
uv run python crew.py
```

---

## 🔧 How It Works (The "Signal" Strategy)

### Phase 1: Contextual Research
The **Web Content Extractor** doesn't just "scrape" a page. It uses a **Search-Driven Extraction** strategy:
- It treats the provided URL as a search query.
- Using **SerperDevTool**, it retrieves the indexed content of the article.
- This effectively bypasses many modern anti-bot detections and avoids "Extraction Errors" common in literal HTML parsers when handling JavaScript-heavy news sites (like Times of India or Indian Express).

### Phase 2: Structured Analysis
The **AI Critical Thinking Partner** processes the extracted text to generate:
- **Core Claims**: 3-5 high-level factual assertions.
- **Tone Analysis**: Objective classification of the language (e.g., "persuasive yet neutral").
- **Red Flags**: Specific indicators of bias, logical fallacies, or weak sourcing.
- **Verification Questions**: Empowering the user with specific questions to fact-check the article themselves.

---

## 📁 Project Structure

```text
Patrakaarita/
├── agents.py           # CrewAI Agent definitions & LLM configuration
├── tasks.py            # Task instructions & Pydantic output schemas
├── crew.py             # System orchestration & core logic
├── web.py              # FastAPI server implementation
├── streamlit_app.py    # Streamlit dashboard implementation
├── tools.py            # SerperDevTool initialization
├── pyproject.toml      # UV dependency & project configuration
├── templates/          # HTML templates for FastAPI
├── static/             # CSS & frontend assets
└── .env                # Private API keys (gitignored)
```

---

## ⚙️ Model Configuration

Current configuration uses **Gemini 2.5 Flash** as the default for its high reasoning capabilities and generous API limits.

| Provider | Model | Free Tier RPM | Status |
|----------|-------|---------------|--------|
| **Google** | **gemini-2.5-flash** | **10 RPM** | **Active** |
| Google | gemini-2.5-pro | 2 RPM | Optional |
| Groq | llama-3.3-70b | 30 RPM | Optional |

To switch models, edit `agents.py`:
```python
llm = "gemini/gemini-2.5-flash" # Current
# OR
llm = "groq/llama-3.3-70b-versatile" # Alternative
```

---

## 📝 License
MIT License. Created by [Karan Baid](https://github.com/Karan-Baid).

**Built with ❤️ using CrewAI, Google Gemini, and UV.**
