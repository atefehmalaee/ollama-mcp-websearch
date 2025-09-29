"""
Client Demo for MCP WebSearch Agent
-----------------------------------
Run with a command-line argument to choose provider:

    python -m client_demo.test_client duckduckgo
    python -m client_demo.test_client ollama
"""

import sys
from backend.tools.web_search import web_search


def test_duckduckgo():
    query = "latest ASX news on BHP"
    results = web_search(query, max_results=3)
    print("🔎 DuckDuckGo Results:\n")
    for i, r in enumerate(results, 1):
        print(f"{i}. {r['title']}\n   {r['link']}\n   {r['snippet']}\n")


def test_ollama():
    from ollama import Client
    c = Client()
    query = "latest ASX news on BHP"
    results = c.web_search(query=query, max_results=3)
    print("🔎 Ollama Web Search Results:\n")
    for i, r in enumerate(results["results"], 1):
        print(f"{i}. {r['title']}\n   {r['link']}\n   {r['snippet']}\n")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("⚠️  Please specify a provider: duckduckgo | ollama")
        sys.exit(1)

    provider = sys.argv[1].lower()

    if provider == "duckduckgo":
        test_duckduckgo()
    elif provider == "ollama":
        test_ollama()
    else:
        print("❌ Unknown provider. Use: duckduckgo | ollama")
