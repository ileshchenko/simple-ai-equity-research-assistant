"""
PeerFinderAgent — automatically finds competitors or peers for a given ticker.
"""
import yfinance as yf
from typing import List
from langchain_ollama import OllamaLLM

from utils import require_env

class PeerFinderAgent:
  def __init__(self, max_peers: int = 3):
    self.max_peers = max_peers
    self.llm = OllamaLLM(
      model=require_env("PEER_FINDER_MODEL"),
    )

  def get_company_info(self, ticker: str):
    """Fetch sector, industry, and business summary."""
    
    stock = yf.Ticker(ticker)
    info = stock.info
    
    return {
      "sector": info.get("sector", ""),
      "industry": info.get("industry", ""),
      "longBusinessSummary": info.get("longBusinessSummary", ""),
    }

  def find_peers(self, ticker: str) -> List[str]:
    """Use LLM reasoning to find competitors."""
    info = self.get_company_info(ticker)

    prompt = f"""
    The company {ticker} operates in the sector "{info['sector']}" and industry "{info['industry']}".
    Its business summary is:
    {info['longBusinessSummary']}

    Based on this description and your knowledge of the global market,
    list the top {self.max_peers} most relevant public competitors (by ticker if known),
    and briefly justify why they are competitors.

    Respond only with valid JSON list/array of objects with fields:
    ticker, company_name, and reason. Each item should be a separate JSON object in a list.
    Do not write an introduction or summary.

    Example response:
    [
        {{
            "ticker": "MSFT",
            "company_name": "Microsoft Corporation",
            "reason": "Competes in cloud computing and productivity software."
        }},
        {{
            "ticker": "GOOGL",
            "company_name": "Alphabet Inc.",
            "reason": "Competes in online advertising and cloud services."
        }}
    ]
    """

    response = self.llm.invoke(prompt)

    try:
      import json
      competitors = json.loads(response)
    except Exception as e:
      print(f"[PeerFinderAgent] Error: {e}")
      competitors = []
    
    return competitors
