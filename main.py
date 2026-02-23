import argparse
import json
import os
from typing import Any, Dict, List

from dotenv import load_dotenv
from crewai import Agent, Crew, LLM, Process, Task
from crewai.tools import BaseTool
from serpapi import GoogleSearch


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
            results: List[Dict[str, Any]] = response.get("organic_results", [])[:self.num_results]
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


def build_crew(combined_topic: str, model: str, temperature: float, num_results: int = 5) -> Crew:
    # GPT-5 models only support temperature=1
    if model.startswith("gpt-5"):
        temperature = 1.0
    
    llm = LLM(
        model=model,
        temperature=temperature,
        api_key=os.getenv("OPENAI_API_KEY", "").strip().strip('"').strip("'"),
    )

    news_researcher = Agent(
        role=f"{combined_topic} Senior News Researcher",
        goal=f"Uncover groundbreaking latest news covering {combined_topic} and share insights.",
        backstory="Driven by curiosity, you explore and share the latest formatted news and current affairs.",
        tools=[SerpApiSearchTool(num_results=num_results)],
        llm=llm,
    )

    news_research_task = Task(
        description=f"Identify the impactful news related to {combined_topic} with a impact summary.",
        expected_output=f"A underlined bulleted impactful news, ranked in order of importance, with 2-3 lines covering impact on the society on {combined_topic}.",
        agent=news_researcher,
    )

    return Crew(
        agents=[news_researcher],
        tasks=[news_research_task],
        process=Process.sequential,
        verbose=True,
        tracing=False,
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="CrewAI + SerpAPI research app")
    parser.add_argument(
        "--category",
        nargs="+",
        choices=["Technology", "Finance", "Sports"],
        help="One or more categories to research. If omitted, all categories are used.",
    )
    parser.add_argument("--topic", default="AI Agents", help="Research topic")
    parser.add_argument(
        "--additional-context",
        default="",
        help="Additional context to refine the topic search",
    )
    parser.add_argument("--model", default="gpt-5-nano", help="LLM model")
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.5,
        help="LLM temperature",
    )
    parser.add_argument(
        "--num-results",
        type=int,
        default=5,
        help="Number of Google search results to retrieve (default: 5)",
    )
    return parser.parse_args()


def main() -> None:
    load_dotenv()

    openai_key = os.getenv("OPENAI_API_KEY", "").strip().strip('"').strip("'")
    serpapi_key = os.getenv("SERPAPI_API_KEY", "").strip().strip('"').strip("'")

    if not openai_key:
        raise ValueError("OPENAI_API_KEY is missing in .env")
    if not serpapi_key:
        raise ValueError("SERPAPI_API_KEY is missing in .env")

    args = parse_args()
    selected_categories = args.category or ["Technology", "Finance", "Sports"]
    category_text = ", ".join(selected_categories)
    combined_topic = category_text
    if args.topic:
        combined_topic = f"{category_text} - {args.topic}"
    if args.additional_context:
        combined_topic = f"{combined_topic} - {args.additional_context}"

    crew = build_crew(
        combined_topic=combined_topic,
        model=args.model,
        temperature=args.temperature,
        num_results=args.num_results
    )
    result = crew.kickoff(inputs={"topic": combined_topic})
    print("\n=== Final Result ===\n")
    print(result)


if __name__ == "__main__":
    main()
