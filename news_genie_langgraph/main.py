import argparse
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

_ROOT = Path(__file__).resolve().parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from agent_graph import run_news_research


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="LangGraph + SerpAPI news research (CLI)")
    parser.add_argument(
        "--category",
        nargs="+",
        choices=["Technology", "Finance", "Sports"],
        help="One or more categories. If omitted, all categories are used.",
    )
    parser.add_argument("--topic", default="", help="Extra topic text (optional)")
    parser.add_argument(
        "--additional-context",
        default="",
        help="Additional context to refine the search",
    )
    parser.add_argument("--model", default="gpt-5-nano", help="OpenAI model name")
    parser.add_argument("--temperature", type=float, default=0.5, help="LLM temperature")
    parser.add_argument("--num-results", type=int, default=5, help="SerpAPI num results")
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
    selected = args.category or ["Technology", "Finance", "Sports"]
    category_text = ", ".join(selected)

    extra_parts: list[str] = []
    if args.topic:
        extra_parts.append(args.topic)
    if args.additional_context:
        extra_parts.append(args.additional_context)
    additional = " - ".join(extra_parts)

    text = run_news_research(
        topic=category_text,
        additional_context=additional,
        model=args.model,
        temperature=args.temperature,
        num_results=args.num_results,
    )
    print("\n=== Final Result ===\n")
    print(text)


if __name__ == "__main__":
    main()
