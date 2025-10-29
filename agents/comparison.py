"""
ComparisonAgent — creates simple benchmarking tables.
"""
from typing import List, Dict, Any
import pandas as pd


class ComparisonAgent:
  def __init__(self):
    pass

  def build_table(self, items: List[Dict[str, Any]]) -> pd.DataFrame:
    rows = []
    for it in items:
      info = it.get('structured', {}).get('info', {})
      hist = it.get('structured', {}).get('history')
      last_close = float(hist['Close'].iloc[-1]) if hist is not None and not hist.empty else None
      
      rows.append({
        'ticker': it.get('ticker'),
        'market_cap': info.get('marketCap'),
        'last_close': last_close,
        'sector': info.get('sector')
      })

    return pd.DataFrame(rows)

  def handle(self, items: List[Dict[str, Any]]) -> Dict[str, Any]:
    table = self.build_table(items)
    return { 'table': table }
