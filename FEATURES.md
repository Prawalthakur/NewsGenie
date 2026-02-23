# NewsGenie - Feature Overview & Updates

## 📊 Current Features (v2.0 - Feb 2026)

### 🎨 UI Components
- **Streamlit Web Interface**: Modern, responsive design
- **Black-Bordered Configuration Box**: Professional styling for all four controls
- **Red-Bordered Input Fields**: Distinct styling for context input
- **One-Click Research**: Simple "Start Research" button execution
- **Expandable History**: Full query tracking and results history

### 🔧 Configuration Controls
1. **Multi-Select Categories**
   - Technology, Finance, Sports
   - Default: All three selected
   - Can deselect to none (reverts to all)

2. **Model Selection**
   - gpt-5-nano (default, fastest)
   - gpt-5-mini (balanced)
   - gpt-5x-full (most capable)

3. **Temperature Control**
   - Slider 0.0-1.0 for GPT-4/legacy models
   - DISABLED for GPT-5 (auto-set to 1.0)
   - Visual indication when disabled

4. **Search Results Count**
   - Number input 1-20
   - Default: 5
   - Affects depth of research

### 📝 Input Fields
- **Additional Context**: Optional text field for search refinement
- Supports keywords, phrases, time ranges, entity names

### 🚀 Action Buttons
- **Start Research**: Initiates CrewAI research pipeline
- **Clear History**: Resets messages and research history

### 📊 Results Display
- Shows research topic (categories + context)
- Displays full AI-generated news summary
- Expandable research history with chronological ordering

## 🔄 Recent Changes (v1.0 → v2.0)

| Feature | v1.0 | v2.0 | Change |
|---------|------|------|--------|
| Category Selection | Single dropdown | Multi-select | User can choose multiple or all |
| Default Categories | None | All three | Starts with full coverage |
| User Query Input | Required text area | Removed | Not needed; use category+context |
| Research Trigger | Auto on query | Button click | More deliberate execution |
| Configuration UI | Sidebar | Main panel | More visible, easier access |
| Border Styling | HTML div | Stylable container | More reliable rendering |
| Input Styling | None | Red border | Clear visual distinction |
| Search Results | Fixed 5 | Configurable 1-20 | More research control |
| Temperature | Always adjustable | Disabled for GPT-5 | Safety/compliance |
| Tracing | Enabled | Disabled | Cleaner logs, faster |
| Additional Context | Optional | Still optional | Same functionality |

## ✨ New in v2.0

1. **Multi-Category Support**
   - Select multiple categories simultaneously
   - Defaults to all three for broader coverage
   - User can customize combination

2. **Configurable Search Depth**
   - Control number of search results (1-20)
   - Affects research thoroughness
   - Default balanced at 5

3. **Professional UI Styling**
   - Black border around configuration controls
   - Red border around text inputs
   - Better visual hierarchy

4. **CLI Additional Context Support**
   - `--additional-context` argument
   - Combines with category and topic
   - Example: `--additional-context "Europe policy"`

5. **Automatic GPT-5 Temperature Handling**
   - Detects GPT-5 models
   - Auto-disables temperature slider
   - Forces temperature = 1.0 (only supported value)

6. **Removed Obsolete Features**
   - "`Your Research Query`" text area (replaced by category+context)
   - Query validation check
   - Redundant message tracking

## 📋 Use Case Scenarios

### Scenario 1: Broad News Overview
**Settings:**
- Categories: All (default)
- Context: Empty
- Model: gpt-5-nano
- Results: 5

**Result:** Quick overview of latest news across all three categories

### Scenario 2: Focused Technology Research
**Settings:**
- Categories: Technology only
- Context: "AI agents and LLMs"
- Model: gpt-5-mini
- Results: 8

**Result:** Deep-dive into specific technology topic

### Scenario 3: Comprehensive Multi-Category Deep Dive
**Settings:**
- Categories: Technology, Finance
- Context: "AI regulation and markets"
- Model: gpt-5x-full
- Results: 15

**Result:** Comprehensive research across related categories

## 🚀 Performance Metrics

- **Startup Time**: ~2-3 seconds
- **Research Time**: 5-20 seconds (depends on model, results count)
- **Default Config**: Optimized for speed (nano model, 5 results)
- **Tracing**: Disabled for ~30% faster execution
- **UI Responsiveness**: Interactive controls update instantly

## 🔐 Model Support

### GPT-5 Series (Current)
- gpt-5-nano ✅ Full support
- gpt-5-mini ✅ Full support
- gpt-5x-full ✅ Full support

**Note**: Temperature locked at 1.0 (API constraint)

## 📱 Interface Modes

### Streamlit Web App
- Rich visual interface
- Real-time feedback
- Persistent history
- Browser-based anywhere

### CLI Mode
- Programmatic control
- Batch processing
- Scripting support
- Headless execution

## ⬅️ Backwards Compatibility

- ✅ CLI interface maintained
- ✅ API keys same format
- ✅ Research output compatible
- ⚠️ CLI args expanded (--category, --additional-context new)
- ⚠️ Web UI redesigned (better UX)

## 🏗️ Technical Improvements

1. **CrewAI Integration**
   - Proper topic composition
   - Enhanced agent instructions
   - Better task descriptions

2. **Error Handling**
   - API key validation
   - Graceful error messages
   - Automatic fallbacks

3. **Code Quality**
   - Type hints throughout
   - Better code organization
   - Clear separation of concerns

4. **Performance Optimization**
   - Tracing disabled
   - Streamlined Crew configs
   - Efficient search result processing

---

**Version**: NewsGenie v2.0 (February 2026)
**Last Updated**: February 23, 2026
