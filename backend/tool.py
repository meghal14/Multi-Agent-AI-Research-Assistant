from langchain_core.tools import tool
from bs4 import BeautifulSoup
from tavily import TavilyClient
from dotenv import load_dotenv
from rich import print

import os
import requests

load_dotenv()


tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query:str) -> str:
    """Search the web for recent and relible information on topic. Returns Title, URL & Snippet"""

    out = []
    result = tavily.search(query=query, max_results=5)

    for r in result["results"]:
        out.append(
            f"Title: {r['title']} \nURL: {r['url']} \nSnippet: {r['content']}"
        )
    return "\n==========\n".join(out)


@tool
def scrap_url(url:str) -> str:
    """ Scrap and return the detail information about the URL of inpper reading"""
    try:
        response = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/0.5"})
        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup(["style", "nav", "script", "footer"]):
            tag.decompose()

        return soup.get_text(separator=" ")[:3000]
    except Exception as e:
        return f"Could not sarap URL "


#print(scrap_url.invoke("https://timesofindia.indiatimes.com/sports/cricket/india-vs-new-zealand/experience-optional-transition-permanent-ravi-shastri-has-his-say-after-gautam-gambhirs-india-draw-test-series-in-new-zealand/articleshow/136353168.cms"))
