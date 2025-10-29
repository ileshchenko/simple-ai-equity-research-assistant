"""
ReportGeneratorAgent — uses OpenAI for final commentary and generates markdown/HTML.
"""
from typing import Dict, Any, List
from langchain_ollama import OllamaLLM

from utils import require_env

model_name = require_env("REPORT_GENERATOR_MODEL")

class ReportGeneratorAgent:
  def __init__(self):
    self.llm = OllamaLLM(model=model_name)

  def synthesize_commentary(self, ticker: str, analysis: Dict[str, Any], docs: List[Dict[str, Any]]) -> str:
    prompt = f"""You are an expert equity analyst.
    
    Write a concise 3-paragraph investment commentary for {ticker}.

    Analysis:
    {analysis}

    Docs snippets:
    """

    for d in docs[:5]:
      prompt += d.get('summary', '')[:400] + "\n\n"

    response = self.llm.invoke(prompt)

    return response.strip()

  def generate_markdown(self, ticker: str, analysis: Dict[str, Any], comparison_table_md: str, docs: List[Dict[str, Any]]) -> str:
    analysis_str = ""
    growth = analysis.get("growth", {})
    for key, value in growth.items():
      analysis_str += f"**{key.capitalize()}**: {value}\n\n"

    risks = analysis.get("risks", [])
    if risks:
      analysis_str += "### Risks\n\n"
      for risk in risks:
        analysis_str += f"{risk}\n\n"

    commentary = self.synthesize_commentary(ticker, analysis_str, docs)

    md = f"# Investment Brief: {ticker}" + "\n\n"

    md += "## Key Analysis" + "\n\n"
    md += f"{analysis_str}" + "\n\n"

    md += "## Peer Comparison" + "\n\n"
    md += comparison_table_md + "\n\n"

    md += "## Commentary" + "\n\n"
    md += commentary + "\n\n"
    
    return md
