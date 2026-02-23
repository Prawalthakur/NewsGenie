# Quick Start Guide - NewsGenie Streamlit Chatbot

## 🚀 Installation & Setup

### First Time Setup
```bash
# Activate virtual environment
.venv\Scripts\Activate.ps1  # Windows PowerShell
# or
source .venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r requirements.txt
```

## 🎬 Running the App

```bash
python -m streamlit run NewsGenie/app.py
```

App opens automatically at `http://localhost:8501`

## 📋 How to Use the Web App

### 1. Configure Settings (Black Border Box)
- **Select News Category**: Multi-select dropdown
  - Default: All categories (Technology, Finance, Sports) selected
  - Can choose specific categories or leave all selected
- **Select Model**: Choose from gpt-5-nano (default), gpt-5-mini, gpt-5x-full
- **Temperature**: Slider (auto-disabled and fixed at 1.0 for GPT-5 models)
- **Search Results**: Number input, 1-20 (default: 5)

### 2. Add Context (Optional, Red Border)
- **Additional Context**: Refine your search with specific topics
  - Examples: "AI agents", "cryptocurrency regulation", "NBA playoffs"

### 3. Execute Research
- Click **🚀 Start Research** button
- App researches selected categories + context using CrewAI
- Results display below

## 💡 Usage Examples

### Multi-Category News
1. **Categories**: Technology, Finance, Sports (default)
2. **Context**: "latest breakthroughs"
3. **Result**: News across all three categories

### Focused Technology News
1. **Categories**: Technology only
2. **Context**: "AI agents and LLMs"
3. **Result**: Technology news focused on AI/LLMs

### Finance Deep Dive
1. **Categories**: Finance only
2. **Context**: "cryptocurrencies and regulation"
3. **Search Results**: 10
4. **Result**: Detailed finance news on crypto/regulation

## 🔧 CLI Usage (Alternative)

```bash
# Default (all categories)
python NewsGenie/main.py

# Specific categories
python NewsGenie/main.py --category Technology Finance

# With topic and context
python NewsGenie/main.py --category Sports --topic "NBA" --additional-context "playoffs"

# Full customization
python NewsGenie/main.py \
  --category Technology \
  --topic "AI Agents" \
  --additional-context "enterprise applications" \
  --model gpt-5-mini \
  --num-results 8
```

## ⚙️ Configuration Details

### Categories
- **Technology**: AI, software, hardware, cybersecurity, startups
- **Finance**: Markets, crypto, banking, economics, investments
- **Sports**: All major sports, leagues, teams, athletes

### Models
- **gpt-5-nano**: Fastest, good for quick summaries
- **gpt-5-mini**: Balanced speed/quality (recommended)
- **gpt-5x-full**: Most capable, slower

### Temperature
- GPT-5 models: Fixed at 1.0 (only supported value)
- Slider is automatically disabled for safety

### Search Results
- Range: 1-20 results
- Default: 5 results
- More = deeper research but slower

## 📊 Understanding Results

**Research Results Section** shows:
- **Research Topic**: Categories + context used for search
- **Categories**: Which news categories were researched
- **Context**: Additional targeting context
- **Response**: AI-generated news summary with insights
- **Full History**: Expandable list of all past queries

## 🎯 Troubleshooting

**App won't start**
```bash
# Check dependencies
pip install -r requirements.txt

# Try with Python module runner
python -m streamlit run NewsGenie/app.py
```

**API errors (401/403)**
- Verify `.env` file in NewsGenie folder
- Check `OPENAI_API_KEY` and `SERPAPI_API_KEY` are valid

**Port 8501 in use**
```bash
python -m streamlit run NewsGenie/app.py --server.port 8502
```

**Slow performance**
- Reduce search results (default 5 is good)
- Use gpt-5-nano model
- Reduce additional context text length

## 💪 Pro Tips

1. **Specific context = Better results**: More targeted context produces more relevant news
2. **Category selection**: Leave default (all) for broad overview, choose specific for focused search
3. **History tracking**: Expandable history shows all past searches for reference
4. **Clear button**: Use to start fresh session without reloading app
5. **Model choice**: For quick checks use nano, for analysis use x-full

## 📋 CLI Options Reference

```
--category [Technology|Finance|Sports]   Multiple allowed, defaults to all
--topic TEXT                              Research topic (default: "AI Agents")
--additional-context TEXT                 Optional refinement context
--model [gpt-5-nano|gpt-5-mini|gpt-5x-full]  Model selection (default: gpt-5-nano)
--temperature FLOAT                       0.0-1.0 (note: auto-overridden to 1.0 for GPT-5)
--num-results INT                         1-20 search results (default: 5)
```

---

**Happy news researching!** 📰 ✨
