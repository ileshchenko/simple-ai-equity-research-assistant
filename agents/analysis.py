"""
AnalysisAgent — consumes structured data + docs and returns insights.
"""
from typing import Dict, Any, List
import pandas as pd


class AnalysisAgent:
  def __init__(self):
    pass

  def compute_growth(self, hist: pd.DataFrame) -> Dict[str, Any]:
    if hist is None or hist.empty:
      return {}
    
    # compute simple monthly returns
    close = hist['Close'].dropna()
    if len(close) < 2:
      return {}
    
    returns = close.pct_change().dropna()
    return {
      'avg_monthly_return': round(float(returns.mean()), 2),
      'volatility': round(float(returns.std()), 2)
    }

  def extract_risks_from_docs(self, docs: List[Dict[str, Any]]) -> List[str]:
    risks = []

    for d in docs:
      # quick heuristic
      title = d.get('title', '')
      url = d.get('url', '')
      txt = d.get('summary', '').lower()
      if 'risk' in txt or 'warn' in txt or 'concern' in txt or 'negative' in txt:
        link_md = f"[{title if title else url}]({url})" if url else ""
        risks.append(f"{link_md}\n\n{d.get('summary', '')}")

    return risks

  def handle(self, structured: Dict[str, Any], docs: List[Dict[str, Any]]) -> Dict[str, Any]:
    hist = structured.get('history')
    growth = self.compute_growth(hist)
    risks = self.extract_risks_from_docs(docs)

    return {
      'growth': growth,
      'risks': risks
    }
