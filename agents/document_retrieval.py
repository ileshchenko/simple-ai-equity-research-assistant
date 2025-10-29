from typing import List, Dict, Any
from exa_py import Exa
from utils import require_env
from datetime import datetime, timedelta
from langchain_ollama import ChatOllama

SYSTEM_MESSAGE = "You are a helpful assistant that briefly summarizes the content of a webpage. Summarize the users input with one paragraph. Do not write an introduction or conclusion."


class DocumentRetrievalAgent:
  """
  Uses Exa service to fetch recent news/articles related to a query,
  returning structured results for downstream agent consumption.
  """
  def __init__(self):
    self.exa = Exa(require_env("EXA_API_KEY"))
    self.llm = ChatOllama(
      model=require_env("DOCUMENT_SUMMARY_MODEL"),
    )

  def generate_summary(self, document: str) -> str:
    """
    Generate a summary of the given document using the LLM.
    """
    response = self.llm.invoke([
      ("system", SYSTEM_MESSAGE),
      ("human", document)
    ])

    return response.content

  def search_documents(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
    """
    Search for documents related to the query using Exa.
    """
    one_week_ago = (datetime.now() - timedelta(days=7))
    date_cutoff = one_week_ago.strftime("%Y-%m-%d")
    search_query = f"{query} latest business news"

    search_response = self.exa.search_and_contents(
      search_query, start_published_date=date_cutoff, category="news", num_results=limit, user_location="US"
    )

    summary = []
    for result in search_response.results:
      summary.append({
        "url": result.url,
        "title": result.title,
        "summary": self.generate_summary(result.text)
      })

    return summary
      
