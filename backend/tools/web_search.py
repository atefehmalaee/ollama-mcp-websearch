from typing import List, Dict

try:
    # Use the new ddgs package (recommended)
    from ddgs import DDGS
    _HAS_DDGS = True
except ImportError:
    # Fallback to old duckduckgo_search package if not upgraded
    try:
        from duckduckgo_search import DDGS
        _HAS_DDGS = True
    except ImportError:
        _HAS_DDGS = False


def web_search(query: str, max_results: int = 5) -> List[Dict[str, str]]:
    """
    Perform a web search using DuckDuckGo.
    Returns a list of results with title, link, and snippet.

    Args:
        query (str): The search query.
        max_results (int): Number of results to return.

    Returns:
        List[Dict[str, str]]: List of search results.
    """
    if not _HAS_DDGS:
        return [{"error": "Neither ddgs nor duckduckgo_search package is installed."}]

    results = []
    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=max_results):
            results.append({
                "title": r.get("title", ""),
                "link": r.get("href", ""),
                "snippet": r.get("body", "")
            })

    return results
