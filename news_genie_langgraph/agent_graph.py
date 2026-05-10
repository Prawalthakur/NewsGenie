"""LangGraph ReAct agent for news research (replaces CrewAI crew)."""

from __future__ import annotations

import os
from typing import Any

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

from tools import build_serpapi_search_tool
from tracing import configure_langsmith_tracing


def _openai_api_key() -> str:
    return os.getenv("OPENAI_API_KEY", "").strip().strip('"').strip("'")


def build_news_research_graph(
    topic: str,
    additional_context: str,
    model: str,
    temperature: float,
    num_results: int = 5,
):
    """
    Build a compiled LangGraph that researches ``topic`` with optional ``additional_context``.

    The graph is a prebuilt ReAct agent with SerpAPI search. LangSmith traces runs when env is set.
    """
    configure_langsmith_tracing()

    if model.startswith("gpt-5"):
        temperature = 1.0

    enhanced_topic = topic
    if additional_context:
        enhanced_topic = f"{topic} - {additional_context}"

    llm = ChatOpenAI(
        model=model,
        temperature=temperature,
        api_key=_openai_api_key() or None,
    )

    tools = [build_serpapi_search_tool(num_results)]
    return create_react_agent(llm, tools), enhanced_topic


def run_news_research(
    topic: str,
    additional_context: str,
    model: str,
    temperature: float,
    num_results: int = 5,
) -> str:
    """Execute the agent and return the final assistant text."""
    graph, enhanced_topic = build_news_research_graph(
        topic=topic,
        additional_context=additional_context,
        model=model,
        temperature=temperature,
        num_results=num_results,
    )

    system_preamble = (
        "You are an expert news researcher with deep knowledge across technology, finance, and sports. "
        "Use the search tool when you need fresh web results. Be precise and cite sources from search results."
    )
    user_task = (
        f"Research and identify the most impactful news related to '{enhanced_topic}'. "
        f"Focus on recent developments, trends, and their societal impact.\n\n"
        f"Produce a comprehensive bulleted list of impactful news items about '{enhanced_topic}' "
        f"with 2-3 lines per item covering the impact on society. Include relevant links and sources."
    )

    messages: list[Any] = [
        SystemMessage(content=system_preamble),
        HumanMessage(content=user_task),
    ]

    result = graph.invoke({"messages": messages})
    out_messages = result.get("messages", [])
    if not out_messages:
        return ""

    last = out_messages[-1]
    if isinstance(last, AIMessage):
        content = last.content
        if isinstance(content, str):
            return content
        if isinstance(content, list):
            parts = []
            for block in content:
                if isinstance(block, dict) and block.get("type") == "text":
                    parts.append(block.get("text", ""))
                elif isinstance(block, str):
                    parts.append(block)
            return "\n".join(parts) if parts else str(content)
        return str(content)
    return str(getattr(last, "content", last))
