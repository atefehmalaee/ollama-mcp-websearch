import asyncio
from typing import Any, Dict
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

OLLAMA_API_KEY = os.getenv("OLLAMA_API_KEY")

try:
    # Try to use high-level FastMCP if available
    from mcp.server.fastmcp import FastMCP
    _FAST = True
except ImportError:
    _FAST = False
    from mcp.server import Server
    from mcp.server.stdio import stdio_server

# DuckDuckGo Search tool
from backend.tools.web_search import web_search as ddg_search

# Ollama client
try:
    from ollama import Client as OllamaClient
    ollama_client = OllamaClient()
    _HAS_OLLAMA = True
except ImportError:
    ollama_client = None
    _HAS_OLLAMA = False


# -------------------------------
# DuckDuckGo Search (always works)
# -------------------------------
def duckduckgo_search(query: str, max_results: int = 5) -> Dict[str, Any]:
    return {"results": ddg_search(query, max_results)}


# -------------------------------
# Ollama Web Search (new feature)
# -------------------------------
def ollama_search(query: str, max_results: int = 5) -> Dict[str, Any]:
    if not OLLAMA_API_KEY or not _HAS_OLLAMA:
        return {
            "error": "Ollama is not available. Install the package and set OLLAMA_API_KEY in .env"
        }
    res = ollama_client.web_search(query=query, max_results=max_results)
    return res.model_dump() if hasattr(res, "model_dump") else res


# -------------------------------
# MCP Server Setup
# -------------------------------
if _FAST:
    app = FastMCP("ollama-mcp-websearch")

    @app.tool()
    def search_duckduckgo(query: str, max_results: int = 5) -> Dict[str, Any]:
        return duckduckgo_search(query, max_results)

    @app.tool()
    def search_ollama(query: str, max_results: int = 5) -> Dict[str, Any]:
        return ollama_search(query, max_results)

    if __name__ == "__main__":
        app.run()

else:
    server = Server("ollama-mcp-websearch")

    @server.tool()
    async def search_duckduckgo(query: str, max_results: int = 5) -> Dict[str, Any]:
        return await asyncio.to_thread(duckduckgo_search, query, max_results)

    @server.tool()
    async def search_ollama(query: str, max_results: int = 5) -> Dict[str, Any]:
        return await asyncio.to_thread(ollama_search, query, max_results)

    async def _main():
        async with stdio_server() as (read, write):
            await server.run(read, write)

    if __name__ == "__main__":
        asyncio.run(_main())
