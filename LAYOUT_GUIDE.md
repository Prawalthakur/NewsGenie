# NewsGenie UI Layout Guide (v2.0)

## Layout Architecture

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  📰 NewsGenie – An AI-Powered Information and News Assistant              │
├──────────────────────────────────────────────────────────────────────────────┤
│  Get the latest news and insights across Technology, Finance,             │
│  and Sports!                                                               │
├──────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ⚙️ Configuration                                                          │
│  ┌─────────────────────────────────────────────────────────────┐           │
│  │ ┌──────────────────┬──────────────────┬────────┬──────────┐ │           │
│  │ │ 📂 Category      │ 🤖 Model         │ Temp   │ Results  │ │           │
│  │ │ ☑ Tech          │ gpt-5-nano       │ LOCKED │ 5        │ │           │
│  │ │ ☑ Finance       │                  │ = 1.0  │ [slider] │ │           │
│  │ │ ☑ Sports        │                  │(GPT-5) │          │ │           │
│  │ └──────────────────┴──────────────────┴────────┴──────────┘ │           │
│  └─────────────────────────────────────────────────────────────┘           │
│                                                                              │
│  📝 Additional Context (Optional, Red Border)                              │
│  ┌─────────────────────────────────────────────────────────────┐           │
│  │ [AI agents, policy updates, ...]                            │           │
│  └─────────────────────────────────────────────────────────────┘           │
│                                                                              │
│  ┌──────────────────────────┐ ┌──────────────────────┐                    │
│  │ 🚀 Start Research        │ │ 🗑️ Clear History    │                    │
│  └──────────────────────────┘ └──────────────────────┘                    │
├──────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  Top News Search Results Summarized below                                  │
│                                                                              │
│  ### 💬 Query                                                               │
│  ┌────────────────────────────────────────────────────────────┐            │
│  │ Technology, Finance, Sports - AI agents                     │            │
│  │ 📂 Category: Tech,Finance,Sports | Ctx: AI agents         │            │
│  └────────────────────────────────────────────────────────────┘            │
│                                                                              │
│  ### 🤖 Research Response                                                    │
│  ┌────────────────────────────────────────────────────────────┐            │
│  │ • Breaking news item 1                                      │            │
│  │ • Breaking news item 2                                      │            │
│  │ • Breaking news item 3                                      │            │
│  │ [Full markdown formatted response...]                       │            │
│  └────────────────────────────────────────────────────────────┘            │
│                                                                              │
│  ▼ 📜 Full Research History (3 queries)                                     │
│    Query 1: Technology - AI Agents [expanded]                              │
│    Query 2: Finance - Cryptocurrencies [collapsed]                         │
│    Query 3: Sports - NBA [collapsed]                                       │
│                                                                              │
├──────────────────────────────────────────────────────────────────────────────┤
│  Powered by CrewAI, OpenAI, and SerpAPI | NewsGenie v2.0                  │
└──────────────────────────────────────────────────────────────────────────────┘
```

## Component Details

### Header Section
- **Title**: 📰 NewsGenie – An AI-Powered Information and News Assistant
- **Subtitle**: Get the latest news and insights across Technology, Finance, and Sports!
- **Styling**: Bold, prominent placement at top

### Configuration Panel (Black Border)
**Status**: Visible, professional 3px black border

#### Column 1: Category Selection
- **Widget**: Multi-select dropdown
- **Options**: Technology, Finance, Sports
- **Default**: All three selected
- **Behavior**: If deselected to none, reverts to all
- **Width**: 25% of panel

#### Column 2: Model Selection
- **Widget**: Single-select dropdown
- **Options**: gpt-5-nano (default), gpt-5-mini, gpt-5x-full
- **Default**: gpt-5-nano
- **Width**: 25% of panel

#### Column 3: Temperature Control
- **Widget**: Slider (0.0 - 1.0)
- **Default Value**: 0.5 for standard models
- **GPT-5 Models**: Slider DISABLED, forced to 1.0
- **Visual**: Info badge explains lock
- **Width**: 25% of panel

#### Column 4: Search Results Count
- **Widget**: Number input
- **Range**: 1-20
- **Default**: 5
- **Step**: 1
- **Width**: 25% of panel

### Input Fields (Red Border)

#### Additional Context
- **Widget**: Text input (single line)
- **Border**: 2px solid red
- **Accessibility**: Full width below configuration
- **Placeholder**: "Add specific topics, keywords, or context..."
- **Optional**: Can be left empty

### Action Buttons

#### Start Research
- **Style**: Primary (blue/accent color)
- **Icon**: 🚀
- **Position**: Left column, below inputs
- **Trigger**: Executes research with current settings
- **Disabled**: Never (always executable)

#### Clear History
- **Style**: Secondary
- **Icon**: 🗑️
- **Position**: Center column, below inputs
- **Trigger**: Resets all messages and history
- **Confirmation**: Yes, triggers rerun

#### Spacer
- **Position**: Right column (empty for alignment)

### Results Section

#### Header
- **Title**: Top News Search Results Summarized below
- **Styling**: Regular header (not underlined)

#### Messages Display
**When empty:**
- Shows info box: "👇 Configure your settings above and click 'Start Research' to begin!"

**When populated:**
1. **User Query Block**
   - Header: "### 💬 Query"
   - Blue info box with search topic
   - Caption showing categories and context
   - Separator line

2. **Research Response Block**
   - Header: "### 🤖 Research Response"
   - Full markdown-formatted research results
   - Separator line

#### Research History
- **Widget**: Expandable/collapsible section
- **Header**: 📜 Full Research History (N queries)
- **Display**: Reverse chronological order (newest first)
- **Each Entry**:
  - Query number
  - Category and context
  - Original query text
  - Divider separator

### Footer
- **Text**: Powered by CrewAI, OpenAI, and SerpAPI | NewsGenie v2.0
- **Styling**: Centered, gray text
- **Separator**: Horizontal line above

## Visual Styling Details

### Colors
- **Primary**: Blue (Streamlit default for buttons)
- **Secondary**: Gray (Clear History button)
- **Border Colors**:
  - Configuration Box: **Black** (3px solid)
  - Input Fields: **Red** (2px solid)
- **Info Boxes**: Light blue background
- **Text**: Black on white background

### Spacing
- **Top margin**: Minimal (no divider between title and config)
- **Config panel margin**: 20px padding, 20px bottom margin
- **Input spacing**: 16px between sections (Streamlit default)
- **Button spacing**: 16px column gap
- **Results spacing**: Standard Streamlit dividers

### Typography
- **Main Title**: Largest (st.title)
- **Headers**: Medium (st.header)
- **Subheaders**: Small (st.markdown ###)
- **Body text**: Regular
- **Captions**: Small gray text (st.caption)

## Layout Modes

### Desktop (Wide Layout)
- Full width utilization
- 4-column configuration panel
- Full-width inputs and buttons
- Comfortable spacing

### Tablet (Medium Layout)
- Responsive columns may stack
- Touch-friendly button sizing
- Maintained readability

### Mobile (Narrow Layout)
- Single-column layout
- Stacked controls
- Full-width buttons
- Scrollable content

## Interaction Flow

1. **User selects categories** (defaults to all)
2. **User selects model** (defaults to gpt-5-nano)
3. **User enters additional context** (optional)
4. **User clicks "Start Research"**
5. **Spinner shows "🔍 Researching news..."**
6. **Results appear in Results section**
7. **History automatically updates**
8. **User can clear and start new research**

## Accessibility Features

- **Help text**: Tooltips on all controls
- **Color contrast**: Black/red borders on white background
- **Icon indicators**: Visual symbols for each control
- **Descriptive labels**: Clear labeling of all inputs
- **Error messages**: Red info boxes for errors
- **Success feedback**: Green success message after research

---

**Layout Version**: v2.0 (February 2026)
**Last Updated**: February 23, 2026
**Component Framework**: Streamlit v1.28+
