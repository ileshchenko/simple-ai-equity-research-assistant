"""
DataRetrievalAgent — uses yfinance to pull historical financials and market data.
"""
from typing import Dict, Any
import yfinance as yf
import pandas as pd


class DataRetrievalAgent:
  def __init__(self):
    pass

  def fetch_basic_financials(self, ticker: str) -> Dict[str, Any]:
    # Uses yfinance to get historical market data and basic info
    t = yf.Ticker(ticker)
    info = t.info

    # try to get quarterly/annual financials
    try:
      fin = t.financials
      bal = t.balance_sheet
      cash = t.cashflow
    except Exception:
      fin = pd.DataFrame()
      bal = pd.DataFrame()
      cash = pd.DataFrame()


    hist = t.history(period='5y', interval='1mo')
    return {
      'ticker': ticker,
      'info': info,
      'financials': fin,
      'balance_sheet': bal,
      'cashflow': cash,
      'history': hist
    }

  def fetch_market_price(self, ticker: str) -> Dict[str, Any]:
    t = yf.Ticker(ticker)
    price = t.history(period='5d')
    return {'ticker': ticker, 'price': price}
