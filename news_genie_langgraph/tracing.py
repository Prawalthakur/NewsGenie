"""LangSmith / LangChain tracing configuration from environment."""

import os


def configure_langsmith_tracing() -> None:
    """
    Enable LangSmith tracing when LANGCHAIN_TRACING_V2 is true and API key is set.

    Typical .env entries::

        LANGCHAIN_TRACING_V2=true
        LANGCHAIN_API_KEY=lsv2_...
        LANGCHAIN_PROJECT=NewsGenie
    """
    tracing = os.getenv("LANGCHAIN_TRACING_V2", "").strip().lower()
    if tracing in ("true", "1", "yes"):
        os.environ["LANGCHAIN_TRACING_V2"] = "true"
    api_key = os.getenv("LANGCHAIN_API_KEY", "").strip()
    if api_key and "LANGCHAIN_PROJECT" not in os.environ:
        os.environ.setdefault("LANGCHAIN_PROJECT", "NewsGenie")
