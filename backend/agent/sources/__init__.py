"""Mock-interview source connectors (Feature 11).

Each connector pulls candidate interview questions from one legitimate source and returns a list of
`Record`. `enabled_connectors()` is the registry the harvest node fans out over. Part 1 ships the
GitHub-repos connector; Part 2 adds Tavily search-extract + the polite-scrape connectors.
"""
from backend.agent.sources.base import (
    Connector, Record, domain, enabled_connectors, is_safe_public_url, looks_like_question, polite_get,
)

__all__ = ["Connector", "Record", "domain", "enabled_connectors", "is_safe_public_url",
           "looks_like_question", "polite_get"]
