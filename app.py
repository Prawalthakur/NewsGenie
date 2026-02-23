import os
import streamlit as st
from typing import Dict, List
from dotenv import load_dotenv
from crewai import Agent, Crew, LLM, Process, Task
from crewai.tools import BaseTool
from serpapi import GoogleSearch
from streamlit_extras.stylable_container import stylable_container
import json


class SerpApiSearchTool(BaseTool):
    name: str = "SerpAPI Google Search"
    description: str = (
        "Search Google using SerpAPI. Useful for gathering recent web information, "
        "trends, and references for a topic."
    )
    num_results: int = 5

    def _run(self, query: str) -> str:
        api_key = os.getenv("SERPAPI_API_KEY", "").strip().strip('"').strip("'")
        if not api_key:
            return "SERPAPI_API_KEY is not set. Add it to your .env file."

        try:
            search = GoogleSearch(
                {
                    "q": query,
                    "api_key": api_key,
                    "engine": "google",
                    "num": self.num_results,
                    "hl": "en",
                    "gl": "us",
                }
            )
            response = search.get_dict()
            results: List[Dict] = response.get("organic_results", [])[:self.num_results]
            if not results:
                return "No organic search results returned by SerpAPI."

            compact_results = [
                {
                    "position": item.get("position"),
                    "title": item.get("title"),
                    "link": item.get("link"),
                    "snippet": item.get("snippet"),
                }
                for item in results
            ]
            return json.dumps(compact_results, indent=2)
        except Exception as exc:
            return f"SerpAPI search failed: {exc}"


def build_crew(topic: str, additional_context: str, model: str, temperature: float, num_results: int = 5) -> Crew:
    """Build CrewAI crew with agents and tasks"""
    # GPT-5 models only support temperature=1
    if model.startswith("gpt-5"):
        temperature = 1.0
    
    llm = LLM(
        model=model,
        temperature=temperature,
        api_key=os.getenv("OPENAI_API_KEY", "").strip().strip('"').strip("'"),
    )

    # Construct enhanced topic with additional context
    enhanced_topic = topic
    if additional_context:
        enhanced_topic = f"{topic} - {additional_context}"

    news_researcher = Agent(
        role="Senior News Researcher",
        goal=f"Uncover groundbreaking latest news in {topic} category and provide comprehensive insights.",
        backstory="You are an expert news researcher with deep knowledge across technology, finance, and sports. "
                 "Driven by curiosity, you explore and share the latest formatted news and current affairs with precision.",
        tools=[SerpApiSearchTool(num_results=num_results)],
        llm=llm,
    )

    news_research_task = Task(
        description=f"Research and identify the most impactful news related to '{enhanced_topic}'. "
                   f"Focus on recent developments, trends, and their societal impact.",
        expected_output=f"A comprehensive bulleted list of impactful news items about '{enhanced_topic}' "
                       f"with 2-3 lines covering the impact on society. Include relevant links and sources.",
        agent=news_researcher,
    )

    return Crew(
        agents=[news_researcher],
        tasks=[news_research_task],
        process=Process.sequential,
        verbose=True,
    )


