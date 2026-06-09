# Patrakaarita 📰

**Patrakaarita** is an AI-powered news article analysis system that leverages a **CrewAI multi-agent system** to extract, analyze, and objectively report on news content. Built with **Google Gemini 3.1 Flash-Lite** (free tier) for sophisticated reasoning and **Pydantic** for structured, validated outputs. The model is swappable via the `CREW_LLM` environment variable.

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
- **Primary LLM**: **Google Gemini 3.1 Flash-Lite** (free tier, via LiteLLM)
- **Fallback LLM**: OpenRouter DeepSeek Chat v3 (`:free`) — different provider, set via `CREW_LLM`
- **Web Frameworks**: FastAPI (Web API) & Streamlit (Dashboard)
- **Data Integrity**: Pydantic v2
- **Search Infrastructure**: Serper.dev API
- **Environment Management**: [astral-sh/uv](https://github.com/astral-sh/uv)

---

## 📋 Requirements

- **Python 3.10–3.12** (Streamlit Cloud runs 3.12; on Apple Silicon/Linux locally)
- **Google AI (Gemini) API Key** — free at [aistudio.google.com](https://aistudio.google.com/apikey), no credit card
- **Serper API Key** — free at [serper.dev](https://serper.dev) (for web search/extraction)
- **UV** installed on your system (for local runs)
- *(Optional)* an **OpenRouter** or **Groq** key only if you switch `CREW_LLM` to those providers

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
# --- REQUIRED ---
# Google AI Studio key for the default model (gemini/gemini-3.1-flash-lite).
# CrewAI routes through LiteLLM, which accepts EITHER of these — set both to the same
# value to be safe (when both are present LiteLLM uses GOOGLE_API_KEY).
GEMINI_API_KEY=your_google_ai_studio_key_here
GOOGLE_API_KEY=your_google_ai_studio_key_here
# Web search / scraping tool used by the researcher agent.
SERPER_API_KEY=your_serper_api_key_here

# --- OPTIONAL ---
# Override the model without editing code. Leave UNSET to use the default Gemini model.
# CREW_LLM=gemini/gemini-3.5-flash                          # another free Gemini model
# CREW_LLM=openrouter/deepseek/deepseek-chat-v3-0324:free   # different-provider fallback

# Only needed if CREW_LLM points to an openrouter/ model (otherwise leave unset):
# OPENROUTER_API_KEY=your_openrouter_key_here
# Only needed if CREW_LLM points to a groq/ model (not recommended — see note below):
# GROQ_API_KEY=your_groq_key_here
```

> **⚠️ Match the key to the model.** If you set `CREW_LLM` to an `openrouter/...` model you
> **must** also set `OPENROUTER_API_KEY`, and a `groq/...` model needs `GROQ_API_KEY`. A model
> string with no matching key is the #1 cause of `401 Unauthorized` errors.

> **Deploying on Streamlit Cloud?** Add the same variables under **Settings → Secrets** (TOML
> format). Streamlit exposes secrets as environment variables, so the app picks them up
> automatically. Reboot the app after editing Secrets.

**Streamlit Cloud → Settings → Secrets** (minimal, uses the default Gemini model):

```toml
GEMINI_API_KEY = "your_google_ai_studio_key_here"
GOOGLE_API_KEY = "your_google_ai_studio_key_here"
SERPER_API_KEY = "your_serper_api_key_here"
# Leave CREW_LLM unset to use the default gemini/gemini-3.1-flash-lite.
# To use the fallback instead, uncomment BOTH lines below:
# CREW_LLM = "openrouter/deepseek/deepseek-chat-v3-0324:free"
# OPENROUTER_API_KEY = "your_openrouter_key_here"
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

The default is **`gemini/gemini-3.1-flash-lite`** (Google AI Studio free tier). It was chosen specifically
for this workload: a single article analysis bursts **~25–60k tokens within ~30–60s** because CrewAI
re-sends the full article + agent backstories + tool schemas on every reasoning step. The binding limit is
therefore **tokens-per-minute (TPM)**, not requests-per-day — at 2–3 articles/day you never approach a
daily cap.

| Provider | Model | Free TPM | Free RPM | Burst-safe here? | Notes |
|----------|-------|----------|----------|------------------|-------|
| **Google** | **gemini-3.1-flash-lite** | **250k** | ~15–30 | ✅ ~4× TPM headroom | **Default.** GA, low deprecation risk |
| Google | gemini-3.5-flash | 250k | ~10 | ✅ | Works, but less RPM cushion |
| OpenRouter | deepseek-chat-v3-0324:free | n/a | 20 (shared) | ✅ | **Fallback** — different provider |
| Groq | llama-3.3-70b-versatile | 12k | 30 | ❌ 429 on burst | TPM < per-article burst |
| Groq | kimi-k2 / gpt-oss | 8–10k | 30–60 | ❌ 429 on burst | TPM too low for CrewAI's token pattern |

> **Why not Groq?** Every Groq free model caps at 6k–30k TPM, which is *below* a single article's
> ~50–60k-token burst, so it 429s on one article regardless of how few you run per day. Its smaller models
> (Llama-3 8B, Llama-4) also produce the malformed/`<tool_call>` XML responses that CrewAI cannot parse.

**To switch models, no code change is needed** — set the `CREW_LLM` environment variable (locally in `.env`
or in Streamlit Secrets):
```env
CREW_LLM=gemini/gemini-3.5-flash                          # alternative Gemini
# CREW_LLM=openrouter/deepseek/deepseek-chat-v3-0324:free  # different-provider fallback (set OPENROUTER_API_KEY)
```
The default and `temperature=1.0` (required by the Gemini 3 family) are configured in
[`agents.py`](agents.py); a `max_rpm=10` throttle in [`crew.py`](crew.py) guarantees you stay under the
free-tier request limit.

---

## 📝 License
MIT License. Created by [Karan Baid](https://github.com/Karan-Baid).

**Built with ❤️ using CrewAI, Google Gemini, and UV.**
