import os
import sys
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from streamlit_extras.stylable_container import stylable_container

# Ensure this folder is on path for local imports (tools, tracing, agent_graph)
_ROOT = Path(__file__).resolve().parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from agent_graph import run_news_research


def initialize_session_state():
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "research_history" not in st.session_state:
        st.session_state.research_history = []


def main():
    load_dotenv()
    st.set_page_config(
        page_title="NewsGenie Chatbot",
        page_icon="📰",
        layout="wide",
        initial_sidebar_state="collapsed",
    )
    initialize_session_state()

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
        col1, col2, col3, col4 = st.columns([2, 2, 2, 2])

        with col1:
            selected_categories = st.multiselect(
                "📂 Select News Category",
                options=["Technology", "Finance", "Sports"],
                default=["Technology", "Finance", "Sports"],
                help="Choose one or more news categories. Defaults to all categories.",
            )
            if not selected_categories:
                selected_categories = ["Technology", "Finance", "Sports"]

        with col2:
            model = st.selectbox(
                "🤖 Select Model",
                options=["gpt-5-nano", "gpt-5-mini", "gpt-5x-full"],
                index=0,
                help="Select the LLM model to use",
            )

        with col3:
            if model.startswith("gpt-5"):
                st.slider(
                    "🌡️ Temperature",
                    min_value=0.0,
                    max_value=1.0,
                    value=1.0,
                    step=0.1,
                    disabled=True,
                    help="GPT-5 models only support temperature=1.0",
                )
                temperature = 1.0
            else:
                temperature = st.slider(
                    "🌡️ Temperature",
                    min_value=0.0,
                    max_value=1.0,
                    value=0.5,
                    step=0.1,
                    help="Controls randomness: Lower = focused, Higher = creative",
                )

        with col4:
            num_results = st.number_input(
                "🔢 Search Results",
                min_value=1,
                max_value=20,
                value=5,
                step=1,
                help="Number of Google search results to retrieve (default: 5)",
            )

    additional_context = st.text_input(
        "📝 Additional Context (Optional)",
        placeholder="Add specific topics, keywords, or context for more targeted news...Example: Europe, India, Cricket Premier League updates, etc.",
        help="Provide additional details to narrow down your news search",
    )

    button_col1, button_col2, button_col3 = st.columns([1, 1, 4])

    with button_col1:
        start_research = st.button("🚀 Start Research", type="primary", use_container_width=True)

    with button_col2:
        if st.button("🗑️ Clear History", use_container_width=True):
            st.session_state.messages = []
            st.session_state.research_history = []
            st.rerun()

    st.markdown("---")

    if start_research:
        with st.spinner("🔍 Researching news..."):
            try:
                openai_key = os.getenv("OPENAI_API_KEY", "").strip().strip('"').strip("'")
                serpapi_key = os.getenv("SERPAPI_API_KEY", "").strip().strip('"').strip("'")

                if not openai_key:
                    st.error("❌ OPENAI_API_KEY is missing in .env file")
                    st.stop()
                if not serpapi_key:
                    st.error("❌ SERPAPI_API_KEY is missing in .env file")
                    st.stop()

                category_text = ", ".join(selected_categories)
                research_topic = category_text
                if additional_context:
                    research_topic = f"{category_text} - {additional_context}"

                response_text = run_news_research(
                    topic=category_text,
                    additional_context=additional_context,
                    model=model,
                    temperature=temperature,
                    num_results=int(num_results),
                )

                st.session_state.messages.append(
                    {
                        "role": "user",
                        "content": research_topic,
                        "category": category_text,
                        "context": additional_context,
                    }
                )
                st.session_state.messages.append({"role": "assistant", "content": response_text})
                st.session_state.research_history.append(
                    {
                        "category": category_text,
                        "context": additional_context,
                        "query": research_topic,
                        "result": response_text,
                    }
                )

                st.success("✅ Research completed!")
                st.rerun()

            except Exception as e:
                st.error(f"❌ An error occurred: {str(e)}")

    st.header("Top News Search Results Summarized below")

    if st.session_state.messages:
        for message in st.session_state.messages:
            if message["role"] == "user":
                st.markdown("### 💬 Query")
                with st.container():
                    st.info(f"**{message['content']}**")
                    if message.get("category"):
                        st.caption(
                            f"📂 Category: {message.get('category')}"
                            + (f" | Context: {message.get('context')}" if message.get("context") else "")
                        )
            else:
                st.markdown("### 🤖 Research Response")
                with st.container():
                    st.markdown(message["content"])
            st.markdown("---")

        with st.expander(f"📜 Full Research History ({len(st.session_state.research_history)} queries)"):
            for idx, item in enumerate(reversed(st.session_state.research_history), 1):
                st.markdown(
                    f"**Query {idx}:** {item['category']}" + (f" - {item['context']}" if item["context"] else "")
                )
                st.markdown(f"_{item['query']}_")
                st.divider()
    else:
        st.info("👆 Configure your settings above and click 'Start Research' to begin!")

    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: gray;'>"
        "Powered by LangGraph, LangSmith, OpenAI, and SerpAPI | NewsGenie LangGraph"
        "</div>",
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
