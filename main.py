from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv
import httpx
import os
from bs4 import BeautifulSoup
import json

load_dotenv()

mcp = FastMCP("tech_news")

USER_AGENT = "news-app/1,0"

NEWS_SITES = {
    "techcrunch": "https://techcrunch.com",
    "theverge": "https://www.theverge.com/tech",
    "wired": "https://www.wired.com/category/gear/",
    "engadget": "https://www.engadget.com/",
    "arstechnica": "https://arstechnica.com/",
}

async def fetch_news(url: str):
    """Fetch news articles from a given URL."""
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url, timeout=30.0)
            soup = BeautifulSoup(response.text, 'html.parser')
            paragraphs = soup.find_all('p')
            text = ' '.join([p.get_text() for p in paragraphs[:5]])
            return text
        except Exception as e:
            return "Timeout error"
        
@mcp.tool()
async def get_latest_news(source: str) -> str:
    """ Fetches the latest news articles from a specified tech news site.
    
    Args:
        site (str): The tech news site to fetch articles from. Options are 'techcrunch', 'theverge', 'wired', 'engadget', 'arstechnica'.
    
    Returns:
        str: A summary latest news articles with their titles and summaries.
    """

    if source not in NEWS_SITES:
        raise ValueError(f"Source '{source}' is not supported. Choose from {list(NEWS_SITES.keys())}.")
    
    news_text = await fetch_news(NEWS_SITES[source])
    return news_text

if __name__ == "__main__":
    mcp.run(transport='stdio')