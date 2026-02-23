# NewsGenie - AI News Research Chatbot

NewsGenie is an AI-powered news research chatbot that provides the latest insights across Technology, Finance, and Sports categories using CrewAI and SerpAPI.

## Features

- � **Multi-Category Selection**: Choose one or multiple news categories (Technology, Finance, Sports) - defaults to all
- 📝 **Additional Context**: Add specific keywords or topics for highly targeted news research
- 🎨 **Professional UI**: Black-bordered configuration panel with red-bordered input fields
- 📊 **Research History**: Track all your news research queries in expandable history
- ⚙️ **Configurable Settings**: Adjust LLM model, temperature (GPT-5 fixed at 1.0), and search result count
- 🚀 **One-Click Research**: Simple button-triggered research execution

## Prerequisites

- Python 3.8 or higher
- OpenAI API Key (for GPT-5 models)
- SerpAPI API Key
- Virtual environment (.venv recommended)

## Installation

1. Create and activate virtual environment:
```bash
python -m venv .venv
.venv\Scripts\Activate.ps1  # On Windows PowerShell
# or
source .venv/bin/activate  # On macOS/Linux
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create `.env` file in NewsGenie directory:
```env
OPENAI_API_KEY=your_openai_api_key_here
SERPAPI_API_KEY=your_serpapi_api_key_here
```

## Running the Application

### Streamlit Web App (Recommended)
```bash
python -m streamlit run NewsGenie/app.py
```
Opens at `http://localhost:8501`

### Command Line Interface
```bash
# Run with defaults (all categories)
python NewsGenie/main.py

# With specific categories
python NewsGenie/main.py --category Technology Finance --topic "AI Agents"

# With additional context
python NewsGenie/main.py --category Sports --topic "NBA" --additional-context "playoffs 2024"

# Full options example
python NewsGenie/main.py \
  --category Technology Finance \
  --topic "AI Agents" \
  --additional-context "Europe regulations" \
  --model gpt-5-nano \
  --num-results 10
```

## CLI Options

- `--category`: One or more categories (Technology, Finance, Sports) - defaults to all if omitted
- `--topic`: Research topic (default: "AI Agents")
- `--additional-context`: Additional targeting context for the search
- `--model`: LLM model to use (default: gpt-5-nano)
- `--temperature`: Temperature parameter (note: GPT-5 models auto-set to 1.0)
- `--num-results`: Number of search results (default: 5, max: 20)

## UI Components

### Configuration Section (Black Border)
- **Select News Category**: Multi-select dropdown (all categories selected by default)
- **Select Model**: Choose from gpt-5-nano, gpt-5-mini, gpt-5x-full
- **Temperature**: Slider (disabled for GPT-5 models, auto-set to 1.0)
- **Search Results**: Number input (1-20, default 5)

### Input Fields (Red Border)
- **Additional Context**: Optional text input for targeted refinement

### Action Buttons
- **Start Research**: Triggers news research with current settings
- **Clear History**: Resets all messages and research history

### Results Display
- Shows research topic, selected categories, and AI-generated news summary
- Expandable full research history with chronological query tracking

## Troubleshooting

**API Key Errors**
- Verify `.env` file exists in NewsGenie directory
- Ensure keys are valid and not expired
- Check key format (no extra quotes or spaces)

**Streamlit Issues**
```bash
# Reinstall if needed
pip uninstall streamlit streamlit-extras -y
pip install streamlit streamlit-extras

# Alternative port
python -m streamlit run NewsGenie/app.py --server.port 8502
```

**Temperature Error (GPT-5)**
- GPT-5 models only support temperature=1.0
- App automatically enforces this; slider is disabled for these models

## Tech Stack

- **Streamlit** (v1.54+): Web UI framework
- **CrewAI**: AI agent orchestration framework
- **OpenAI**: GPT-5 language models
- **SerpAPI**: Real-time web search API
- **Python 3.8+**: Core runtime

## Project Structure

```
NewsGenie/
├── app.py                 # Streamlit chatbot application
├── main.py               # CLI application
├── requirements.txt      # Python dependencies
├── README.md            # This file
├── QUICKSTART.md        # Quick start guide
├── FEATURES.md          # Feature documentation
├── LAYOUT_GUIDE.md      # UI layout documentation
└── .env                 # API keys (create this file)
```

## Version

- **NewsGenie v2.0** (February 2026)
- Multi-category support
- GPT-5 model compatibility
- Configurable search results
- Streamlined UI with professional styling

## License

Created with ❤️ using CrewAI, OpenAI, and SerpAPI

---

**Last Updated**: February 23, 2026