def initialize_session_state():
    """Initialize session state variables"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "research_history" not in st.session_state:
        st.session_state.research_history = []


def main():
    # Load environment variables
    load_dotenv()

    # Page configuration
    st.set_page_config(
        page_title="NewsGenie Chatbot",
        page_icon="📰",
        layout="wide",
        initial_sidebar_state="collapsed"
    )

    # Initialize session state
    initialize_session_state()

    # Header
    st.title("📰 NewsGenie – An AI-Powered Information and News Assistant")
    st.markdown("Get the latest news and insights across Technology, Finance, and Sports!")

    st.markdown(
        """
        <style>
        div[data-baseweb="input"] > div {
            border: 2px solid red !important;
            border-radius: 8px;
        }
        div[data-baseweb="textarea"] > div {
            border: 2px solid red !important;
            border-radius: 8px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # Configuration section in main panel
    with stylable_container(
        key="config_box",
        css_styles="""
            {
                border: 3px solid black;
                border-radius: 10px;
                padding: 20px;
                margin-bottom: 20px;
            }
        """,
    ):
        # Create columns for better layout
        col1, col2, col3, col4 = st.columns([2, 2, 2, 2])

        with col1:
            # Category selection
            selected_categories = st.multiselect(
                "📂 Select News Category",
                options=["Technology", "Finance", "Sports"],
                default=["Technology", "Finance", "Sports"],
                help="Choose one or more news categories. Defaults to all categories."
            )

            if not selected_categories:
                selected_categories = ["Technology", "Finance", "Sports"]

        with col2:
            # Model settings
            model = st.selectbox(
                "🤖 Select Model",
                options=["gpt-5-nano", "gpt-5-mini", "gpt-5x-full"],
                index=0,
                help="Select the LLM model to use"
            )

        with col3:
            # Temperature - disabled for GPT-5 models
            if model.startswith("gpt-5"):
                st.slider(
                    "🌡️ Temperature",
                    min_value=0.0,
                    max_value=1.0,
                    value=1.0,
                    step=0.1,
                    disabled=True,
                    help="GPT-5 models only support temperature=1.0"
                )
                temperature = 1.0
            else:
                temperature = st.slider(
                    "🌡️ Temperature",
                    min_value=0.0,
                    max_value=1.0,
                    value=0.5,
                    step=0.1,
                    help="Controls randomness: Lower = focused, Higher = creative"
                )

        with col4:
            # Number of search results
            num_results = st.number_input(
                "🔢 Search Results",
                min_value=1,
                max_value=20,
                value=5,
                step=1,
                help="Number of Google search results to retrieve (default: 5)"
            )

    # Additional context input (full width)
    additional_context = st.text_input(
        "📝 Additional Context (Optional)",
        placeholder="Add specific topics, keywords, or context for more targeted news...Example: Europe, India, Cricket Premier League updates, etc.",
        help="Provide additional details to narrow down your news search"
    )
    
    # Action buttons
    button_col1, button_col2, button_col3 = st.columns([1, 1, 4])
    
    with button_col1:
        start_research = st.button("🚀 Start Research", type="primary", use_container_width=True)
    
    with button_col2:
        if st.button("🗑️ Clear History", use_container_width=True):
            st.session_state.messages = []
            st.session_state.research_history = []
            st.rerun()
    
    st.markdown("---")

    # Process research when button is clicked
    if start_research:
        with st.spinner("🔍 Researching news..."):
            try:
                # Validate API keys
                openai_key = os.getenv("OPENAI_API_KEY", "").strip().strip('"').strip("'")
                serpapi_key = os.getenv("SERPAPI_API_KEY", "").strip().strip('"').strip("'")
                
                if not openai_key:
                    st.error("❌ OPENAI_API_KEY is missing in .env file")
                    st.stop()
                if not serpapi_key:
                    st.error("❌ SERPAPI_API_KEY is missing in .env file")
                    st.stop()

                # Construct the research topic
                category_text = ", ".join(selected_categories)
                research_topic = category_text
                if additional_context:
                    research_topic = f"{category_text} - {additional_context}"

                # Build and run the crew
                crew = build_crew(
                    topic=category_text,
                    additional_context=additional_context,
                    model=model,
                    temperature=temperature,
                    num_results=int(num_results)
                )
                
                result = crew.kickoff(inputs={"topic": research_topic})
                
                # Store result in session state
                response_text = str(result)
                
                # Add to messages
                st.session_state.messages.append({
                    "role": "user",
                    "content": research_topic,
                    "category": category_text,
                    "context": additional_context
                })
                
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response_text
                })
                
                # Add to research history
                st.session_state.research_history.append({
                    "category": category_text,
                    "context": additional_context,
                    "query": research_topic,
                    "result": response_text
                })
                
                st.success("✅ Research completed!")
                st.rerun()
                
            except Exception as e:
                error_message = f"❌ An error occurred: {str(e)}"
                st.error(error_message)

    # Response section at the bottom
    st.header("Top News Search Results Summarized below")
    
    # Display all messages
    if st.session_state.messages:
        for message in st.session_state.messages:
            if message["role"] == "user":
                st.markdown("### 💬 Query")
                with st.container():
                    st.info(f"**{message['content']}**")
                    if message.get("category"):
                        st.caption(f"📂 Category: {message.get('category')}" + 
                                 (f" | Context: {message.get('context')}" if message.get('context') else ""))
            else:
                st.markdown("### 🤖 Research Response")
                with st.container():
                    st.markdown(message["content"])
            st.markdown("---")
        
        # Show research history in expander
        with st.expander(f"📜 Full Research History ({len(st.session_state.research_history)} queries)"):
            for idx, item in enumerate(reversed(st.session_state.research_history), 1):
                st.markdown(f"**Query {idx}:** {item['category']}" + 
                          (f" - {item['context']}" if item['context'] else ""))
                st.markdown(f"_{item['query']}_")
                st.divider()
    else:
        st.info("👆 Configure your settings above and click 'Start Research' to begin!")

    # Footer
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: gray;'>"
        "Powered by CrewAI, OpenAI, and SerpAPI | NewsGenie v1.0"
        "</div>",
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
