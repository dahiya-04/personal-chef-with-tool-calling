from tavily import TavilyClient
from langchain.tools import tool
from typing import Dict,Any
import os

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query:str)-> Dict[str,Any] :
  "search the web for the given query"
  return tavily.search(query
                       ,max_results =5)

