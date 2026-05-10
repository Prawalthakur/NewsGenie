"""SerpAPI search exposed as a LangChain tool for LangGraph agents."""

import json
import os
from typing import Any, Dict, List

from langchain_core.tools import tool
from serpapi import GoogleSearch


def _run_serpapi_search(query: str, num_results: int) -> str:
    api_key = os.getenv("SERPAPI_API_KEY", "").strip().strip('"').strip("'")
    if not api_key:
        return "SERPAPI_API_KEY is not set. Add it to your .env file."

    try:
        search = GoogleSearch(
            {
                "q": query,
                "api_key": api_key,
                "engine": "google",
                "num": num_results,
                "hl": "en",
                "gl": "us",
            }
        )
        response = search.get_dict()
        results: List[Dict[str, Any]] = response.get("organic_results", [])[:num_results]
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


def build_serpapi_search_tool(num_results: int):
    """Return a LangChain tool bound to ``num_results``."""

    @tool
    def serpapi_google_search(query: str) -> str:
        """Search Google using SerpAPI for recent web information, trends, and references."""
        return _run_serpapi_search(query, num_results)

    return serpapi_google_search
