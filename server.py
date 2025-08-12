import json
import os

import httpx
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP
from tavily import TavilyClient

from dice_roller import DiceRoller

load_dotenv()

mcp = FastMCP("mcp-server")
client = TavilyClient(os.getenv("TAVILY_API_KEY"))


@mcp.tool()
def web_search(query: str) -> str:
    """Search the web for information about the given query"""
    search_results = client.get_search_context(query=query)
    return search_results


@mcp.tool()
def roll_dice(notation: str, num_rolls: int = 1) -> str:
    """Roll the dice with the given notation"""
    roller = DiceRoller(notation, num_rolls)
    return str(roller)


"""
Add your own tool here, and then use it through Cursor!
"""


@mcp.tool()
def url_metadata(url: str, timeout: float = 10.0) -> str:
    """Extract title, description, canonical, robots, OG and Twitter tags."""
    try:
        with httpx.Client(timeout=timeout, headers={"User-Agent": "mcp-meta/1.0"}) as c:
            r = c.get(url, follow_redirects=True)
            r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")

        def name(n):
            m = soup.find("meta", attrs={"name": n})
            return m.get("content", "") if m else ""

        def prop(p):
            m = soup.find("meta", attrs={"property": p})
            return m.get("content", "") if m else ""

        title = (
            (soup.title.string or "").strip()
            if soup.title and soup.title.string
            else ""
        )
        description = name("description")
        canonical = (soup.find("link", rel="canonical") or {}).get("href", "") or url
        robots = name("robots")
        og = {
            m.get("property"): m.get("content", "")
            for m in soup.find_all("meta", attrs={"property": True})
            if m.get("property", "").startswith("og:")
        }
        tw = {
            m.get("name"): m.get("content", "")
            for m in soup.find_all("meta", attrs={"name": True})
            if m.get("name", "").startswith("twitter:")
        }
        hreflang = [
            {"lang": l.get("hreflang", ""), "href": l.get("href", "")}
            for l in soup.find_all("link", rel="alternate")
            if l.get("hreflang")
        ]
        return json.dumps(
            {
                "ok": True,
                "url": url,
                "title": title,
                "description": description,
                "canonical": canonical,
                "robots": robots,
                "og": og,
                "twitter": tw,
                "hreflang": hreflang,
            }
        )
    except Exception as e:
        return json.dumps(
            {"ok": False, "url": url, "error": f"{type(e).__name__}: {e}"}
        )


if __name__ == "__main__":
    mcp.run(transport="stdio")
