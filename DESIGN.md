# NewsGenie - System Design Document

**Version**: 2.0  
**Date**: February 23, 2026  
**Status**: Production Ready  
**Author**: AI Development Team

---

## Table of Contents

1. [System Overview](#system-overview)
2. [Architecture](#architecture)
3. [Component Details](#component-details)
4. [Data Flow](#data-flow)
5. [API Integration](#api-integration)
6. [UI/UX Design](#uiux-design)
7. [Technical Specifications](#technical-specifications)
8. [Error Handling](#error-handling)
9. [Deployment](#deployment)
10. [Future Enhancements](#future-enhancements)

---

## System Overview

### Purpose
NewsGenie is an AI-powered news research chatbot that leverages CrewAI agents and OpenAI's GPT-5 models to provide contextual news summaries across multiple categories (Technology, Finance, Sports) with real-time web search capabilities.

### Key Capabilities
- **Multi-Category News Research**: Simultaneously research across Technology, Finance, and Sports
- **Configurable LLM Models**: Support for GPT-5 variants (nano, mini, x-full)
- **Real-Time Search**: Integration with SerpAPI for current news retrieval
- **Flexible Input**: Accept category selection, contextual refinement, and custom search depth
- **Persistent History**: Track all research queries with full session history
- **Dual Interface**: Both web UI (Streamlit) and CLI support

### Target Users
- News analysts and researchers
- Business professionals
- Data-driven decision makers
- Students and academics
- General information seekers

---

## Architecture

### High-Level System Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    USER INTERFACE LAYER                      │
├──────────────────────────┬──────────────────────────────────┤
│                          │                                   │
│   Streamlit Web App      │      CLI Interface               │
│   (app.py)               │      (main.py)                   │
└──────────┬───────────────┴────────────────┬──────────────────┘
           │                                │
           └────────────────┬───────────────┘
                            │
                    ┌───────▼────────┐
                    │  Session State │
                    │  Management    │
                    └───────┬────────┘
                            │
           ┌────────────────▼────────────────┐
           │                                  │
      ┌────▼────┐                    ┌───────▼──────┐
      │  Input  │                    │  CrewAI      │
      │  Handler│                    │  Orchestration
      └────┬────┘                    └───────┬──────┘
           │                                  │
           │     ┌───────────────────────────▼──────────┐
           │     │                                       │
           │     │   Agent Framework                    │
           │     │   ┌──────────────────────────────┐  │
           │     │   │ News Research Agent          │  │
           │     │   │ - Role: News Researcher      │  │
           │     │   │ - Goal: Find latest news     │  │
           │     │   │ - Tools: Search, Analysis    │  │
           │     │   └──────────────────────────────┘  │
           │     └───────────────────────────┬──────────┘
           │                                 │
           └────────────────┬────────────────┘
                            │
           ┌────────────────▼──────────────────┐
           │   Tool Integration Layer          │
           ├──────────────┬─────────────────────┤
           │              │                      │
       ┌───▼────┐    ┌────▼─────┐        ┌─────▼──┐
       │SerpAPI │    │OpenAI    │        │ Output │
       │Search  │    │GPT-5     │        │Handler │
       └────────┘    └──────────┘        └────────┘
           │              │                      │
           └──────────────┼──────────────────────┘
                          │
                ┌─────────▼────────────┐
                │  Response Processing │
                │  & Formatting        │
                └──────────────────────┘
```

### Architecture Layers

#### 1. **Presentation Layer** (`UI/Front-end`)
- **Streamlit Web App** (`app.py`): Interactive web interface with real-time controls
- **CLI Interface** (`main.py`): Command-line tool for batch/automated processing
- **Session Management**: Maintain user state, history, and preferences

#### 2. **Control Layer** (`Input Handler`)
- Validates user inputs (categories, context, model selection)
- Constructs research topics from multi-category selection
- Manages configuration state (model, temperature, search depth)

#### 3. **Orchestration Layer** (`CrewAI`)
- Manages AI agent lifecycle
- Coordinates tool usage
- Handles task execution and completion
- Enforces sequential task processing

#### 4. **Tool Integration Layer** (`API Adapters`)
- **SerpAPI Search Tool**: Real-time web search with configurable result count
- **OpenAI Integration**: GPT-5 model access with API key management
- **Response Aggregation**: Combine search results and LLM output

#### 5. **Processing Layer** (`Output Handler`)
- Format LLM responses as markdown
- Structure research results
- Prepare data for storage and display

#### 6. **Persistence Layer** (`Session State`)
- Store research history
- Track query metadata
- Maintain user preferences (across session)

---

## Component Details

### 1. Streamlit Web Application (`app.py`)

**Purpose**: Interactive web interface for news research

**Key Components**:
```python
Components:
├── Page setup & branding
├── Configuration panel (black border)
│   ├── Multi-select categories (default: all 3)
│   ├── Model selector dropdown
│   ├── Temperature slider (disabled for GPT-5)
│   └── Search results number input (1-20, default 5)
├── Input section (red border)
│   └── Additional context text input
├── Action buttons
│   ├── Start Research (primary)
│   └── Clear History (secondary)
├── Results display section
│   ├── Query metadata display
│   ├── AI research response (markdown)
│   └── Expandable history
└── Session state management
```

**Technology Stack**:
- Framework: Streamlit v1.28+
- Styling: streamlit-extras for `stylable_container`
- State: `st.session_state` for persistence

**Key Functions**:
- `build_crew()`: Creates CrewAI agents with topic composition
- `display_results()`: Renders research output
- `update_history()`: Tracks research queries

### 2. CLI Application (`main.py`)

**Purpose**: Command-line interface for programmatic access

**Key Components**:
```python
Components:
├── Argument parser
│   ├── --category (multiple allowed, default: all)
│   ├── --topic (default: "AI Agents")
│   ├── --additional-context (optional)
│   ├── --model (default: gpt-5-nano)
│   ├── --temperature (auto-overridden to 1.0 for GPT-5)
│   └── --num-results (default: 5, max: 20)
├── Topic composition logic
│   └── Combines category + topic + context
├── Crew orchestration
│   ├── Agent setup
│   ├── Task definition
│   └── Execution with tracing disabled
└── Output formatting
    └── Console output with formatting
```

**Technology Stack**:
- Framework: argparse
- Execution: Direct CrewAI invocation
- Output: Formatted text/markdown

**Key Functions**:
- `parse_args()`: Command-line argument handling
- `build_crew()`: CrewAI setup
- `main()`: Orchestrates execution flow

### 3. CrewAI Agent System

**Agent Definition**:
```yaml
Agent:
  role: "News Research Agent"
  goal: "Find and synthesize latest news across specified categories"
  backstory: "Expert news researcher with deep knowledge of current events"
  tools: [SerpApiSearchTool]
  verbose: true
  allow_delegation: false
```

**Task Definition**:
```yaml
Task:
  description: "Research news in {categories} about {topic}"
  expected_output: "Comprehensive news summary with key findings"
  agent: NewsResearchAgent
```

**Execution Flow**:
1. Receive research topic (categories + topic + context)
2. Execute SerpAPI search
3. Process results with GPT-5
4. Generate markdown summary
5. Return formatted response

### 4. SerpAPI Integration

**Tool: SerpApiSearchTool**

**Configuration**:
```python
class SerpApiSearchTool(BaseTool):
    name: str = "google_search"
    description: str = "Search the internet for current information"
    num_results: int = 5  # Configurable 1-20
```

**Features**:
- Real-time web search
- Configurable result count
- Automatic query construction
- JSON response handling

**API Endpoint**:
- Base: `https://serpapi.com/search`
- Parameters: `api_key`, `q` (query), `num` (result count)
- Rate limits: Standard SerpAPI tier

### 5. OpenAI GPT-5 Integration

**Model Support**:
- `gpt-5-nano`: Fast, suitable for summaries (~2B parameters equivalent)
- `gpt-5-mini`: Balanced performance (~7B parameters equivalent)
- `gpt-5x-full`: Most capable (~70B+ parameters equivalent)

**Temperature Handling**:
- **Standard models**: User adjustable 0.0-1.0
- **GPT-5 models**: Locked to 1.0 (API constraint)
- **Auto-detection**: Check model name prefix to determine locking

**Implementation**:
```python
if model.startswith("gpt-5"):
    temperature = 1.0  # Force for GPT-5
    slider_disabled = True
```

**API Configuration**:
- Base model: OpenAI API (`openai>=1.0.0`)
- Authentication: OPENAI_API_KEY from `.env`
- Timeout: 60 seconds default
- Retry policy: Automatic exponential backoff

---

## Data Flow

### Research Execution Flow

```
User Input
  │
  ├─ Categories: [Technology, Finance, Sports] (multi-select)
  ├─ Additional Context: "AI agents" (optional text)
  ├─ Model: gpt-5-nano (dropdown)
  ├─ Search Results: 5 (number input)
  └─ Temperature: 1.0 (auto-set for GPT-5)
  │
  ▼
Topic Composition
  │
  ├─ Format: "{Category1}, {Category2}, {Category3} - {Additional Context}"
  ├─ Example: "Technology, Finance, Sports - AI agents"
  └─ Store in session state
  │
  ▼
CrewAI Orchestration
  │
  ├─ Create Agent with composed topic
  ├─ Create Task description from topic
  └─ Execute crew.kickoff()
  │
  ▼
SerpAPI Search
  │
  ├─ Query: Composed research topic
  ├─ Num Results: Config value (1-20)
  ├─ API Call: google_search_results
  └─ Response: JSON with search results
  │
  ▼
LLM Processing
  │
  ├─ Model: Selected GPT variant
  ├─ Temperature: 1.0 for GPT-5
  ├─ Context: Search results + agent instructions
  └─ Prompt: "Summarize and synthesize..."
  │
  ▼
Response Generation
  │
  ├─ Format: Markdown with bullet points
  ├─ Structure: Facts, insights, implications
  └─ Metadata: Categories used, context applied
  │
  ▼
Display & Storage
  │
  ├─ Show in results section
  ├─ Add to expandable history
  ├─ Format: "### 💬 Query" + "### 🤖 Response"
  └─ Update session state
  │
  ▼
Ready for Next Query
  └─ User can modify settings and research again
```

### Data Structure: Research Record

```python
{
    "timestamp": "2026-02-23T14:30:45Z",
    "categories": ["Technology", "Finance", "Sports"],
    "context": "AI agents",
    "model": "gpt-5-nano",
    "temperature": 1.0,
    "num_results": 5,
    "research_topic": "Technology, Finance, Sports - AI agents",
    "search_results": [...],
    "response": "# News Summary\n...",
    "duration_seconds": 8.5
}
```

---

## API Integration

### 1. SerpAPI Search API

**Endpoint**: `https://serpapi.com/search`

**Method**: GET

**Request Parameters**:
```
api_key: str (from environment)
q: str (search query - composed research topic)
num: int (1-20, number of results desired)
```

**Response Format**:
```json
{
  "search_results": [
    {
      "position": 1,
      "title": "Article Title",
      "link": "https://example.com",
      "snippet": "Article preview text"
    },
    ...
  ],
  "knowledge_graph": {...},
  "related_searches": [...]
}
```

**Error Handling**:
- 401: Invalid API key
- 429: Rate limit exceeded
- 503: Service unavailable
- Fallback: Return cached results or default message

### 2. OpenAI GPT-5 API

**Endpoint**: OpenAI Chat Completions API

**Method**: POST via `openai` SDK

**Request Body**:
```json
{
  "model": "gpt-5-nano | gpt-5-mini | gpt-5x-full",
  "messages": [
    {"role": "system", "content": "You are a news researcher..."},
    {"role": "user", "content": "Summarize news about X"}
  ],
  "temperature": 1.0,
  "max_tokens": 2000
}
```

**Response Format**:
```json
{
  "id": "chatcmpl-...",
  "object": "chat.completion",
  "created": 1708686645,
  "model": "gpt-5-nano",
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "Here's the latest news..."
      }
    }
  ],
  "usage": {
    "prompt_tokens": 125,
    "completion_tokens": 547,
    "total_tokens": 672
  }
}
```

**Error Handling**:
- 401: Invalid API key
- 429: Rate limit exceeded
- 500: Server error
- Retry strategy: Exponential backoff (1s, 2s, 4s)

### 3. Environment Configuration

**Required Environment Variables**:
```env
OPENAI_API_KEY=sk-...
SERPAPI_API_KEY=...
```

**Optional**:
```env
OPENAI_API_BASE=https://api.openai.com/v1  # For custom endpoints
LOG_LEVEL=INFO
```

---

## UI/UX Design

### Layout Architecture

#### 1. Header Section
- **Title**: "📰 NewsGenie – An AI-Powered Information and News Assistant"
- **Subtitle**: "Get the latest news and insights across Technology, Finance, and Sports!"
- **Styling**: Bold, prominent, centered

#### 2. Configuration Panel (Black Border)
- **Border**: 3px solid #000000
- **Padding**: 20px
- **Layout**: 4 columns (equal width)

**Column 1: Category Selection**
- Type: Multi-select dropdown
- Options: Technology, Finance, Sports
- Default: All three checked
- Icon: 📂
- Label: "Select News Category"

**Column 2: Model Selection**
- Type: Single-select dropdown
- Options: gpt-5-nano, gpt-5-mini, gpt-5x-full
- Default: gpt-5-nano
- Icon: 🤖
- Label: "Select Model"

**Column 3: Temperature Control**
- Type: Slider (0.0 - 1.0) OR locked display
- Default: 0.5 (for non-GPT-5)
- Icon: 🌡️
- Label: "Temperature"
- **GPT-5 Special**: Slider disabled, shows "LOCKED = 1.0"

**Column 4: Search Results Count**
- Type: Number input (1-20)
- Default: 5
- Icon: 🔢
- Label: "Search Results"

#### 3. Input Section (Red Border)
- **Border**: 2px solid #FF0000
- **Padding**: 15px
- **Width**: Full

**Additional Context Input**
- Type: Text input field
- Placeholder: "Add specific topics, keywords, or context..."
- Optional: Yes
- Icon: 📝
- Label: "Additional Context"

#### 4. Action Buttons
- **Layout**: Horizontal, left-aligned
- **Spacing**: 16px between buttons

**Start Research Button**
- Icon: 🚀
- Label: "Start Research"
- Style: Primary (blue/accent)
- Action: Execute build_crew() and display results

**Clear History Button**
- Icon: 🗑️
- Label: "Clear History"
- Style: Secondary (gray)
- Action: Reset st.session_state

#### 5. Results Section
- **Header**: "Top News Search Results Summarized below"
- **Styling**: Markdown headers (###)

**Query Display Block**:
```markdown
### 💬 Query
Category: Tech, Finance, Sports | Context: AI agents
```

**Response Display Block**:
```markdown
### 🤖 Research Response
[Full markdown formatted response]
```

**History Expander**:
- Header: "📜 Full Research History (N queries)"
- Content: Reverse chronological list of past queries
- Each item: Clickable with full details

#### 6. Footer
- **Text**: "Powered by CrewAI, OpenAI, and SerpAPI | NewsGenie v2.0"
- **Styling**: Centered, gray text, separator line above

### Color Scheme

| Element | Color | Hex | Use |
|---------|-------|-----|-----|
| Primary Button | Blue | #0080FF | Start Research |
| Secondary Button | Gray | #CCCCCC | Clear History |
| Config Border | Black | #000000 | Container |
| Input Border | Red | #FF0000 | Text input |
| Info Box BG | Light Blue | #E8F4F8 | Messages |
| Text | Black | #000000 | Standard |
| Success | Green | #00AA00 | Status |
| Error | Red | #CC0000 | Alerts |

### Responsive Design

**Desktop (>1200px)**:
- 4-column config panel
- Full-width layout
- Comfortable spacing

**Tablet (600-1200px)**:
- 2x2 column config panel
- Responsive button sizing
- Maintained functionality

**Mobile (<600px)**:
- Single-column layout
- Stacked controls
- Touch-friendly buttons
- Full-width inputs

---

## Technical Specifications

### System Requirements

**Hardware**:
- CPU: Dual-core minimum (4-core recommended)
- RAM: 4GB minimum (8GB recommended)
- Storage: 500MB for application and dependencies
- Network: Stable internet connection required

**Software**:
- Python: 3.8 or higher
- OS: Windows, macOS, or Linux
- Browser: Modern browser for Streamlit (Chrome, Firefox, Safari, Edge)

### Dependencies

**Core Runtime**:
```
python>=3.8
streamlit>=1.28.0
streamlit-extras>=0.3.0
crewai>=0.30.0
openai>=1.0.0
python-dotenv>=1.0.0
```

**LLM & AI**:
```
langchain>=0.1.0
langchain-core>=0.1.0
langchain-openai>=0.1.0
langchain-community>=0.0.0
tiktoken>=0.5.0
```

**APIs**:
```
google-search-results>=2.4.2
requests>=2.31.0
pydantic>=2.0.0
```

**Utilities**:
```
tabulate>=0.9.0
```

### Performance Targets

| Metric | Target | Notes |
|--------|--------|-------|
| Startup Time | 2-3s | Streamlit app initialization |
| Research Time | 5-20s | Depends on model and result count |
| API Response | <2s | SerpAPI search |
| LLM Response | 3-15s | GPT-5 completion |
| UI Responsiveness | <500ms | Control interactions |
| Memory Usage | <500MB | Runtime memory footprint |
| API Rate Limit | 10 req/min | SerpAPI standard tier |

### Scalability Considerations

**Single User**:
- Current architecture handles single-user research efficiently
- Session state manages history in memory

**Multiple Users** (Future):
- Implement backend database for history persistence
- Use connection pooling for API calls
- Add caching layer for common queries
- Consider distributed agent execution

---

## Error Handling

### Error Categories & Responses

#### 1. Configuration Errors

**Missing API Keys**:
```python
if not OPENAI_API_KEY or not SERPAPI_API_KEY:
    st.error("❌ API keys not found. Create .env file with:")
    st.code("OPENAI_API_KEY=...\nSERPAPI_API_KEY=...")
    return
```

**Invalid Category Selection**:
```python
if not categories:
    categories = ["Technology", "Finance", "Sports"]  # Revert to default
```

#### 2. API Errors

**SerpAPI Failures**:
```python
try:
    results = search_tool.run(query)
except Exception as e:
    st.warning(f"⚠️ Search returned limited results: {str(e)}")
    return "Unable to fetch current news. Please try again."
```

**OpenAI API Errors**:
```python
try:
    response = client.chat.completions.create(...)
except openai.RateLimitError:
    st.error("❌ Rate limit exceeded. Please wait before trying again.")
except openai.InvalidRequestError as e:
    st.error(f"❌ Invalid request: {str(e)}")
```

#### 3. User Input Errors

**Invalid Temperature** (Should not occur due to UI constraints):
```python
# GPT-5 temperature always fixed to 1.0
if model.startswith("gpt-5"):
    temperature = 1.0
```

**Invalid Search Results Count**:
```python
num_results = max(1, min(20, num_results))  # Clamp to 1-20
```

### Error Recovery Strategies

1. **Automatic Retries**: API calls retry on timeout with exponential backoff
2. **Graceful Degradation**: Show partial results if search fails
3. **User Feedback**: Clear error messages with suggested actions
4. **Logging**: Log all errors for debugging (level: INFO)

---

## Deployment

### Development Environment

**Setup**:
```bash
# Clone repository
cd NewsGenie

# Create virtual environment
python -m venv .venv
.venv\Scripts\Activate.ps1  # Windows
source .venv/bin/activate   # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Create .env file
echo "OPENAI_API_KEY=your_key_here" > .env
echo "SERPAPI_API_KEY=your_key_here" >> .env
```

**Running**:
```bash
# Streamlit (recommended for development)
python -m streamlit run app.py

# CLI (batch processing)
python main.py --category Technology --topic "AI Agents"
```

### Production Deployment

**Option 1: Streamlit Cloud**
```bash
# Push to GitHub
git push origin main

# Deploy via Streamlit Cloud dashboard
# https://share.streamlit.io
```

**Option 2: Docker Container**
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
ENV OPENAI_API_KEY=${OPENAI_API_KEY}
ENV SERPAPI_API_KEY=${SERPAPI_API_KEY}
EXPOSE 8501
CMD ["streamlit", "run", "app.py"]
```

**Option 3: Self-Hosted Server**
```bash
# Install systemd service
sudo cp newsgenie.service /etc/systemd/system/
sudo systemctl enable newsgenie
sudo systemctl start newsgenie
```

### Environment Configuration (Production)

**Security**:
- Store API keys in secure vault (not in code)
- Use environment variables or secrets management
- Rotate keys regularly
- Enable API key restrictions (IP whitelist)

**Monitoring**:
- Track API usage and costs
- Monitor error rates
- Log all requests
- Set up alerts for failures

**Scaling**:
- Use load balancer for multiple instances
- Implement caching for common queries
- Add database for persistent history
- Consider batch processing queue

---

## Future Enhancements

### Phase 2 (Planned)

1. **Advanced Filtering**
   - Date range selection (last 24h, week, month)
   - Source filtering (only from reputable sources)
   - Sentiment analysis (positive, negative, neutral)

2. **Comparative Analysis**
   - Side-by-side category comparison
   - Trend analysis over time
   - Impact assessment

3. **Export Capabilities**
   - PDF report generation
   - CSV data export
   - Email delivery of summaries

4. **User Accounts**
   - Persistent user profiles
   - Saved searches and preferences
   - Research history across sessions
   - API key management

5. **Advanced Integration**
   - Additional LLM providers (Anthropic, Cohere)
   - More search sources (Google News API, NewsAPI)
   - Slack/Teams integration
   - Webhook support

### Phase 3 (Long-term)

1. **Machine Learning**
   - Custom model fine-tuning
   - Personalized news ranking
   - Topic clustering

2. **NLP Enhancement**
   - Named entity recognition
   - Key phrase extraction
   - Automatic summarization improvement

3. **Collaboration Features**
   - Multi-user research sessions
   - Team workspace
   - Comment threads

4. **Analytics Dashboard**
   - Research activity metrics
   - Cost tracking
   - Performance analytics

---

## Appendix

### A. File Structure

```
NewsGenie/
├── app.py                      # Streamlit web application
├── main.py                     # CLI application
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables (create locally)
├── .gitignore                  # Git ignore rules
├── README.md                   # User guide
├── QUICKSTART.md               # Quick start guide
├── FEATURES.md                 # Feature documentation
├── LAYOUT_GUIDE.md             # UI layout reference
└── DESIGN.md                   # This file
```

### B. Configuration Reference

**app.py Configuration**:
```python
MODEL_OPTIONS = ["gpt-5-nano", "gpt-5-mini", "gpt-5x-full"]
CATEGORY_OPTIONS = ["Technology", "Finance", "Sports"]
DEFAULT_MODEL = "gpt-5-nano"
DEFAULT_CATEGORIES = ["Technology", "Finance", "Sports"]
DEFAULT_TEMPERATURE = 0.5
DEFAULT_NUM_RESULTS = 5
MIN_RESULTS = 1
MAX_RESULTS = 20
```

**main.py Configuration**:
```python
DEFAULT_TOPIC = "AI Agents"
DEFAULT_MODEL = "gpt-5-nano"
DEFAULT_NUM_RESULTS = 5
PROCESS_TYPE = sequential
VERBOSE = True
TRACING = False
```

### C. Glossary

| Term | Definition |
|------|-----------|
| **CrewAI** | Multi-agent orchestration framework |
| **Agent** | Autonomous AI unit with specific role and tools |
| **Task** | Discrete work unit assigned to an agent |
| **Tool** | Interface for agents to interact with external systems |
| **SerpAPI** | Third-party API for web search |
| **LLM** | Large Language Model (GPT-5) |
| **Streamlit** | Python framework for data/ML web apps |
| **Session State** | User-specific data persisted during Streamlit session |

---

**Document Status**: Approved for Production  
**Last Reviewed**: February 23, 2026  
**Next Review**: August 23, 2026
